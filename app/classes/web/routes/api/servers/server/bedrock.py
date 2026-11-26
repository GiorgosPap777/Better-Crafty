import json
import logging

from app.classes.helpers import bedrock, modrinth
from app.classes.models.server_permissions import EnumPermissionsServer
from app.classes.web.base_api_handler import BaseApiHandler
from app.classes.web.routes.api.refused import Refused
from app.classes.web.routes.api.servers.server.modrinth import (
    _authorize_mods,
    _refused,
    _run,
    _target,
    bedrock_status,
)

logger = logging.getLogger(__name__)

BEDROCK_ERROR_STATUS = {
    "NOT_SUPPORTED": 400,
    "INVALID_PORT": 400,
    "PORT_TAKEN": 409,
    "NOT_JAVA": 409,
    "GEYSERMC_UNREACHABLE": 502,
    "GEYSERMC_ERROR": 502,
}


def _may_configure(handler: BaseApiHandler, auth_data, server_id: str) -> bool:
    """Whether the user may change the server's start command."""
    mask = handler.controller.server_perms.get_lowest_api_perm_mask(
        handler.controller.server_perms.get_user_permissions_mask(
            auth_data[4]["user_id"], server_id
        ),
        auth_data[5],
    )
    return EnumPermissionsServer.CONFIG in (
        handler.controller.server_perms.get_permissions(mask)
    )


class ApiServersServerBedrockHandler(BaseApiHandler):
    """Let Bedrock players join: install (or update) Geyser and Floodgate
    and give Geyser its port: {"port", "platform" and "game_version"
    (optional, as for installs)}. A port other than Geyser's own goes into
    the start command, which needs the Config permission."""

    async def post(self, server_id: str):
        auth_data = _authorize_mods(self, server_id)
        if not auth_data:
            return
        try:
            try:
                body = json.loads(self.request.body)
            except json.decoder.JSONDecodeError as ex:
                raise Refused(400, "INVALID_JSON", str(ex)) from ex
            if not isinstance(body, dict):
                raise Refused(400, "INVALID_JSON", "Send a JSON object")
            server_data, platform, game_version = _target(
                self,
                server_id,
                {
                    "platform": body.get("platform"),
                    "game_version": body.get("game_version"),
                },
            )
            servers = self.controller.servers.get_all_defined_servers()
            port = bedrock.check_port(body.get("port"), server_data, servers)
            command = bedrock.command_with_port(
                server_data["execution_command"], server_data["path"], port
            )
            if command != server_data["execution_command"] and not _may_configure(
                self, auth_data, server_id
            ):
                raise Refused(
                    400,
                    "NOT_AUTHORIZED",
                    f"Giving Geyser port {port} changes the start command,"
                    " which needs the Config permission",
                )
            result = await _run(
                bedrock.setup, server_data, platform, game_version, port
            )
        except modrinth.ModrinthError as ex:
            if ex.code in BEDROCK_ERROR_STATUS:
                Refused(BEDROCK_ERROR_STATUS[ex.code], ex.code, str(ex)).send(self)
            else:
                _refused(ex).send(self)
            return
        except Refused as ex:
            ex.send(self)
            return
        except OSError as ex:
            logger.exception("Could not set up Geyser and Floodgate")
            Refused(500, "INSTALL_FAILED", str(ex)).send(self)
            return

        command_changed = result["command"] != server_data["execution_command"]
        if command_changed:
            server_obj = self.controller.servers.get_server_obj(server_id)
            server_obj.execution_command = result["command"]
            self.controller.servers.update_server(server_obj)
            server_data["execution_command"] = result["command"]
        files = ", ".join(
            item["file"] for item in result["installed"] if not item["up_to_date"]
        )
        self.controller.management.add_to_audit_log(
            auth_data[4]["user_id"],
            f"let Bedrock players join server {server_data['server_name']}"
            f" (port {port}{'; installed ' + files if files else ''})",
            server_id,
            self.get_remote_ip(),
        )
        svr = self.controller.servers.get_server_instance_by_id(server_id)
        # The start command is for users with the Config permission
        del result["command"]
        result["command_changed"] = command_changed
        result["restart_needed"] = bool(svr.check_running())
        result["bedrock"] = await _run(bedrock_status, self, server_data, platform)
        self.finish_json(200, {"status": "ok", "data": result})
