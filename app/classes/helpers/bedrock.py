"""Let Bedrock players (phones, tablets, consoles, Windows) join a Minecraft
Java server.

Geyser (geysermc.org) translates between Bedrock and Java, and Floodgate
lets Bedrock players in without a Java account. Geyser comes from Modrinth.
Floodgate comes from Modrinth on Fabric, Quilt and NeoForge; the plugin is
not on Modrinth, so on Paper, Spigot and the proxies it comes from
GeyserMC's own download site (with its sha256 checksum). Geyser turns on
Floodgate's login by itself when both are on the same server.

Bedrock players reach Geyser on its own port: 19132 unless set otherwise,
over both TCP and UDP since Bedrock moved to NetherNet (TCP carries the
signaling, UDP the game). When another server already uses that port,
Crafty gives Geyser another one with its system property -DgeyserUdpPort
in the start command, which GeyserMC made for hosting panels and which
wins over Geyser's config.yml. Crafty cannot open ports on a router or
firewall, or publish them in Docker: the page says which port to open.
"""

import hashlib
import json
import logging
import re
import zipfile
from pathlib import Path
from urllib.parse import quote

import requests

from app.classes.helpers import modrinth
from app.classes.helpers.modrinth import ModrinthError

logger = logging.getLogger(__name__)

GEYSER_PROJECT = "wKkoqHrH"
FLOODGATE_PROJECT = "bWrNNfkb"
VIAVERSION_PROJECT = "P1OZGk5p"
GEYSERMC_API = "https://download.geysermc.org/v2/projects"
DEFAULT_PORT = 19132
# Ports below 1024 need root on Linux
MIN_PORT = 1024
MAX_PORT = 65535

# The servers Geyser runs on: the platform to find Geyser with on Modrinth
# (Folia runs the Paper plugin), and Floodgate's download on GeyserMC's site
# (None: Floodgate comes from Modrinth)
PLATFORMS = {
    "paper": ("paper", "spigot"),
    "purpur": ("purpur", "spigot"),
    "folia": ("paper", "spigot"),
    "spigot": ("spigot", "spigot"),
    "velocity": ("velocity", "velocity"),
    "waterfall": ("waterfall", "bungee"),
    "bungeecord": ("bungeecord", "bungee"),
    "fabric": ("fabric", None),
    "quilt": ("quilt", None),
    "neoforge": ("neoforge", None),
}
# How the jars name themselves (plugin.yml, bungee.yml, velocity-plugin.json,
# fabric.mod.json, neoforge.mods.toml), lower case
GEYSER_IDS = frozenset(
    {
        "geyser-spigot",
        "geyser-bungeecord",
        "geyser",
        "geyser-velocity",
        "geyser-fabric",
        "geyser_neoforge",
    }
)
FLOODGATE_IDS = frozenset({"floodgate"})
# The Geyser plugin on these speaks only the newest Minecraft version to the
# server: an older server needs ViaVersion (Geyser says so in its log). On
# Fabric and NeoForge there is a Geyser build for each Minecraft version; a
# proxy takes the newest version itself.
NEEDS_VIAVERSION = ("paper", "purpur", "folia", "spigot")

_PORT_FLAG = re.compile(r"(?<!\S)-DgeyserUdpPort=(\S*)")
_PORT_FLAG_WITH_SPACE = re.compile(r"[ \t]+-DgeyserUdpPort=\S*")
_FIRST_WORD = re.compile(r"""\s*("[^"]*"|'[^']*'|\S+)""")
_YAML_NAME = re.compile(r"""(?m)^name:\s*["']?([^"'\s#]+)""")
_TOML_MOD_ID = re.compile(r"""(?m)^\s*modId\s*=\s*["']([^"']+)["']""")
_YAML_PORT = re.compile(r"""\s+port:\s*["']?(\d{1,5})["']?\s*(?:#.*)?$""")
_SHA256 = re.compile(r"^[0-9a-f]{64}$")
# How much of a jar's description file is read
_META_LIMIT = 256 * 1024


def _read(jar: zipfile.ZipFile, name: str) -> str:
    with jar.open(name) as f:
        return f.read(_META_LIMIT).decode("utf-8", "replace")


def jar_id(path) -> str:
    """The plugin or mod id a jar gives itself, lower case ("" if none)."""
    try:
        with zipfile.ZipFile(path) as jar:
            names = set(jar.namelist())
            for meta in ("plugin.yml", "paper-plugin.yml", "bungee.yml"):
                if meta in names:
                    found = _YAML_NAME.search(_read(jar, meta))
                    if found:
                        return found.group(1).lower()
            for meta in ("velocity-plugin.json", "fabric.mod.json", "quilt.mod.json"):
                if meta in names:
                    data = json.loads(_read(jar, meta))
                    found = data.get("id") or (data.get("quilt_loader") or {}).get("id")
                    if found:
                        return str(found).lower()
            for meta in ("META-INF/neoforge.mods.toml", "META-INF/mods.toml"):
                if meta in names:
                    found = _TOML_MOD_ID.search(_read(jar, meta))
                    if found:
                        return found.group(1).lower()
    except (OSError, zipfile.BadZipFile, ValueError, AttributeError):
        pass
    return ""


def find(server_path, platform: str) -> dict:
    """Geyser's and Floodgate's files in the plugins or mods folder (also
    turned off ones): {"geyser": [...], "floodgate": [...]}, each a list of
    modrinth.local_jars entries."""
    folder = modrinth.jar_folder(server_path, platform)
    found = {"geyser": [], "floodgate": [], "viaversion": []}
    for jar in modrinth.local_jars(server_path, platform):
        name = jar_id(folder / jar["file"])
        if name in GEYSER_IDS:
            found["geyser"].append(jar)
        elif name in FLOODGATE_IDS:
            found["floodgate"].append(jar)
        elif name == "viaversion":
            found["viaversion"].append(jar)
    return found


def has_geyser(server_path) -> bool:
    """Whether a server has Geyser turned on, whatever its type (for other
    servers: only jars with "geyser" in their name are opened)."""
    for base in ("plugins", "mods"):
        try:
            paths = list(Path(server_path, base).iterdir())
        except OSError:
            continue
        for path in paths:
            name = path.name.lower()
            if "geyser" in name and name.endswith(".jar") and path.is_file():
                if jar_id(path) in GEYSER_IDS:
                    return True
    return False


def command_port(command: str):
    """The port the start command gives Geyser, or None."""
    found = _PORT_FLAG.search(command or "")
    if found and found.group(1).isdigit():
        return int(found.group(1))
    return None


def _yaml_port(path: Path):
    """bedrock: port: from Geyser's config.yml, or None."""
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return None
    in_bedrock = False
    indent = None
    for line in lines:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line[0].isspace():
            in_bedrock = line.split("#")[0].strip() == "bedrock:"
            indent = None
            continue
        if not in_bedrock:
            continue
        depth = len(line) - len(line.lstrip())
        if indent is None:
            indent = depth
        if depth == indent:
            found = _YAML_PORT.match(line)
            if found:
                return int(found.group(1))
    return None


def config_port(server_path):
    """The port in Geyser's config.yml (plugins/Geyser-Spigot,
    config/Geyser-Fabric, ...), or None before Geyser's first start."""
    for base in ("plugins", "config"):
        try:
            folders = sorted(Path(server_path, base).iterdir())
        except OSError:
            continue
        for folder in folders:
            config = folder / "config.yml"
            if "geyser" in folder.name.lower() and config.is_file():
                port = _yaml_port(config)
                if port:
                    return port
    return None


def bedrock_port(server_path, command: str):
    """Geyser's port and where it comes from: "command" (the system
    property), "config" (Geyser's config.yml) or "default"."""
    port = command_port(command)
    if port:
        return port, "command"
    port = config_port(server_path)
    if port:
        return port, "config"
    return DEFAULT_PORT, "default"


def _bedrock_server_ports(server_path) -> list:
    """A Bedrock server's own ports (IPv4 and IPv6) from server.properties."""
    ports = {"server-port": 19132, "server-portv6": 19133}
    try:
        text = Path(server_path, "server.properties").read_text(
            encoding="utf-8", errors="replace"
        )
    except OSError:
        return list(ports.values())
    for line in text.splitlines():
        key, _, value = line.partition("=")
        if key.strip() in ports and value.strip().isdigit():
            ports[key.strip()] = int(value.strip())
    return list(ports.values())


def used_ports(servers, server_id) -> dict:
    """The ports the other servers use, with a server's name for each: their
    Java port, a Bedrock server's ports and Geyser's port."""
    used = {}
    for server in servers:
        if str(server.get("server_id")) == str(server_id):
            continue
        name = server.get("server_name") or str(server.get("server_id"))
        path = server.get("path") or ""
        ports = []
        if server.get("server_port"):
            ports.append(int(server["server_port"]))
        if server.get("type") == "minecraft-bedrock":
            ports += _bedrock_server_ports(path)
        elif path and has_geyser(path):
            ports.append(bedrock_port(path, server.get("execution_command", ""))[0])
        for port in ports:
            used.setdefault(port, name)
    return used


def free_port(used: dict, java_port=None) -> int:
    """The first port from 19132 that no other server uses."""
    port = DEFAULT_PORT
    while port in used or port == java_port:
        port += 1
    return port


def status(server_data: dict, platform, servers) -> dict:
    """What the Mods tab shows about Bedrock players."""
    if platform not in PLATFORMS:
        return {"supported": False, "platform": platform}
    path = server_data["path"]
    found = find(path, platform)
    port, source = bedrock_port(path, server_data["execution_command"])
    used = used_ports(servers, server_data["server_id"])
    java_port = server_data.get("server_port")
    set_up = bool(found["geyser"])
    if not set_up and source == "default":
        # Not used yet: offer a port no other server has
        port = free_port(used, java_port)
    return {
        "supported": True,
        "platform": platform,
        "geyser": [jar["file"] for jar in found["geyser"]],
        "floodgate": [jar["file"] for jar in found["floodgate"]],
        "geyser_on": any(jar["enabled"] for jar in found["geyser"]),
        "floodgate_on": any(jar["enabled"] for jar in found["floodgate"]),
        "port": port,
        "port_from": source,
        "port_taken_by": used.get(port) if set_up else None,
    }


def check_port(port, server_data: dict, servers) -> int:
    """The port as a number, if it can be Geyser's on this server."""
    try:
        port = int(port)
    except (TypeError, ValueError) as ex:
        raise ModrinthError("INVALID_PORT", "The port must be a number") from ex
    if not MIN_PORT <= port <= MAX_PORT:
        raise ModrinthError(
            "INVALID_PORT", f"The port must be from {MIN_PORT} to {MAX_PORT}"
        )
    if port == server_data.get("server_port"):
        raise ModrinthError(
            "PORT_TAKEN", f"Port {port} is this server's Java port: choose another"
        )
    taken = used_ports(servers, server_data["server_id"]).get(port)
    if taken:
        raise ModrinthError(
            "PORT_TAKEN", f"Port {port} is used by {taken}: choose another"
        )
    return port


def command_with_port(command: str, server_path, port: int) -> str:
    """The start command giving Geyser this port. The system property is
    left out when Geyser's config.yml (or its default) already gives it."""
    stripped = _PORT_FLAG_WITH_SPACE.sub("", command or "")
    if port == (config_port(server_path) or DEFAULT_PORT):
        return stripped
    first = _FIRST_WORD.match(stripped)
    if not first or "java" not in first.group(1).lower():
        raise ModrinthError(
            "NOT_JAVA",
            "The start command does not start Java, so Crafty cannot give Geyser"
            f" its port: set port: {port} under bedrock: in Geyser's config.yml",
        )
    end = first.end()
    return f"{stripped[:end]} -DgeyserUdpPort={port}{stripped[end:]}"


def _sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _geysermc_latest(project: str) -> dict:
    """The newest build of a project on GeyserMC's download site."""
    try:
        response = requests.get(
            f"{GEYSERMC_API}/{project}/versions/latest/builds/latest",
            headers={"User-Agent": modrinth.USER_AGENT},
            timeout=modrinth.TIMEOUT,
        )
    except OSError as ex:  # requests' errors are OSErrors too
        raise ModrinthError("GEYSERMC_UNREACHABLE", f"GeyserMC: {ex}") from ex
    if response.status_code != 200:
        raise ModrinthError(
            "GEYSERMC_ERROR", f"GeyserMC answered {response.status_code}"
        )
    try:
        build = response.json()
        return {
            "version": str(build["version"]),
            "build": int(build["build"]),
            "downloads": dict(build.get("downloads") or {}),
        }
    except (ValueError, KeyError, TypeError) as ex:
        raise ModrinthError(
            "GEYSERMC_ERROR", "GeyserMC sent an unreadable answer"
        ) from ex


def install_floodgate_plugin(server_path, platform: str, kind: str, busy_key: str):
    """Floodgate from GeyserMC's site into the plugins folder (kind: spigot,
    velocity or bungee). Returns an install entry like modrinth.install's."""
    with modrinth.only_one(busy_key):
        build = _geysermc_latest("floodgate")
        file = build["downloads"].get(kind) or {}
        name = file.get("name")
        sha256 = str(file.get("sha256") or "").lower()
        if not modrinth.safe_jar_name(name) or not _SHA256.match(sha256):
            raise ModrinthError("BAD_FILE", "GeyserMC gave no usable Floodgate file")
        folder = modrinth.jar_folder(server_path, platform)
        folder.mkdir(exist_ok=True)
        target = folder / name
        version = f"{build['version']}-b{build['build']}"
        entry = {
            "project_id": None,
            "file": name,
            "version": version,
            "replaced": None,
            "up_to_date": target.is_file() and _sha256_of(target) == sha256,
        }
        if not entry["up_to_date"]:
            url = (
                f"{GEYSERMC_API}/floodgate/versions/{quote(build['version'], safe='')}"
                f"/builds/{build['build']}/downloads/{quote(kind, safe='')}"
            )
            modrinth.download(url, target, sha256=sha256)
        return entry


def _version_key(version: str):
    """ "1.21.4" -> (1, 21, 4), "26.3" -> (26, 3); None for a snapshot."""
    if not re.fullmatch(r"\d+(\.\d+){0,3}", version or ""):
        return None
    return tuple(int(part) for part in version.split("."))


def needs_viaversion(platform: str, game_version, geyser_version: dict) -> bool:
    """Whether the server is older than the newest Minecraft version this
    Geyser speaks (or its version is not known)."""
    if platform not in NEEDS_VIAVERSION:
        return False
    newest = max(
        (
            key
            for key in map(_version_key, geyser_version.get("game_versions") or [])
            if key
        ),
        default=None,
    )
    have = _version_key(game_version)
    return newest is None or have is None or have < newest


def _install_geyser(server_path, platform: str, game_version, busy_key: str):
    """Geyser from Modrinth; returns modrinth.install's result and the
    Modrinth version installed."""
    found_with = PLATFORMS[platform][0]
    try:
        version = modrinth.best_version(GEYSER_PROJECT, found_with, game_version)
        result = modrinth.install(
            server_path,
            found_with,
            game_version,
            GEYSER_PROJECT,
            busy_key,
            version["id"],
        )
    except ModrinthError as ex:
        if ex.code != "NO_COMPATIBLE_VERSION":
            raise
        name = modrinth.PLATFORM_NAMES.get(platform, platform)
        needs = "" if platform in modrinth.PROXIES else f" {game_version or ''}"
        raise ModrinthError(
            ex.code, f"Geyser has no version for {name}{needs.rstrip()}"
        ) from ex
    return result, version


def _install_viaversion(server_path, game_version, busy_key: str):
    """ViaVersion from Modrinth (its plugin is listed for Paper, and runs on
    Spigot too). Returns modrinth.install's result, or the reason it failed."""
    try:
        return modrinth.install(
            server_path, "paper", game_version, VIAVERSION_PROJECT, busy_key
        )
    except ModrinthError as ex:
        return {"installed": [], "missing": [f"ViaVersion ({ex})"]}


def setup(server_data: dict, platform, game_version, port: int) -> dict:
    """Install (or update) Geyser and Floodgate, and ViaVersion when Geyser
    needs it, and take out other copies of Geyser and Floodgate (an old
    file, a turned off one). The caller checked the port and saves the start
    command returned in "command".

    Returns {"installed": [...], "removed": [files], "missing": [...],
    "command": the start command, "port": port}.
    """
    if platform not in PLATFORMS:
        name = modrinth.PLATFORM_NAMES.get(platform, "this server")
        raise ModrinthError(
            "NOT_SUPPORTED",
            f"Geyser does not run on {name}: it needs Paper, Spigot, Purpur,"
            " Folia, Fabric, NeoForge, Velocity or BungeeCord",
        )
    path = server_data["path"]
    busy_key = str(server_data["server_id"])
    command = command_with_port(server_data["execution_command"], path, port)
    geyser, geyser_version = _install_geyser(path, platform, game_version, busy_key)
    installed = list(geyser["installed"])
    missing = list(geyser["missing"])
    via_on = [jar for jar in find(path, platform)["viaversion"] if jar["enabled"]]
    if needs_viaversion(platform, game_version, geyser_version) and not via_on:
        via = _install_viaversion(path, game_version, busy_key)
        installed += via["installed"]
        missing += via["missing"]
    kind = PLATFORMS[platform][1]
    if kind:
        floodgate = install_floodgate_plugin(path, platform, kind, busy_key)
        installed.append(floodgate)
    else:
        result = modrinth.install(
            path, PLATFORMS[platform][0], game_version, FLOODGATE_PROJECT, busy_key
        )
        floodgate = result["installed"][0]
        installed += result["installed"]
        missing += result["missing"]
    keep = {geyser["installed"][0]["file"], floodgate["file"]}
    folder = modrinth.jar_folder(path, platform)
    removed = []
    found = find(path, platform)
    for jar in found["geyser"] + found["floodgate"]:
        if jar["file"] not in keep:
            (folder / jar["file"]).unlink(missing_ok=True)
            removed.append(jar["file"])
    return {
        "installed": installed,
        "removed": removed,
        "missing": missing,
        "command": command,
        "port": port,
    }
