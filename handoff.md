# Better Crafty: handoff notes

This file is the project's memory. Sessions 1-11 ran in temporary cloud
containers, so only what is committed survives. It records what has been
done, what is unfinished, and how to set up and test on any machine. Keep it
up to date: add the owner's request, a section per session, and a row in the
commits table.

## Start here

**State (2026-11-26, session 17, stopped by the owner):** the fourth
bigger feature, Bedrock players (Geyser + Floodgate on the Mods tab), is in
and pushed; see "Session 17" for what is left (Docker and README ports for
TCP, unit tests, trying it with a real Bedrock client). Next after that:
server software updates, then the crash explainer. **Do not** update the
README screenshots or make a release until the owner says so.

**State (2026-11-12, session 16, done):** three of the bigger features are
in: a new server from a Modrinth modpack (a Modpack tab in the new server
pages), Modrinth data packs on the Mods tab (vanilla servers too), and mod
update notices (a badge on the dashboard and the Mods tab, and a scheduled
"Update mods and plugins" task that backs up first). See "Session 16".
Forge, NeoForge and Quilt packs could not be tried here (the cloud
container may not run downloaded installers); the owner should try one of
each. Next: the other bigger features from "Suggestions for later" in
"Session 13" (Bedrock players, server software updates, crash explainer).
**Do not** update the README screenshots or make a release until the owner
says so.

**State (2026-10-29, session 15):** Terminal, Config and
Backups cleaned up in the dashboard's style, and the Unraid template now
uses our image, and items inside shulker boxes can be clicked for their
details (see "Session 15"). Next, in this order: the special items (banners,
pots, heads, copper golem statues), then the bigger features in the order
picked in "Session 15". **Do not** update the README screenshots or make a
release until the owner says so.

**State (2026-10-29, session 13):** the Mods tab was tried on real Forge
and NeoForge servers made and run by Crafty, which found and fixed an
upstream bug: Forge 1.17 to 1.20.2 and NeoForge servers lost the memory
picked when creating them. See "Session 13". The owner was given a list of
ideas for later (in that section); nothing is in progress.

**State (2026-10-17, session 12, after the owner said "continue"):** the
Docker Hub release is done on our side: the image
`giorgospap777/better-crafty` was run and checked, moving from the original
Crafty and back was tested (Docker and Linux), the README's Install,
Updating and Moving sections use the image. The Release `v1.0.0` is out:
Docker Hub has `latest`, `1.0.0` and `1.0` (amd64 and arm64) and the page
text (see "Docker Hub page (done)"). Images go to Docker Hub only (the
owner's choice; see "Docker Hub only (done)"). The Modrinth installer's
first version is in (a Mods tab; see "Modrinth installer (first version)").
**Next: its follow-ups** (listed in that section). Older notes follow; see "Session 12" for the details. The owner approved a list of suggestions (update
check, tests on GitHub, versions, upstream, error pop-ups, then bigger
features). Items 1 to 5 are done, plus a fix for an upstream bug that made
saves fail with "database is locked". Of the bigger features, the restart
with in-game warnings, world tools and off-site backups are done; the
Modrinth installer's first version is in.
The owner finished the Docker Hub setup (secrets added); their Docker Hub
username is `giorgospap777`. The owner ran out
of usage at the end of session 12 and asked for these notes. Session 11 added the player's skin and the game's HUD layout to
the inventory, and reviewed the whole fork for serious bugs (four found and
fixed). The owner has not yet said which special items (banners, pots,
dragon/piglin heads, copper golem statues) they want drawn.
Done before: login, server pages, security fixes, README with screenshots,
player management (session 7), command suggestions in the Terminal
(session 8), portable test tools (session 9), and item pictures with a
game-style inventory (session 10).
Session 6 (test the Docker image, publish it, write the install, update
and migration docs) was finished in session 12. The owner works in cloud sessions; the steps below work
on any machine.

1. **Get the code.** `git clone https://github.com/GiorgosPap777/Better-Crafty.git`.
   The working branch `claude/login-server-admin-improvements-ctbqdu` is the
   repo default, so a fresh clone is already on it. In an existing clone:
   `git fetch origin && git checkout claude/login-server-admin-improvements-ctbqdu && git pull`.
2. **Set up and check** with "Development setup" below (about 10 minutes).
   You should see 396 passing pytest tests before changing anything.
3. **Finish the Modrinth installer's follow-ups** ("Modrinth installer
   (first version)" in Session 12), unless the owner asks for something else.
4. Before you finish, update this file, commit and push (see "The project").

### How the owner likes to work

- Short, plain status updates and reports.
- **Subagents use far more of their usage than they expected: use them
  sparingly.** (They once allowed Haiku subagents; prefer doing the work
  yourself.)
- Ask when something is genuinely theirs to decide; otherwise pick the
  sensible option and say so.
- Never ask them to paste a password or token into the chat. For Docker Hub
  they run `docker login` themselves, or add repo secrets on GitHub.
- Don't put machine details (proxy addresses, environment values, local
  paths) into screenshots, the README or other committed files.

## The project

- A fork of **Crafty Controller 4.11.0** (Python Tornado + peewee/SQLite;
  jQuery + Bootstrap 4.3.1 + bootbox front end; Phosphor icons).
- Repo: `giorgospap777/better-crafty`. **All work is on branch
  `claude/login-server-admin-improvements-ctbqdu`.** It is the only branch
  on GitHub and the repo default, so the README shows on the front page.
- Push with `git push -u origin claude/login-server-admin-improvements-ctbqdu`.
  Do **not** open a PR unless the owner explicitly asks.
- Commit messages end with the attribution lines the session supplies.

### What the owner asked for (in their words)

1. "Fork crafty controller, and let's make some improvements. First, make the
   login screen a bit better because it is a bit buggy."
2. "Secondly, make the server administration and everything in the UI in
   general better. Then we will continue on from there. If you have any
   questions or problems, ask me."
3. "If you need to you can use haiku 5.5 subagents."
4. Asked for this handoff file because they were near their usage limit.
5. Session 2: the login felt "really buggy" in general (no single bug to
   name). "Don't do too much in this run." Asked for screenshots of every
   server management page so they could suggest changes, and said
   **subagents use far more usage than expected, so use them sparingly.**
6. Session 3: "Everything looks good. And the suggestions you said were more
   than I have thought, and they are really good, we might as well so get
   started." So the suggestions listed under Session 3 below were approved
   and built.
7. Session 5: asked what the SameSite risk was ("I didn't understand it"),
   said they don't embed Crafty in other sites, and asked for a README "in
   such a way so that if another person other than me goes to the repo
   understands what the changes are", with images. Done (see Session 5).
8. Session 6: "Now that I see it, the readme.md has not been changed. Could
   you also make a Docker image and publish it to Docker Hub? If you cannot
   create a new repo on Docker Hub, tell me. also have instructions on how
   to properly install it and run it, and how to migrate from the original
   Crafty controller." **Half done, see Session 6.**
9. Then moved the work to an agent on their own PC, because the cloud
   session lacked the tools they normally use, and asked for this handoff.
10. Session 7: "Ok I will do that later can you work on player management
    ( inventorys , statistics etc)". Done, see Session 7.
11. Session 8: "Could we implement a auto complison in the command like
    like in the game". Done, see Session 8.
12. Session 9: "Ok can we do the handoff.md thing now. Make sure that the
    new agent will be able to continue on no problem". Done: this file,
    `CLAUDE.md`, and test tools that work on any machine (see Session 9).
13. Session 10: "Ok I changed my mind let's iderete like this no need to
    move. Could we have the player management have the icem icon and the
    inv ui". So: keep working in cloud sessions, and show item pictures
    and an inventory like the game's. Done, see Session 10.
14. Session 11: "Okay, I thought about something we could do. Where you see
    the inventory of this of the player, could we move the health below the
    inventory on the left, the food below the inventory on the right, and
    the levels below the inventory above the health and the food, like it is
    on the real game? And if possible, could we have the skin of the player
    be visible? Also, make sure that there is not any catastrophic bugs or
    something, because I want to run my server with this." HUD and skin
    done; **bug review half done**, see Session 11.
15. Session 11, later: "Also, why do banners, decorated pots, dragon, piglin
    heads, copper golem statues and all of that cannot be shown as an
    image?" Answered in chat (see Session 11). Then the owner hit their
    usage limit, asked for this file to be brought up to date, and told
    the session to stop.
16. Session 11, next day: "ok finish what you were doing now". Done: the
    config page fix checked in a browser, the rest of the review, README.
17. Session 12: "Okay, now tell me if you have any suggestions, and also
    what do I need to do to also publish the image in Docker Hub to be
    easier to deploy." Answered in chat: Docker Hub steps (account, access
    token, two GitHub repo secrets, tell us the username) and a list of
    suggestions (see Session 12).
18. Session 12: "Okay, the suggestions you said are awesome. So, can we
    start doing them? I will do the Docker thing you mentioned in parallel,
    and when I'm done, I will tell you to check it." See Session 12.
19. Session 12, while off-site backups were being finished: "Okay, I did
    what you said, added the variables, and my username is
    (giorgospap777)". So the Docker Hub secrets are set and the Docker Hub
    username is `giorgospap777`.
20. Session 12, right after: "Okay, because I am getting lost to my
    session limit again. Could you write the handoff.md so that you know
    what you will need to do later to continue on later?" Done: off-site
    backups committed and pushed, and these notes.
21. Session 12: "Then stop to do any more work". Stopped.
22. Session 12, later: "Okay, you can continue now." Carried on with the
    Docker Hub release (see "Docker Hub release (done)"), after a
    fix that keeps going back to the original Crafty working ("Going back
    to the original Crafty" in "Off-site backups").
23. Session 12, after making the release: "Okay, I did what you said with
    the new release. Could we also add a description to the Docker Hub,
    because right now it has nothing?" The release's tag was `1.0.0`
    (no `v`), so no build ran and Docker Hub had no `latest`. See "Docker
    Hub page" in Session 12.
24. Session 12, after making a new Docker Hub token and re-tagging the
    release `v1.0.0`: "Okay, I did both steps, check Docker Hub now".
25. Session 12, asked whether to keep `ghcr.io`: "No, only published to
    Docker Hub." See "Docker Hub only (done)" in Session 12.
26. Session 12, after the Docker Hub work: "You have until 8 o'clock to
    continue your work, if the clock reaches 8 and you are still working
    stop". Used for the Modrinth installer's first version.
27. Session 12, right after: "If you can monitor the weekly limit
    periodically and if it reaches 98% wight the handoff.md and stop".
    The cloud session can read it: `list_events` (claude-code-remote MCP
    tools) on the session with kinds `["rate_limit_event"]` gives
    `unifiedWindows.seven_day.utilization` (0.91 at the start, 0.92 after
    the version list). Used for choosing a plugin version.
28. Session 12, near 8 o'clock: "Burn until 98%". Kept working past the
    time, until the weekly limit reaches 98%. Used for the run on a server
    started by Crafty itself (below).
29. Session 13 (2026-10-29), after the weekly limit reset: "Okay, now we
    can continue a bit. What is still open?"
30. Session 13, after the list: "Okay, start by whatever you think needs
    more attention. When you're done, tell me some suggestions on what we
    could add later and stop." Chose Forge (the biggest untested case);
    see "Session 13".
31. Session 14, with two screenshots (the server page's tab bar with
    "Update Center" alone on a second row, and the Dashboard): "ok could
    u start by doing a general cleanup and butification especialy on the
    screenshoted pages that re the most often visited". Started with those
    two pages; see "Session 14".
32. Session 15, after asking for suggestions: "Yeah, because not a lot of
    people are using it live right now, we will update the screenshot and
    pull out a new release later after we do more features. I will tell
    you when. Start with 3 and then we will move on to the bigger
    features. Also here, point the Android template to the our craft
    image, and also add the special items. Also found that when an item
    is on a sulker box, for example enchanted sword, I cannot see the
    enchantments of it because I cannot click it. Moreover, you can start
    with the bigger features after you do this, or you can do them in
    whatever order you want, you find best." ("3" was the Terminal,
    Config and Backups pages; "Android template" is the Unraid template.)
33. Session 16 (2026-11-12), after stopping a test run: "You can continue
    until my weekly limit hits 100% or it resets." Carried on with the
    modpacks.
34. Session 16, later: "The limit reset so pack thinks up" (voice typing
    for "pack things up"). Committed and pushed the mod update notices,
    updated these notes and stopped.
35. Session 17 (2026-11-26): "Continue". Set the cloud container up again
    and built Bedrock players (the next bigger feature).
36. Session 17, later: "Ok wrap up your work, push and stop". Committed,
    pushed, updated these notes and stopped.

### Questions still waiting on the owner

- Should a PR to `main` be opened? (Explained what it means; not opened.)
- (Answered in session 15: all of them.) Which special items (banners,
  pots, dragon/piglin heads, copper golem statues) to draw (session 11).
- (Answered in session 5.) The token cookie is now `SameSite=Lax`
  (`api/auth/login.py`, `api/auth/passkey.py`): the API turns XSRF checks
  off, so without it another site could call the API as the logged-in user.
  The owner does not embed Crafty in iframes on other sites, which is the
  one thing this breaks.
- `show_errors` defaults to true, so tracebacks reach the browser. Upstream
  choice.
- (Answered in session 15: yes, done.) `docker/unraid.xml` (the Unraid
  template) named the original image, its Discord and its Ko-fi.

## Commits so far

| Commit | What |
|---|---|
| `d3946c3f` | Login screen fixes and redesign |
| `360b0f92` | Server administration pages (shared server header, console) |
| `bc6fb12b` | UI pass 2: fixes across dashboard, settings, users, wizards, plus this handoff |
| `134253cf` | Handoff notes: screenshot review findings |
| `a353b966` | Stored XSS in file/backup pages, file manager bugs, JSON replacers |
| `e909ed94` | IDOR: schedules/webhooks/backups checked against the server; schedules API 500s |
| `a80352ca` | Config tab: game settings (server.properties) editor, memory fields, sections |
| `a65d5550` | Players tab: whitelist, operators, bans, names as text |
| `62f7e098` | Backups tab: last backup, copies kept, labelled actions |
| `386c539f` | File manager: readable types, path bar, phone actions |
| `7027dda7` | Metrics: CPU, memory, players charts; quick time ranges |
| `54455760` | Compact server header on phones |
| `c44b0f88` | Logs tab: filter above the log, empty state, link with Terminal |
| `1b91543a` | On/off switches, restore errors, snapshot confirm, editor double save |
| `e409e2fc` | Handoff notes for sessions 2-4, test scripts |
| `0374b193` | Login cookie `SameSite=Lax` |
| `8806e7ec` | README for visitors with before/after screenshots |
| `4e9e1244` | Dockerfile `ARG TARGETARCH` fix and fork labels; draft publish workflow; this handoff (session 6) |
| `b1e8df99` | Player management: every player, details window (inventory, ender chest, stats, advancements) (session 7) |
| `91fa95ee` | Terminal command suggestions like the game's chat box (session 8) |
| `3363122c` | Handoff for the owner's PC: `CLAUDE.md`, portable test tools, test data setup, role page fix (session 9) |
| `6ee33fd2` | Item pictures drawn from the Minecraft game; inventory, ender chest and tooltips like the game's (session 10) |
| `423d2a9c` | Player skin in the inventory; hearts, food and XP below the inventory like the game; 2x2 crafting grid (session 11) |
| `46684a64` | Bug-review fixes: safe `server.properties` writes, trailing backslash, memory flags, config memory boxes (session 11) |
| `3d3158b2` | End of the review: odd memory sizes in `test_config.js`, README skin and HUD, this handoff (session 11) |
| `57ed1545` | Update check reads this fork's GitHub releases; Better Crafty version; tests and Docker publish on GitHub Actions (session 12) |
| `7bbdc549` | Error pop-ups show the server's text as text; fix for "database is locked" after opening a backup's settings (session 12) |
| `5a900db6` | Restart with in-game warnings: panel menu, countdown with Cancel, schedules (session 12) |
| `2313ab81` | Players tab reads the new player folders of Minecraft 26.1 and newer (session 12) |
| `533866c8` | World tab: download the world as a zip, reset the Nether or the End (session 12) |
| `a08d0bff` | Off-site backups: copy zip backups to another disk, a network share or S3-compatible cloud storage, and bring them back (session 12) |
| `6ab39b36` | Off-site columns accept empty values, so the original Crafty can still add backups after using this fork (session 12) |
| `15f7b4df` | README: install from Docker Hub, updating, moving from Crafty and back; handoff for the release (session 12) |
| `3e8e605f` | Handoff: the tag push was refused, the owner makes the tag with the Release (session 12) |
| `90f0ef49` | Docker Hub page text and a workflow that copies it; release tags with or without `v` (session 12) |
| `39f3b3b1` | Handoff: the first Docker Hub page run was refused (token scope) (session 12); tagged `v1.0.0` |
| `ab260582` | Handoff: release 1.0.0 and the Docker Hub page checked (session 12) |
| `a379ce22` | Image published to Docker Hub only, no more `ghcr.io` (session 12) |
| `62f6769d` | Handoff: the Docker Hub only build passed (session 12) |
| `2fd74dea` | Modrinth installer: a Mods tab that finds plugins and mods for the server and installs them with what they need (session 12) |
| `1116acab` | Mods tab: turn jars off and on, remove them; list the jars when Modrinth cannot be reached (session 12) |
| `8d818089` | Mods tab: a Paper server was taken for NeoForge (its libraries folder); tried on real Paper and Fabric servers (session 12) |
| `3dfb42ba` | Mods tab: "Update all"; downloads always go to a new file, icons only over https (session 12) |
| `c525af64` | Mods tab: choose which version to install; Versions and Turn off readable on the dark theme (session 12) |
| `bf3e4766` | Mods tab: a Versions button on installed jars too; the bin button stays small at phone width (session 12) |
| `e9ca3c2f` | Handoff: the Mods code tried on a real Velocity proxy (session 12) |
| `de97f674` | Handoff: the Mods code tried on a real NeoForge server (session 12) |
| `905b0c2f` | Mods tab: NeoForge's Minecraft version also from its library folder (session 12) |
| `c6190f06` | Mods tab: fix the pylint failure on GitHub (`pick_version`'s argument clashed with the new `versions()`; GitHub's newer pylint flags it, the local one did not) (session 12) |
| `c22b879a` | Mods tab: tried on a Paper server run by Crafty itself; the Turn on message names the jar without `.disabled` (session 12) |
| `6beb7ce7` | Forge 1.17 to 1.20.2 and NeoForge servers keep the memory picked when creating them; 1 GB is 1024M; the Mods tab tried on Forge and NeoForge servers made by Crafty (session 13) |
| `8f64257b` | Dashboard redone (stat tiles with bars, cleaner servers table and phone cards, live online/offline counts); server tabs in one row that scrolls; host CPU no longer divided by the cores; Backup tab lit on the add/edit backup pages (session 14) |
| `2c9763ce` | Terminal, Config and Backups cleaned up; Unraid template uses our image (session 15) |
| `3dc8470d` | Items inside shulker boxes and bundles can be clicked for their details (session 15) |
| `f3fb5a78` | Pictures for banners, decorated pots, dragon and piglin heads, copper golem statues; faces drawn with a depth buffer (session 15) |
| `619abe09` | New server from a Modrinth modpack (.mrpack): a Modpack tab that searches Modrinth or takes an upload; sets up Fabric, Quilt, Forge, NeoForge or vanilla with the right Java (session 16) |
| `f97d5356` | Remove an unused test argument (GitHub's pylint failed on it) (session 16) |
| `96a59763` | Data packs on the Mods tab: search, install, update, turn off and remove Modrinth data packs in the world's `datapacks` folder; vanilla servers open on it (session 16) |
| `ccc727a5` | Mod update notices: a badge on the dashboard and the Mods tab when mods, plugins or data packs have updates; a scheduled "Update mods and plugins" task that backs up first (session 16) |
| (this commit) | Bedrock players: a card on the Mods tab installs Geyser and Floodgate (and ViaVersion when needed) and gives Geyser a free port (session 17) |

### 1. Login (`d3946c3f`)

- `app/classes/web/routes/api/auth/login.py`: missing `return` after the 429
  cooldown and after a backup-code error (both fell through and kept running);
  returns `MFA_REQUIRED` (401) when the password is right but a TOTP code is
  needed, so the page can show a 2FA step; translated "account disabled".
- `app/classes/web/public_handler.py`: `safe_next_url()` blocks open
  redirects via `?next=`; `/logout` with no session no longer errors;
  logged-in users visiting `/login` go to the dashboard; passes
  `passkey_enabled` to the page.
- `app/frontend/templates/public/login.html` +
  `static/assets/css/partial/crafty-login_page.css`: rewritten page with a
  2FA step, show/hide password, cooldown countdown, forgot-password
  confirmation, `next` redirect, passkeys.
- Tests: `tests/classes/web/test_public_handler.py`.

### 2. Server administration (`360b0f92`)

- `panel/parts/details_stats.html`: one shared server header for all server
  tabs (`serverOverview` IIFE): live stats via `/stats` API, start/stop/
  restart/kill with pending states, kill confirmation, "updating" state.
  `panel/parts/server_title.html`, `css/partial/crafty-server-overview.css`
  (includes `.btn-ghost`).
- `panel/server_term.html` + `css/partial/crafty-terminal.css`: console
  toolbar, command history (up/down), 2000-line cap, jump-to-bottom button,
  focus without scrolling the page.
- `app/classes/models/server_stats.py`: memory shown human-readable
  (`mem_raw` kept for maths).
- `app/classes/shared/server.py`: **EULA bug** fixed: new
  `is_eula_accepted(eula_path)` (the old readline check could misread the
  file). Kill now also removes the `save_stats` job.
- `app/classes/shared/tasks.py`: kill now broadcasts `send_start_reload`, so
  open pages update (before, they never noticed).
- Tests: `tests/classes/shared/test_eula.py`.

### 3. UI pass 2 (`bc6fb12b`)

Back end:
- `api/roles/index.py`: role creation passed `mfa_required` wrongly; now
  `data.get("mfa_required", False)`.
- `api/servers/index.py`: port check used the wrong key and default; now
  reads `{monitoring_type}_monitoring_data.port`, defaults 25565 / 19132, and
  rejects non-int or out-of-range ports.
- `controllers/passkey_controller.py`: deleting your last passkey now turns
  password login back on (otherwise the user was locked out). Tests:
  `tests/classes/shared/test_passkey_delete.py`.

Dashboard (`panel/dashboard.html`, `css/crafty.css`):
- Sideways-scroll hint for the server table at 576–1000px widths
  (remembered in localStorage).
- Mobile action buttons got their own ids (`m_controls{id}`) and are updated
  along with desktop ones; CSS specificity fix so they render as buttons.
- Fixed broken `</h4>`, server description span always present, memory
  tooltips use `total_mem`, new `update_player_totals()` (null-safe),
  player counts use `pinged`, command send has error handling + XSRF header,
  "stop all" catches errors, threshold colours (`<= 66`, `<= 75`) fixed.

Everywhere else:
- `base.html`: no crash when the websocket is unavailable (HTTP); removed the
  dead announcements dropdown code; support-log progress bar guard.
- `notify.html`: no duplicate notifications or click handlers on re-render;
  polling survives errors; bell no longer jumps the page; aria-label
  (new `notify.announcements` key in `en_EN.json`).
- Server wizards (`server/*.html`): JSON replacers no longer turn names like
  `"1.20"` into numbers; bedrock modal id fix; EULA dialogs check the form is
  valid first; steam default option; Java `mem_min`/`mem_max` selectors;
  `send_server` rewritten to block double submits and report errors; port
  `max="65535"`.
- Users/roles/settings: OTP page button disabling and alert timing;
  backup-code renew icon works from settings (`backupCodes.js` handles
  `.renew-codes` with a `data-id`); new user without password now asks for
  one instead of failing silently; role name replacer fix; `config_json`
  replacer no longer mangles arrays; spinners reset on error; API-key name
  escaped in the confirm dialog.
- Small: `server_webhooks.html` table toggle, `denied.html` dead JS,
  `blank_base.html` duplicate script, `server_file_edit.html` title.

## Sessions 2-4

Everything the first audit listed (XSS, file manager bugs, JSON replacers,
false success messages, websocket crash, double submits, port max) and every
bug found in the session 2 screenshots is now fixed. Commit messages above
have the details; the notes below are what is useful when changing the code.

### Security fixes

- `a353b966`: file and folder names were put into `innerHTML` unescaped
  (stored XSS). New `escapeHtml()` in `static/assets/js/shared/misc.js`
  (loaded on every page via `base.html` and `blank_base.html`). Use it for
  any value built into HTML strings, including bootbox titles/messages
  (bootbox treats them as HTML).
- `e909ed94`: schedule, webhook and backup endpoints and edit pages loaded
  items by id without checking the server in the URL (IDOR). They now 404.
- `a65d5550`: player names from the status ping were HTML / inline onclick.

### New APIs and helpers

- `GET/PATCH /api/v2/servers/<id>/properties` (`api/servers/server/
  properties.py`): reads/writes common server.properties keys, rewrites only
  changed lines, `\uXXXX` for non-ASCII on Java.
- Server PATCH accepts `mem_min` / `mem_max` (MiB); only `-Xms`/`-Xmx`
  in the start command change.
- `GET /api/v2/servers/<id>/players` (`players.py`): online/cached players,
  banned, whitelist + whitelist on/off, ops (from the game's JSON files).
- `GET /api/v2/servers/<id>/tasks` lists schedules (was a 500).
- `misc.js`: `escapeHtml()`, `bindEnabledSwitches()` (schedule/webhook
  on/off switches; flips only after the PATCH succeeds, keeps wide table,
  phone table and details popup in step, re-syncs on DataTables redraw).
- Translations: only `en_EN.json` is updated. Edit it with Python's `json`,
  sort just the section you touched, write with `indent=4,
  ensure_ascii=False` plus a trailing newline.

### Session 3: what the owner approved, and how it was built

- **Config tab** (`server_config.html`, `crafty-config.css`): sections
  (General, Game settings, Startup, Status checks, Crashes and shutdown),
  sticky save bar, unsaved-changes warning, danger zone. `#game-settings`
  anchor is linked from the Players tab.
- **Players tab** (`server_admin_controls.html`, `parts/server_players.html`,
  `crafty-players.css`): commands go through `/stdin`; lists reload from
  `/players` 1.5 s later. Hytale uses `op add/remove` and `unban`.
- **Backups tab** (`server_backup.html`, `crafty-backup-list.css`,
  `backup_mgr.py` summaries).
- **File manager** (`files.js`, `server_files.html`, `crafty-files.css`):
  `fileTypeName()` map; path bar crumbs use paths **relative** to the
  server folder (a leading `/` is treated as absolute by the files API and
  fails the traversal check); columns other than name/options are
  `d-none d-sm-table-cell`, phones get a meta line instead; the options
  button opens the context menu under itself when used from the keyboard
  (`context-menu.js`).
- **Metrics** (`server_metrics.html`): three Chart.js charts (CPU, memory,
  players; players only for Java/Hytale) with zoom/pan kept in sync
  (`syncTimeAxis`), preset ranges from `data['time_range_presets']`,
  default last hour (`panel_handler.py`).
- **Phone header** (`details_stats.html`, `crafty-server-overview.css`):
  below 576px the title row and extra stats hide behind "More details".
- **Logs** (`server_logs.html`): "Hide lines containing" filter with chips,
  hidden count, empty state, link to the Terminal, and "Older logs" link
  from the Terminal. **Not merged into the Terminal tab** as first
  suggested: Logs and Terminal have separate permissions (LOGS vs
  TERMINAL), so merging would change who can see what. Told the owner.
- Session 4 (`1b91543a`): schedule/webhook switches, restore spinner on
  error, snapshot restore confirmation (snapshot restore **deletes the
  server folder** first, see `backup_mgr.snapshot_restore`), editor saves
  one at a time (`editor.js` `save()` queues one follow-up save).

### Template gotchas (cost time before)

- Never wrap a `{{ ... }}` or `{% ... %}` expression across lines: Tornado
  raises a SyntaxError on the whole page. Compute with `{% set x = ... %}`.
- Check a template compiles before restarting:
  `python -c "from tornado.template import Loader;
  Loader('app/frontend/templates').load('panel/X.html')"` (in the venv).
- Pass strings to JS with
  `{% raw json_encode({key: translate(section, key, data['lang']) for key in [...]}) %}`.
- jQuery `.data()` caches values; change state with `.attr()` +
  `getAttribute`, or `.data(key, value)`, never mix.

### Still open

- A 424 response shows in the console on the metrics and header pages; it
  comes from a request unrelated to these changes (not investigated).
- The editor page never reaches Playwright's `networkidle`; tests use `load`.

### Deliberately not changed (checked, not bugs)

- Hytale "download_exe" doesn't redirect after create: on purpose, the
  `hytale_auth` websocket event does the redirect.
- Enrolling TOTP clears the `token` cookie: on purpose, forces a re-login
  so the session carries the MFA claim.
- Ko-fi / Patreon errors on the Contribute page come from their embeds.
- "No internet" popup when starting a server: sandbox only.

### Put off for later

- Settings: preset/tier rows silently dropped; activity-log and custom-login
  fetch failures not shown; add-user page uses `id=-1`; passkeys over HTTP
  give a confusing message.
- Dashboard accessibility and hard-coded English strings.
- Wizard nits: `roles_select` scoping, duplicate ids, bedrock "Server Upload"
  string.

## Session 5: README and screenshots

- The owner asked for a README that explains the fork to other people, with
  pictures. `README.md` now has: summary table, before/after screenshots per
  area, bug and security fix lists, install from source (the upstream Docker
  images do not include these changes), credits and license.
- Screenshots live in `docs/screenshots/<name>-before|after.png|jpg`
  (`docs/` is in `.dockerignore`). To retake them:
  1. Make an upstream copy of your test Crafty, data included: copy the
     whole folder (with `app/config/`, `servers/`, `backups/`), then
     `git archive fe65b372 | tar -x -C <copy>` to put the plain Crafty
     4.11.0 code (commit `fe65b372`) over it. `tar` is built into Windows
     10 and newer.
  2. Start server 1 in each first so the header shows live numbers. With
     the copy running (`python main.py -d -i` in the copy), run
     `node readme_shots.js before <dir>` from `dev/handoff-tools/`; stop
     it, start the fork and run `node readme_shots.js after <dir>`. Both
     use port 8443, so only one can run at a time.
  3. Look at every image before committing it: no machine details (paths,
     user names, environment values) in the Terminal or anywhere else.
     The cloud containers printed `JAVA_TOOL_OPTIONS` into the console,
     which is why `start.sh` unsets it.
  4. Use clean test data (normal player names and files); the XSS test
     files and players look odd in a README.
  5. Shrink: `convert X.png -strip -define png:compression-level=9`, and
     JPEG (`-quality 84`) for the login shots (photo background).

## Session 6: Docker image, install and migration docs (done in session 12)

The request is item 8 in "What the owner asked for". It was handed off
part-way through and finished in session 12 (see "Docker Hub release
(done)" there); the notes below are kept for the background. The README
plan was followed, except: "Without Docker" stays the short version (no
systemd unit, untested), and the claim "no database changes" is gone
(session 12 added the off-site migrations; going back still works).

### Status

Done (committed with this file):

- `Dockerfile`: added `ARG TARGETARCH`. Upstream's apt step checks
  `$TARGETARCH` to install `lib32gcc-s1` (needed by SteamCMD) on amd64, but
  never declared the arg, so it was always empty and the library was never
  installed. Meanwhile `docker_launcher.sh` tells amd64 users that SteamCMD
  support is there. Also relabelled the image for the fork (title, url,
  source, documentation, maintainer); the old labels pointed at upstream.
- Built the image on amd64 (Docker 29, BuildKit): **the build succeeds**, and
  the log shows `lib32gcc-s1` and `libc6-i386` being installed. In the
  cloud sandbox pip needed the sandbox proxy's certificate, so that test
  build used a throwaway copy of the Dockerfile with two extra lines. The
  committed Dockerfile has no such lines and needs none elsewhere.
- Draft publish workflow (session 12: now live as the `docker` job of
  `.github/workflows/ci.yml`, see "Session 12").

Not done:

1. **The image has never been run.** Not yet checked: the panel starts,
   `/login` returns 200, `config/default-creds.txt` appears, login works, a
   server can be created and started, and `dpkg -s lib32gcc-s1` inside the
   container. The arm64 image has not been built at all, although the
   README already says the image works on arm64. Upstream builds arm64 the
   same way, so it probably does, but it is unchecked.
2. **Nothing is published.** The cloud session had no Docker Hub account or
   credentials, so it could not create a Docker Hub repo or push to one.
   The owner asked to be told if that was the case; **tell them plainly.**
3. The README "Install" section has not been rewritten. There are no update
   or migration instructions yet; the README has only a three-line "Moving
   over" note.
4. The owner thinks the README "has not been changed". It has: GitHub's
   default branch shows commit `8806e7ec` with the new README (checked
   through the GitHub API in session 6). Most likely a cached page, or they
   judged by the top, which still opens with the same Crafty logo as
   upstream. Tell them, give the link
   https://github.com/GiorgosPap777/Better-Crafty, and make the top of the
   README clearly different. Put the title and a one-line summary first,
   with a screenshot instead of the Crafty logo. Opening with Crafty's logo
   also makes the fork look official.

### Next steps, in order

1. The owner was told about points 2 and 4 at the end of session 6
   (nothing published, no Docker Hub access from the cloud; the README did
   change). Still to ask: their Docker Hub username, and Docker Hub only or
   also `ghcr.io`. The README top change in point 4 is still to do.
2. Run the image (adapt the paths on Windows):
   ```sh
   docker build -t better-crafty:test .
   mkdir -p ~/bc-test && cd ~/bc-test
   docker run -d --name bc-test -p 9443:8443 \
     -v "$PWD/config:/crafty/app/config" -v "$PWD/servers:/crafty/servers" \
     -v "$PWD/backups:/crafty/backups" -v "$PWD/logs:/crafty/logs" \
     -v "$PWD/import:/crafty/import" better-crafty:test
   docker logs -f bc-test      # wait until the web server is up
   curl -k -o /dev/null -w '%{http_code}\n' https://localhost:9443/login   # expect 200
   sudo cat config/default-creds.txt
   docker exec bc-test dpkg -s lib32gcc-s1 | head -2
   ```
   Then log in, create or import a server, start it, and look at a few tabs.
   Clean up with `docker rm -f bc-test`.
3. Publish (see "Publishing" below).
4. Rewrite the README (see "README plan" below), using the published image
   name.
5. Test the new instructions before pushing them (see "Testing the
   instructions" below).
6. Commit, push, and update this file.

### Publishing

Two ways. Let the owner choose; both can be used.

**a. From the PC.** The owner runs `docker login` themselves (never handle
their token in chat). Then:
```sh
docker buildx create --use --name bc        # once
# Only on a plain Linux amd64 host (Docker Desktop already has this):
docker run --privileged --rm tonistiigi/binfmt --install arm64
docker buildx build --platform linux/amd64,linux/arm64 \
  -t <dockerhub-user>/better-crafty:latest \
  -t <dockerhub-user>/better-crafty:sha-$(git rev-parse --short HEAD) \
  --push .
```
The first push to `<user>/better-crafty` creates the Docker Hub repo. Its
visibility follows the account's default privacy setting, so check on
hub.docker.com that it is public, and add a short description that links to
the GitHub repo. The arm64 half builds under emulation and can be slow.

**b. GitHub Actions** (session 12: this is now the `docker` job in
`.github/workflows/ci.yml`; tags changed, see "Session 12"):

- Publishes only from the default branch and from `v*` tags; it can also be
  run by hand. Pushes that change only `**.md`, `docs/**` or `dev/**` do not
  trigger a build.
- Pushes to Docker Hub as `<DOCKERHUB_USERNAME>/better-crafty`, only when
  the repository secrets `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` exist
  (`ghcr.io` was removed in session 12 at the owner's request). The token is a Docker Hub personal access token with Read & Write
  access (Docker Hub → Account settings → Personal access tokens). The
  owner adds both under GitHub repo → Settings → Secrets and variables →
  Actions.
- Tags: `latest` from the default branch, `X.Y.Z` and `X.Y` from a `vX.Y.Z`
  git tag, and `sha-<short>` always. The version label comes from
  `app/config/version.json`. Builds amd64 and arm64 (QEMU), with the GitHub
  Actions cache.
- Checked so far: the YAML parses, and the image-name shell step was
  dry-run in bash both with and without the Docker Hub secrets. (An earlier
  version leaked a `::notice::` line into the image list; that is fixed.)
  **It has never run on GitHub.**
- Pushing a file under `.github/workflows/` needs a git credential with
  the `workflow` scope. If GitHub refuses the push, that is why.

### README plan

- **Top:** `# Better Crafty`, a one-line summary, then a screenshot
  (`docs/screenshots/terminal-after.png`). Move the Crafty logo out of the
  top, or drop it.
- **Contents line:** add Update and Moving from Crafty.
- **Install**
  - *What you need:* Linux on amd64 or arm64 (for example a Raspberry Pi 4
    or 5 on a 64-bit OS) with Docker, or Python 3.9+ and Java for the way
    without Docker. There is no Windows build. Keep the existing warning
    about Docker on WSL / Docker Desktop corrupting worlds.
  - *Docker Compose (recommended):* a `docker-compose.yml` with
    `image: <published name>:latest`, plus the same ports and volumes as
    `docker/docker-compose.yml`. Keep the container paths `/crafty/...`
    exactly as they are. Run `docker compose up -d`, then get the admin
    password from `config/default-creds.txt`, which is written on the first
    start. It has mode 600 and is owned by the container's `crafty` user, so
    the host may need `sudo cat` (not verified). Open
    `https://<server-ip>:8443`, accept the warning about the self-signed
    certificate, log in as `admin`, and change the password. Mention `TZ`.
  - *docker run:* the same, using `-v "$(pwd)/config:/crafty/app/config"`
    and so on.
  - *Build it yourself:* the current text
    (`cd Better-Crafty/docker && docker compose up -d --build`).
  - *Without Docker (Linux):* use the same layout as Crafty's official
    installer, so that the migration steps line up. **Untested:**
    ```sh
    sudo apt update
    sudo apt install -y git python3 python3-venv python3-dev gcc
    sudo apt install -y openjdk-21-jre-headless   # the Java your Minecraft version needs
    sudo mkdir -p /var/opt/minecraft
    sudo useradd --system --create-home --home-dir /var/opt/minecraft/crafty --shell /bin/bash crafty
    cd /var/opt/minecraft/crafty
    sudo -u crafty git clone https://github.com/GiorgosPap777/Better-Crafty.git crafty-4
    sudo -u crafty python3 -m venv .venv
    sudo -u crafty .venv/bin/pip install -r crafty-4/requirements.txt
    ```
    Then add `/etc/systemd/system/crafty.service`:
    ```ini
    [Unit]
    Description=Better Crafty
    After=network.target

    [Service]
    Type=simple
    User=crafty
    WorkingDirectory=/var/opt/minecraft/crafty/crafty-4
    ExecStart=/var/opt/minecraft/crafty/.venv/bin/python main.py -d
    Restart=on-failure

    [Install]
    WantedBy=multi-user.target
    ```
    Run `sudo systemctl daemon-reload && sudo systemctl enable --now crafty`.
    The password is in
    `/var/opt/minecraft/crafty/crafty-4/app/config/default-creds.txt`, and
    the logs are in `journalctl -u crafty -f`. Mention opening 8443/tcp and
    the game ports in the firewall.
- **Updating**
  - Compose with the image: `docker compose pull && docker compose up -d`.
  - Built yourself: `git pull && docker compose up -d --build`.
  - Without Docker:
    1. `sudo systemctl stop crafty`
    2. `cd /var/opt/minecraft/crafty/crafty-4`
    3. `sudo -u crafty git pull`
    4. `sudo -u crafty ../.venv/bin/pip install -r requirements.txt`
    5. `sudo systemctl start crafty`
- **Moving from the original Crafty Controller**
  - Everything carries over (users, roles, servers, schedules, backups,
    settings): the fork uses the same database and folders and makes no
    database changes, so switching back works too.
  - *Versions:* the fork is 4.11.0, which was still upstream's latest
    release when checked on 2026-10-15 (upstream master `fe65b372`, last
    upstream commit 2026-09-16). Re-check before publishing.
    - From 4.11.0: drop-in.
    - From an older 4.x: works. Crafty's normal migrations upgrade the
      database on the first start, and after that going back needs 4.11.0
      or a backup.
    - From anything newer than 4.11.0: not supported until the fork
      catches up.
  - *Back up first:* at least the config folder, which holds the database,
    users and settings.
  - *Docker:*
    1. `docker compose down`.
    2. Back up.
    3. Change only the `image:` line
       (`registry.gitlab.com/crafty-controller/crafty-4:latest` or
       `arcadiatechnology/crafty-4:latest`) to the new image, and keep the
       volumes as they are.
    4. `docker compose pull && docker compose up -d`.

    With docker run: `docker stop` and `docker rm` the container (the data
    lives in the mounted folders), then run the same command with the new
    image name.
  - *Official Linux installer:* switch the code **in place**. Crafty stores
    each server's absolute path in its database, so never install into a
    new folder and copy the data across.
    ```sh
    sudo systemctl stop crafty
    sudo cp -a /var/opt/minecraft/crafty/crafty-4/app/config ~/crafty-config-backup
    cd /var/opt/minecraft/crafty/crafty-4
    sudo -u crafty git remote rename origin crafty-original
    sudo -u crafty git remote add origin https://github.com/GiorgosPap777/Better-Crafty.git
    sudo -u crafty git fetch origin
    sudo -u crafty git remote set-head origin --auto
    sudo -u crafty git checkout -b better-crafty --track origin/HEAD
    sudo -u crafty ../.venv/bin/pip install -r requirements.txt
    sudo systemctl start crafty
    ```
    - `--track origin/HEAD` resolves to the fork's default branch, whatever
      it is called. This was tested on a toy repo: tracking was set to the
      real branch name, and `git pull` worked afterwards.
    - After switching, **do not use the installer's `update_crafty.sh`**.
      It runs `git reset --hard origin/master` (the fork has no `master`)
      and then `git pull`. Use the Updating steps instead.
    - The installer's `run_crafty.sh` and `crafty.service` keep working,
      because the paths are the same.
    - If `git checkout` complains about local changes, the files were
      edited by hand; run `git stash` first.
  - *Going back:*
    - Docker: restore the old `image:` line, then pull and `up -d`.
    - Linux: stop the service, then
      `sudo -u crafty git checkout master` (or `dev`, whichever they ran
      before), pip install, and start again.
  - Windows installs are not covered, because the fork has no Windows
    build.

### Testing the instructions

- **Clean install:** in a fresh `ubuntu:24.04` container, run the "Without
  Docker" steps. Skip systemd and start with
  `cd /var/opt/minecraft/crafty/crafty-4 && sudo -u crafty ../.venv/bin/python main.py -d`.
  Check that `/login` returns 200 and the creds file appears.
- **Linux migration:**
  1. In another container, set up upstream the way the installer does:
     `git clone https://gitlab.com/crafty-controller/crafty-4.git` into
     `/var/opt/minecraft/crafty/crafty-4`, check out `master`, then create
     the venv and run pip install.
  2. Start it once, log in, add a user and import a server, then stop it.
  3. Run the migration commands, start the fork, and check that the same
     admin login works and the data is all there.
  4. Run the "going back" steps and check that upstream starts again.
- **Docker migration:** run the upstream image with a data folder, stop it,
  switch the image, start it, and check the login and the data.

### Facts already checked (no need to redo)

- **Official installer** (gitlab.com/crafty-controller/crafty-installer-4.0,
  read in session 6):
  - Default `install_dir` is `/var/opt/minecraft/crafty`. It clones
    `https://gitlab.com/crafty-controller/crafty-4.git` into `crafty-4`
    there and creates the venv `.venv` next to it.
  - User `crafty`, created with `useradd crafty -s /bin/bash`.
  - Writes `run_crafty.sh`, `run_crafty_service.sh`
    (`python3 main.py -d`) and `update_crafty.sh`. `crafty.service` runs
    `run_crafty_service.sh` as `crafty`.
  - The user picks the `master` or `dev` branch.
- **`.gitignore`** covers `app/config/`, `/servers/`, `/backups/`,
  `/import/`, logs, `*.sqlite`, and the custom login, embed and logo image
  folders under `app/frontend/static/assets/images/`. The only tracked
  files in `app/config` are `credits.json`, `default.json.example`,
  `logging.json`, `motd_format.json` and `version.json`. So switching
  branches never touches user data.
- **Docker files:** `docker/docker-compose.yml` is unchanged from upstream
  and builds from source (`build: ..`). On the first start,
  `docker_launcher.sh` copies the default config and fixes permissions;
  then it runs Crafty as `crafty`. It refreshes `version.json` in the
  config volume on every start.
- **`main.py`:** `-d` / `--daemon` means no interactive prompt. The first
  start writes `app/config/default-creds.txt` (JSON with username `admin`
  and the password) with mode 600.
- **Not checked:** what port 8000 actually does. The README currently
  calls it "HTTP".

## Session 7: player management (done)

The owner asked for player management "( inventorys , statistics etc)". All
of it is read-only and comes from the world's save files, so it works while
the server is stopped and changes nothing.

### What was built

- **Players list** (Player management tab): everyone who has ever joined,
  not only who is online. Rows come from `playerdata/*.dat` merged with
  Crafty's own `players_cache.json` (names matched case-insensitively).
  Shows play time and last played; a search box appears from 8 players;
  the first 50 are shown, then "Show more" adds 200. A player whose name is
  not in `usercache.json` shows as "Unknown name" with the UUID.
- **Details window** (Bootstrap `modal-xl`, scrollable) with tabs:
  - Overview: health, food, level and XP bar, game mode, location and
    dimension, spawn point, last death. Kick, ban, op/deop, whitelist and
    a game mode select (`gamemode <mode> <name>`); these send console
    commands, so they only show while the server runs.
  - Inventory: armor and off hand row, main inventory 9-35, hotbar 0-8
    with the selected slot outlined. Clicking an item shows its id, count,
    custom name, enchantments (roman numerals), durability (computed from
    a table of max durabilities in the JS), potion, and what is inside
    shulker boxes and bundles.
  - Ender chest, Statistics (11 summary cards, top-10 lists for mined,
    killed, killed by, crafted, used; a searchable table of every stat,
    300 rows at most), Advancements (done ones, recipes left out).
  - "Last saved" uses the `.dat` file time. While the server runs, **Save
    now** sends `save-all` and reloads after 3 seconds.
- The list refreshes when the set of online players changes.

### Files

- `app/classes/helpers/player_data.py` (new): a small NBT reader (gzip or
  plain; size, depth and list-length limits, raises `NbtError`), item
  parsing, `world_folder()` (reads `level-name`, refuses folders outside
  the server), `list_players()`, `player_details()`.
- `app/classes/helpers/server_properties.py`: `read_value(path, key)`.
- `servers_controller.py`: `get_player_overview()` now has `known` (list
  from the save files, `null` for non-Java servers);
  `get_player_details(server_id, uuid)`.
- `api/servers/server/players.py`: shared `_authorize_players()` (server
  access plus the Players permission) and the new handler.
  **API:** `GET /api/v2/servers/<id>/players/<uuid>` returns
  `{"status":"ok","data":{...}}`; 400 `INVALID_PLAYER` for a bad UUID or a
  non-Java server; 404 `PLAYER_NOT_FOUND` when there is no save data.
- `panel/parts/server_players.html`, `panel/server_admin_controls.html`
  (all the JS), `css/partial/crafty-players.css`, 87 new keys under
  `serverPlayerManagement` in `en_EN.json`. Other languages fall back to
  English; `translate(..., False)` keeps missing keys out of the error log.
- `tests/classes/helpers/test_player_data.py`: 23 tests, with an NBT writer
  in the test file (also used by `dev/handoff-tools/player_fixtures.py`).

### Save format differences handled

- Item data in `components` (1.20.5+) or `tag` (older). Enchantments wrapped
  in `levels` in 1.20.5-1.21.4, flat from 1.21.5, a list before 1.20.5.
- Armor and off hand in the `equipment` compound (1.21.5+) or Inventory
  slots 100-103 and -106 (older). Respawn point in `respawn` (1.21.5+) or
  `SpawnX/Y/Z`.
- Stats: nested by category (1.13+) or flat `stat.*` keys (1.12).
  `play_one_minute` became `play_time` in 1.17; both count ticks.

### Not done (ideas if the owner wants more)

- Bedrock servers: their player data lives in the LevelDB world database,
  which needs a LevelDB reader. The details button only shows for Java.
- Editing inventories (would need the server stopped and NBT writing).
- Item icons: names only, because Minecraft's textures cannot be shipped.

## Session 8: command suggestions in the Terminal (done)

The owner asked for "auto complison in the command like like in the game".
Typing in the Terminal's command box now opens a list like the Minecraft
Java chat box: commands, then arguments (players, selectors, items, blocks,
effects, enchantments, game rules, coordinates...), with a usage hint such
as `<item> [<count>]` when nothing can be listed (free text, numbers).

### How it behaves

- **Tab** takes the highlighted suggestion (adds a space when more can
  follow); **Shift+Tab**, **↑**, **↓** move; **Enter** takes it only after
  moving with the arrows, otherwise Enter sends what was typed; **Esc**
  hides the list until Tab or more typing. With the list closed, ↑ and ↓
  are the old command history.
- Player names: online (from the live stats ping sample) first, then
  everyone in the Players API (`known`, `players`), A to Z. Needs the
  Players permission; without it only selectors are offered. As in the
  game, `pardon` lists banned players, `deop` operators, `whitelist remove`
  the whitelist; `op`, `ban`, `whitelist add` skip people already on that
  list; `pardon/op/deop/whitelist add|remove` get no `@` selectors.
- Version: the newest data file not newer than the server. Sources, best
  first: the server's own log line `]: Starting minecraft server version X`
  (the `]: ` keeps a chat message from spoofing it), the live stats version
  while running, the jar name. Unknown means the newest data. Below 1.13 and
  proxies (Velocity, BungeeCord, Waterfall, Travertine) get no suggestions;
  only `minecraft-java` servers get the feature at all.
- Plugin and mod commands are not known (there is no way to ask a running
  server for its command tree from the console), so they get no
  suggestions but are still sent.

### Data files

`app/frontend/static/assets/data/commands/java-<version>.json`, made by
`dev/command-data/generate.py` from the game's own data generator
(`--reports`): the Brigadier command tree plus ID lists. Shipped:
1.16.5, 1.18.2, 1.19.4, 1.20.1, 1.20.4, 1.21.1, 1.21.4, 1.21.8, 1.21.10,
1.21.11, 26.1, 26.3 (about 50-105 KB each). To add a version:

```
python dev/command-data/generate.py --java /path/to/java 26.4
```

It downloads the jar from Mojang (checks the sha1, resumes broken
downloads). Java needed: 17 for 1.18-1.20.4, 21 for 1.20.5-1.21.11, 25 for
26.x. Nothing else needs changing: `command_data.java_versions()` lists the
folder (cached until restart).

Format: `{"version", "root", "nodes", "ids"}`. A node is
`[name, flags (1 argument, 2 executable), child ids, parser, properties,
redirect path]` with trailing nulls dropped; identical branches are shared
(26.3: 2475 nodes become 921). Game rules appear as `x` and `minecraft:x` in
the report; one is kept. `execute run` has no children or redirect in the
report, so it is stored as a redirect to the root (`[]`). Data-driven lists
(enchantments, biomes, structures, damage types) come from the nested
jar's `data/minecraft/<name>/` folder (plural folder names before 1.21).
Lists over 400 entries are left out except items and blocks; recipe
advancements, template pools and test instances are skipped.

Version facts worth knowing: 1.21.11 renamed game rules to snake_case
(`keep_inventory`); versions are year based from 26.1; `@n` exists from
1.21.

### Files

- `app/frontend/static/assets/js/shared/command-complete.js` (new): the
  parser and the popup. `CommandComplete.complete(tree, input, players,
  text)` is pure and runs in node too; `attach(input, options)` builds the
  popup (ARIA combobox/listbox) and returns `{handleKey, close, refresh,
  setVersion}`.
- `app/classes/helpers/command_data.py` (new), `panel_handler.py` (passes
  `command_versions` on the `term` subpage for Java servers).
- `panel/server_term.html`: data attributes on `#command-form`, the player
  lists, version sources, key handling order (suggestions first, then
  history). `crafty-terminal.css`: `.cmd-suggest` styles. 11 keys under
  `serverTerm` in `en_EN.json`.
- Tests: `tests/classes/helpers/test_command_data.py` (pytest);
  `node dev/command-data/test_complete.js` (checks against the real data
  files, no browser); `dev/handoff-tools/test_complete.js` and
  `test_complete_phone.js` (browser, server S1).

### Not done (ideas)

- Plugin/mod commands: Paper could expose its tree through a plugin, which
  is out of scope for a panel.
- Bedrock: its command list is not published the same way.
- Checking a whole command for errors before sending (the game underlines
  mistakes in red).

## Session 9: handoff to the owner's PC (done)

- `CLAUDE.md` (repo root): loaded automatically by Claude Code; points here
  and lists the working rules and the checks to run before each commit.
- The browser scripts in `dev/handoff-tools/` now run in place on any OS.
  `local.js` holds what they share: the Crafty URL and folder, the test ids,
  the API token, Playwright and Chromium, and a TOTP code generator (so
  `totp.py` and `mk_mfa_user.py` are gone). `package.json` pins Playwright.
- `setup_testdata.py` builds all the test data on a fresh Crafty through the
  API in about 15 seconds; `fake_server/` holds the fake Minecraft server it
  uses (source and a Java 8 jar).
- Checked on a brand-new Crafty with only these steps: every suite passes.
  Tests that had relied on old data now make their own (`test_audit.js`
  adds its own schedule; `test_files.js` undoes its rename and upload).
- Bug fixed on the way: `/panel/edit_role?id=<unknown>` crashed with a 500
  (upstream); it now goes to the "Invalid Role ID" error page
  (`panel_handler.py`).
- Server, backup and other ids are UUIDs and can start with a digit, which
  a CSS `#id` selector does not allow. jQuery's `$("#" + id)` still works
  (it uses `getElementById`), but `querySelector` and Playwright do not: use
  `[id="..."]` in tests.
- API facts learned (they cost time):
  - A token issued in the same second as a change to that user (such as
    creating it) is refused (`valid_tokens_from`). Wait 2 seconds before
    logging in as a user you just made.
  - TOTP set-up: `POST /api/v2/users/<id>/totp/` (there is no `@me` route
    for it) returns `otp.id` and `otp.totp_secret`; confirm it with
    `POST /api/v2/users/@me/totp/<otp id>/verify/` and
    `{"name": ..., "totp": <6 digits>}`, which returns the backup codes.
  - `GET /api/v2/servers/<id>/backups/` returns an object keyed by backup
    id, not a list. Backup files go to `<backup_location>/<backup_id>/`.
  - Importing a server: put the zip in `<crafty>/import/upload/`, then
    `POST /api/v2/servers/` (see `import_servers()` in
    `setup_testdata.py`); the answer has `data.new_server_id`.
  - Python `requests` ignores `verify=False` when the environment sets a CA
    bundle; `session.trust_env = False` fixes it.

## Session 10: item pictures and the game's inventory (done)

The owner asked for item pictures and an inventory that looks like the
game's in the player details window.

### Where the pictures come from

Mojang's textures may not be put in this repo or the Docker image, so the
pictures are opt-in and made on the owner's machine:

- In the player details window (Inventory or Ender Chest tab) a super user
  sees an offer and a **Show item pictures** button. Other users see a
  short hint instead.
- Crafty reads Mojang's version list, downloads the latest release's client
  jar (about 40 MB) from Mojang, and checks its SHA-1. It then draws a
  64x64 PNG for each item, keeps only the pictures in
  `app/config/item_icons/` (with `info.json`: version, count, made), and
  deletes the jar. On a fast line this takes about 3 seconds to download
  and 4 seconds to draw. The page shows progress, and an error offers
  **Try again**.
- **Get them again from the newest version** (super users) redoes it after
  a Minecraft update. The new set replaces the old one in one step
  (`item_icons.new`, then a rename).
- Starting it adds an entry to the audit log.
- `.dockerignore` leaves `app/config/item_icons*` out, so an image built
  from a checkout that has pictures never ships them.
- It always uses the latest release, because only 1.21.4 and later jars
  have the `items/` definitions it reads. Ids from older worlds mostly still
  match.
- Checked end to end against Mojang's real servers in session 10: 26.3
  drew 1630 of 1658 items (1657 since session 15).

### How items are drawn (`app/classes/helpers/item_icons.py`, Pillow only)

- **Item definitions** (`assets/minecraft/items/<name>.json`):
  - model: drawn
  - select: the case for the `gui` display context, else the fallback
  - condition: `on_false`
  - composite: all of its models
  - range_dispatch: the fallback
  - special: see below
- **Flat items** (`builtin/generated`): layers `layer0..N`, each with its
  tint (constant, dye, grass colormap, or the default of the others).
- **Block models**: drawn in 3D with the model's `display.gui` rotation,
  translation and scale. Faces are lit like the game's inventory (top 100%,
  left 81%, right 62%) when `gui_light` is `side`. Drawing is at 4x size,
  then scaled down. Mirroring transformations flip the faces back.
- **Specials** are drawn from the entity textures:
  - chests
  - shulker boxes
  - skeleton, wither skeleton, zombie and creeper heads
  - player heads (always Steve)
  - shield
  - conduit
- **Not drawn**: banners, decorated pots, dragon and piglin heads, copper
  golem statues and a few others. The slot shows the item's name instead,
  so nothing breaks.
- **Sprites** are saved too: the empty armour and shield slot outlines,
  the enchantment glint, hearts, food and the XP bar. Their names start
  with `_`.

### API

- `GET /api/v2/crafty/item_icons/` (any signed-in user) returns
  `{state: none|working|ready|error, version, count, made}`. While working
  it also has `step` (download/draw), `done` and `total`; on an error it has
  `error`.
- `POST` to the same address (super users only) starts the work. A second
  press while it is running does nothing.
- `GET /api/v2/crafty/item_icons/<name>.png` serves one picture to signed-in
  users. Names must match `[a-z0-9_]{1,64}`. Pictures are cached for a week,
  and the page adds `?v=<made>` so a new set replaces the old one.

### The page (`server_admin_controls.html`, `crafty-players.css`)

- **Inventory tab, with pictures**, laid out like the game's inventory
  screen:
  - armour column with the empty-slot outlines
  - a black box with the player's name, game mode and dimension
  - the off-hand slot
  - hearts, food and the XP bar with the level, from the save
  - main grid
  - hotbar, with the selected slot framed in white
- **In each slot**:
  - stack count
  - durability bar
  - moving enchantment glint (still when the system asks for reduced
    motion)
  - white highlight on hover
- **Tooltip** on mouse hover, styled like the game's:
  - the name (aqua if enchanted, italic if renamed)
  - enchantments
  - potion
  - up to 5 contents, then "and N more"
  - durability
  - id
- **Details box**: a click fills it. It sits beside the inventory on wide
  screens and below it on phones (scrolled into view). Shulker box and
  bundle contents appear there as a small grid placed by slot
  (`parse_item` now keeps each content's `slot`).
- **Ender Chest tab**: a chest panel.
- **Statistics tab**: the top lists for mined, crafted and used get small
  pictures.
- **Without pictures**: the named cards from session 7 stay, with the
  offer or the hint above them.
- **Sizes** are in game pixels (`--p`): 3 screen pixels when there is room,
  else 2, else whatever fits on narrow phones. This uses CSS container query
  units and `round()`, so the pictures stay sharp.

### Files

- `app/classes/helpers/item_icons.py` (new): renderer, downloader,
  `ItemIcons` status and job
- `app/classes/web/routes/api/crafty/item_icons.py` (new), routes in
  `api_handlers.py`
- `app/classes/helpers/player_data.py`: `slot` on container contents
- `app/frontend/templates/panel/server_admin_controls.html`,
  `app/frontend/static/assets/css/partial/crafty-players.css`
- `app/translations/en_EN.json`: `itemPictures*` and `moreItems` under
  `serverPlayerManagement`
- `tests/classes/helpers/test_item_icons.py` (new, 12 tests): a tiny fake
  jar made with Pillow; covers drawing, lighting, select, condition,
  composite, missing parts, name checks, the folder swap, the checksum
  check (fake `requests` session) and error reporting
- `.dockerignore`: leaves the pictures out of images
- `dev/handoff-tools/test_item_icons.js` (new);
  `test_player_details.js` now fakes "no pictures" so it still checks the
  cards
- `README.md`: an "Item pictures" paragraph in the Players section;
  `docs/screenshots/player-inventory-after.png` and
  `player-stats-after.png` retaken with pictures (`readme_shots.js` now
  clicks the first slot by its label, then moves the mouse away so no
  tooltip is in the shot)

### Testing the page

`test_item_icons.js` needs pictures in the test Crafty. Either press the
button once (needs internet), or draw them from a client jar you already
have, from the repo folder:

```
python -c "import json, zipfile, datetime; from pathlib import Path; from app.classes.helpers.item_icons import Assets, render_all; out = Path('<crafty>/app/config/item_icons'); out.mkdir(parents=True, exist_ok=True); n = render_all(Assets(zipfile.ZipFile('<client.jar>')), out); (out / 'info.json').write_text(json.dumps({'version': '<version>', 'count': n, 'made': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}))"
```

The script also fakes the status API with `page.route` to check the offer,
the progress, the switch to pictures and the error, without downloading.

### Not done (ideas)

- Draw banners (pattern layers), decorated pots and the remaining special
  items.
- Potions all show the default potion colour; their real colours would need
  a table of effect colours.
- Player heads always show Steve. Real skins would need Mojang's session
  servers.
- Show the player's own skin in the black box.

## Session 11: skin, HUD layout, bug review (done)

The owner asked for the HUD below the inventory like the game, the
player's skin, and a check for serious bugs because they will run their
real server on this fork.

### Left for later

- About 90 error pop-ups put the API's error text into the page without
  `escapeHtml()`. Done in session 12 ("Error pop-ups").
- Drawing the special items the owner asked about (waiting for their
  choice; see the answer below).

### Done and pushed (`423d2a9c`)

- **HUD like the game**: XP level and bar right below the inventory panel,
  hearts below it on the left, food on the right (`mcHud` in
  `server_admin_controls.html`). A spacer keeps food on the right when there
  is no health.
- **2x2 crafting grid**, the "Crafting" label, the arrow and the result slot,
  placed as in the game's inventory texture (content coordinates: grid at
  (90,10), arrow (128,22), result (146,20)). Always empty: the save does not
  keep it.
- **Player skin** drawn in the black box with a small z-buffer rasteriser in
  the page (`drawSkin`, canvas). It turns toward the mouse like the game's
  inventory (body and head yaw `atan(dx/40)*20 deg`, head pitch from dy),
  inner layer culled, outer layer (hat, jacket...) blended. Slim arms are 3
  pixels wide. Phones: follows a finger while it is down.
- **Where skins come from** (`app/classes/helpers/player_skins.py`, new):
  - only once item pictures exist (that is when Mojang's art is allowed);
  - version 4 UUIDs (online-mode accounts): Mojang's session server, then
    `textures.minecraft.net` only (checked by regex), at most 256 KB, PNG
    64x64 or 64x32. Kept in `app/config/player_skins/` for 6 hours; after a
    failure it waits 10 minutes before asking again and uses an old copy if
    there is one;
  - everyone else, or on failure: the game's default skin for that UUID
    (Java `UUID.hashCode()`, 9 skins x slim/wide), saved by the item picture
    maker as `_skin_<model>_<name>` sprites (`DEFAULT_SKINS` in
    `item_icons.py`). Picture sets made before this have no default skins:
    the box then shows the text as before;
  - old 64x32 skins get the game's clean-up (`normalise`).
- **API**: `GET /api/v2/servers/<id>/players/<uuid>/skin` (players
  permission; only players this server knows, so Crafty never looks up
  anyone else). PNG with header `X-Skin-Model: wide|slim`.
- `.dockerignore` leaves out `app/config/player_skins/`.
- Tests: `tests/classes/helpers/test_player_skins.py` (18),
  `test_has_player` in `test_player_data.py`; `test_item_icons.js` checks
  46 slots, the HUD position, the skin drawn and turning with the pointer.

### Bug review: found and fixed (`46684a64`)

- **`server.properties` could be emptied** by a crash or a full disk while
  saving game settings: it was rewritten in place. Now it is written to a
  temporary file in the same folder, synced, given the old file's
  permissions, then moved over it in one step (follows a symlink to the
  real file). `server_properties.write_changes`.
- **A text setting ending in `\`** (e.g. a MOTD) made Java join the next
  line onto it, silently losing that setting. An odd number of trailing
  backslashes now gets one more. `server_properties.validate_changes`.
- **Changing only the max memory rewrote the min flag too** (and the other
  way round), e.g. `-Xms512k` became `-Xms0M`. Now the flag that is not
  being changed stays exactly as written. `java_memory.set_memory`.
- **Config page, memory boxes** (`server_config.html`): the boxes only allowed steps of 0.125 GB, so a start
  command like `-Xmx3000M` (2.93 GB) made the browser refuse to save the
  whole config page. Now `step="any"`, `min="0"` (the server still checks
  128 MiB to 1 TiB). Also, GB rounding could change an untouched value by
  1 MiB on every save (`-Xmx448M` became `-Xmx449M`): `memoryChanges()` now
  skips a box whose value equals its `defaultValue`. `test_config.js` now
  checks both (`-Xms448M -Xmx3000M` saves and stays as written).
- Tests: `test_trailing_backslash_does_not_swallow_the_next_line`,
  `test_write_replaces_the_file_in_one_step` (symlink and mode kept, no
  leftover files), and a `-Xms512k` test in `test_java_memory.py`.

### Bug review: read and fine (no need to redo)

Back end: `server.py` (EULA check, stats job), `backup_mgr.py`, `tasks.py`,
`server_stats.py`, `servers_controller.py`, properties route, server create
and PATCH (memory), upload (names checked after decoding), login, public
handler (`safe_next_url`), passkeys, `panel_handler.py` (schedule, webhook,
backup and role ids checked against the server), schedule and webhook APIs
(ownership checks), item picture routes (name regex), `command_data.py`.
Front end: `files.js` (delete, rename, upload, editor links now
`encodeURIComponent`), `editor.js` (save queue, conflict prompt),
`server_backup.html` and `server_backup_edit.html` (start, delete plan,
restore), `server_config.html` (save, delete server), server header
start/stop/kill (`details_stats.html`), dashboard start/stop and stop all,
Terminal command sending, schedules and webhooks pages, the four new-server
wizards. Small back-end changes (`roles/index.py`, `passkey.py`,
`server_stats.py`: upstream already stored raw bytes, so old databases
read fine). **No database migrations were added** in session 11 (session 12
added the off-site ones; going back to upstream still works).

### Answer to the owner's question: why some items have no picture

In the game these items have no normal model in the game files. Their item
definition says `"type": "minecraft:special"`, and the game draws them with
Java code that holds their shape (the same code that draws the block or
mob). The picture maker reads only the game's data files, so for each such
item its shape is written by hand in `item_icons.py` (`_special_model`,
boxes copied from the game's model code: `CHEST`, `SHULKER`, `HEADS`,
`BANNER`, `POT_BASE`, `COPPER_GOLEM`...). Since session 15 every item of
Minecraft 26.3 has a picture except air (1657 of 1658). Banners are drawn
plain in their colour and decorated pots plain; the patterns and sherds
are per item in the save, so they would have to be drawn in the page.

### Files (session 11)

- `app/classes/helpers/player_skins.py` (new), `item_icons.py`
  (`DEFAULT_SKINS`, `_skin_*` sprites), `player_data.py` (`has_player`),
  `servers_controller.py` (`has_player`)
- `app/classes/web/routes/api/servers/server/players.py`
  (`ApiServersServerPlayerSkinHandler`), route in `api_handlers.py`
- `app/classes/helpers/server_properties.py`, `java_memory.py` (fixes)
- `app/frontend/templates/panel/server_admin_controls.html`,
  `static/assets/css/partial/crafty-players.css`,
  `templates/panel/server_config.html`
- `app/translations/en_EN.json`: `serverPlayerManagement.crafting`
- tests listed above; `dev/handoff-tools/test_item_icons.js`

## Session 12: suggestions (in progress)

The owner approved this list (from the session 12 chat) and asked to start;
they are doing the Docker Hub part themselves in parallel:

1. Update check pointed at this fork. **Done.**
2. Tests on GitHub, image published only when they pass. **Done.**
3. Version numbers and releases. **Done**; the first release, `v1.0.0`,
   is ready; the owner creates its tag with the Release (see "Docker Hub
   release (done)").
4. Keep up with the original Crafty. **Checked, nothing to merge yet.**
5. Escape the ~90 error pop-ups. **Done.** Also fixed an upstream bug
   found while testing it ("Database is locked" below).
6. Bigger features, in this order unless the owner says otherwise:
   restart with in-game warnings (**done**, see below), world tools
   (download the world as a zip, reset the Nether or the End; **done**,
   see below), backups to
   another disk / network share / cloud (**done**, see "Off-site
   backups"), a Modrinth plugin and mod installer (**first version done**,
   see "Modrinth installer (first version)"). Plus the
   special item pictures once the owner picks which.

### Docker Hub release (done)

The owner added the GitHub repo secrets `DOCKERHUB_USERNAME` and
`DOCKERHUB_TOKEN`; the image is **`giorgospap777/better-crafty`** (public on
Docker Hub: its API answers without logging in).

1. **CI:** runs 6 (`a08d0bff`) and 7 (`6ab39b36`) were green on every job
   and pushed `edge` and `sha-...` to Docker Hub and `ghcr.io`. The image
   has `linux/amd64` and `linux/arm64` (arm64 not run, only built).
2. **The image was run** (`edge` at `6ab39b36`, label
   `org.opencontainers.image.revision`): with the five volumes, `/login`
   200, `config/default-creds.txt` written (mode 600, owner uid 1000, the
   container's `crafty` user, so the host needs `sudo cat` unless its user
   is uid 1000), admin login, Dashboard, Panel Config, Off-site storage,
   no tracebacks. The README's Compose file was run as written (port
   changed for the test) and `docker compose pull` / `up -d` / `down`.
3. **Moving from the original Crafty and back, Docker:** the official
   image `arcadiatechnology/crafty-4:latest` (4.11.0) made the data (user
   `alice`, an imported server running the fake server, backup plans and
   zips); then the fork image, the original again, and the fork again, on
   the same folders. Each time: same admin login and data, a new backup
   plan added, every plan backed up, the server started and stopped, the
   dashboard, backups, terminal, panel config and every edit-backup page
   200. In the fork an off-site folder place was added and used; after the
   original Crafty ran, the setting (place, keep 2) and the copy were still
   there, and the plans the original added (NULL off-site columns) worked.
4. **Moving and back, Linux:** a real clone of
   `gitlab.com/crafty-controller/crafty-4` (`master`, 4.11.0), run and
   filled the same way, switched with the README's commands (remote
   rename, `set-head --auto`, `checkout -b better-crafty --track
   origin/HEAD`), checked, then `git checkout master` and checked again.
   All fine; `git pull` worked on the new branch. (systemd parts not run.)
5. **README:** new top (title, summary, Terminal screenshot; the Crafty
   logo is gone), contents line, Install (Compose with the image, docker
   run, image tags, off-site mount, WSL warning, build it yourself, without
   Docker), Updating, Moving from Crafty Controller (versions, back up
   first, Docker, the Linux installer, going back). Python 3.10+, not 3.9
   (upstream code uses `match`).
6. **The tag `v1.0.0` is not on GitHub yet.** Pushing it was refused (HTTP
   403): this session's git access may push only its own branch. So the
   owner creates it with the Release: Releases → Draft a new release →
   Choose a tag → type `v1.0.0` → "Create new tag on publish", Target:
   `claude/login-server-admin-improvements-ctbqdu`, title
   `Better Crafty 1.0.0`, the notes from the chat, Publish. The new tag
   starts the workflow, which publishes `latest`, `1.0.0` and `1.0`. Until
   then Docker Hub has only `edge` and `sha-...`, and the README's
   `:latest` commands fail. Afterwards check the run for the tag and that
   `latest` is on Docker Hub
   (`https://hub.docker.com/v2/repositories/giorgospap777/better-crafty/tags/`).
   Upstream's newest release was still 4.11.0 (checked again 2026-10-17).

Found while testing, upstream's own behaviour (not changed): the original
Crafty refuses to start a server whose `eula.txt` ends with a newline
(this fork reads it properly; both write `eula=true` without one), and its
login refuses the whole `default-creds.txt` JSON (it has an extra `info`
key), so scripts must send only `username` and `password`.

Test scripts for this were scratch files, not committed. To redo the Docker
round trip: run each image with the same five folders on another port,
log in with `default-creds.txt`, import a server from a zip of
`dev/handoff-tools/fake_server/server.jar` (with `eula=true` and no
newline for the original Crafty), and check the API and pages as above.
The backups list API answers with the plans keyed by id (both versions),
and a backup is started with `POST /api/v2/servers/<id>/action/backup_server/<backup_id>`.

Both done later in session 12: the Release `v1.0.0` (see "Docker Hub page
(done)") and Docker Hub only (see "Docker Hub only (done)").

### Docker Hub page (done)

- The owner made the Release `Better Crafty 1.0.0` with the tag `1.0.0`
  (no `v`) on `3e8e605f`. The build only started for `v*` tags, so nothing
  was published. Now `ci.yml` accepts `v1.2.3` and `1.2.3` (tags `v*` and
  `[0-9]*`; the version check strips a leading `v`). The tag `1.0.0` still
  points at a commit with the old workflow, so the owner edits the Release
  to the new tag `v1.0.0` (Target: the working branch), which starts the
  build; the leftover tag `1.0.0` can be deleted under Tags.
- The Docker Hub page text is `docker/DOCKERHUB.md` (absolute links, the
  screenshot from `raw.githubusercontent.com/.../HEAD/...`; Docker Hub's
  limit is 25,000 bytes, the short summary 100). The workflow
  `.github/workflows/dockerhub-description.yml` copies it, with the short
  summary, using `peter-evans/dockerhub-description@v5`, whenever the file
  or the workflow changes on the default branch, or by hand
  (workflow_dispatch). Its docs say the token needs "Read, Write, Delete"
  access; the owner's token was made with "Read & Write". If the run
  fails for that reason: a new token with Read, Write, Delete in the
  `DOCKERHUB_TOKEN` secret, then run the workflow again (Actions → Docker
  Hub description → Run workflow); or paste the text on hub.docker.com by
  hand.
- First run (on `90f0ef49`): the PATCH to Docker Hub got `Forbidden`, as
  expected with the "Read & Write" token. The owner then put a "Read,
  Write, Delete" token in `DOCKERHUB_TOKEN`, ran the workflow by hand, and
  edited the Release to the tag `v1.0.0` (on `39f3b3b1`). Checked after:
  the Docker Hub page has the summary and the text; tags `latest`, `1.0.0`,
  `1.0` and `sha-39f3b3b` (amd64 and arm64). `latest` was pulled and run
  with the README's volumes: `version.json` says `better_crafty` 1.0.0,
  admin login works, the dashboard and Panel Config open, and the footer
  shows 1.0.0 and 4.11.0. The old tag `1.0.0` (on `3e8e605f`) is still
  there; it does nothing and can be deleted.
- Keep `docker/DOCKERHUB.md` in step with the README's Install section.

### Docker Hub only (done)

The owner wants the image on Docker Hub only. `ci.yml`'s `docker` job no
longer logs in to `ghcr.io` or pushes there, and no longer asks for
`packages: write`. Without the Docker Hub secrets (for example in someone
else's fork) the job prints a notice and skips the build. The `ghcr.io`
package made by earlier builds is still on GitHub; only the owner can delete
it (GitHub profile → Packages → better-crafty → Package settings → Delete
this package). Checked here: the workflow parses and the step that picks
the image name was run in bash with and without the secrets. On GitHub
the run for `a379ce22` passed and pushed `edge` and `sha-a379ce2` to
Docker Hub.

### Modrinth installer (first version)

A **Mods** tab (Files permission, Java servers only; desktop and phone tab
lists) finds plugins and mods on Modrinth and installs them.

- **What the server loads** (`app/classes/helpers/modrinth.py`):
  `detect_platform()` looks for a name (neoforge, forge, quilt, fabric,
  purpur, folia, paper, waterfall, velocity, bungeecord, spigot, bukkit) in
  the jar name and the start command, then for files the server leaves
  (`libraries/net/neoforged/neoforge`, `.fabric`, `config/paper-global.yml`,
  `bukkit.yml`, ...). Only the loader's own library folder counts: a real
  Paper keeps NeoForged's remapping tools in `libraries/net/neoforged`. `PLATFORMS` maps each to its folder (`plugins` or
  `mods`) and the Modrinth loaders it can use, best first (Paper takes
  paper, spigot and bukkit plugins; Purpur also purpur ones).
- **Minecraft version:** Paper's `version_history.json` ("MC: x"), else the
  version from the server's last ping, else a Minecraft-looking version in
  the jar name or the start command (1.7 to 1.21.x, and 26.x), else
  NeoForge's own version (21.1.x is 1.21.1) from the start command or
  from its library folder's name. Proxies (Velocity,
  BungeeCord, Waterfall) ignore the version.
- When either is not found (the fake test server, a plain `server.jar`),
  the page asks for the type and version; the choice is kept in the
  browser (`localStorage`, per server) and sent with every call. "Change"
  shows the same form when the guess was wrong.
- **Search:** Modrinth's search with facets for the loaders, the project
  type (plugin or mod), the version, and for mods
  `server_side!=unsupported` (client-only mods are hidden). No search text
  lists the most downloaded. 20 per page, "Show more".
- **Install** (`install()`): picks the newest release (else beta, else
  alpha) for the best loader, checks the file (https on
  `cdn.modrinth.com`, a plain `.jar` name, a sha512, at most 256 MB),
  downloads it to a hidden `.part` file (made new each time, so a link
  left in the folder is never written through), checks the sha512, then moves it
  into place. Required dependencies are installed too unless already there
  (Chunky for Fabric brings Fabric API); at most 12 files per install;
  dependencies Modrinth has no file for are reported as "missing". A
  project already in the folder gets the new file and its old jar is
  deleted, so installing again updates; the same version is left alone
  ("already the newest"). One install per server at a time. Audit log:
  "installed <files> from Modrinth on server <name>".
- **Installed list** (`installed()`): the jars in the folder (also
  `.jar.disabled`), named through Modrinth's `version_files` (sha1 of each
  jar), with an "Update to x" button when `version_files/update` has a
  newer file for these loaders and version. Jars from elsewhere show as
  "Not from Modrinth". With two or more updates, an **"Update all (n)"**
  button installs them one after another and reports the new files (and
  any that failed).
- **Choosing a version:** each search result has a "Versions" button next
  to Install. It opens a window with the project's versions for this
  server's loaders and Minecraft version (`versions()`, newest first, at
  most 50: number, release/beta/alpha, date); "Install" there installs that
  one (`install(..., version_id)`). The version must be in that list
  (`chosen_version()`), so a version for another loader or Minecraft
  version is refused (`NO_COMPATIBLE_VERSION`). An older version replaces
  the newer jar, and the Installed list then offers the update. Installed
  jars from Modrinth have the same "Versions" button (a turned-off jar
  that gets another version comes back turned on, as with "Update to").
  At phone width the bin button stays small at the right.
- **Turn off, turn on, remove** (`change_jar()`): each installed jar has
  "Turn off" (renames `a.jar` to `a.jar.disabled`, which the server does
  not load), "Turn on", and a bin button that asks first. Only names that
  are in the folder's jar list are accepted, so nothing else can be
  reached. Audit log: "turned off / turned on / removed <file> on server
  <name>".
- **When Modrinth cannot be reached** the page still lists the jars (by
  file name) with a note; search and install say Modrinth is unreachable.
- **API** (`routes/api/servers/server/modrinth.py`):
  `GET /api/v2/servers/<id>/modrinth` (platform, version, folder,
  installed, `modrinth_error`), `GET .../modrinth/search?query=&offset=`,
  `GET .../modrinth/versions?project_id=`,
  `POST .../modrinth/install {"project_id", "version_id" (optional)}`, `POST .../modrinth/jar
  {"file", "action": "disable" | "enable" | "remove"}`; all take
  `platform` and `game_version` to override the guess. Errors:
  `INVALID_ACTION`, `FILE_NOT_FOUND`, `FILE_EXISTS`, `INVALID_PROJECT`,
  `INVALID_PLATFORM`, `INVALID_VERSION`, `NO_COMPATIBLE_VERSION` (404),
  `INVALID_VERSION_ID`, `BUSY` (409), `BAD_FOLDER` (409: the plugins or mods folder leads
  outside the server), `MODRINTH_UNREACHABLE` / `MODRINTH_ERROR` (502),
  `BAD_FILE`, `BAD_CHECKSUM`.
- Project icons are only shown from `https://` addresses. The theme makes
  `btn-outline-secondary` text a dark grey (`.btn.btn-outline-secondary`
  in `shared/style.css`), unreadable on the dark theme; the Mods page sets
  it back to the text colour for its buttons.
- Text: `serverMods` and `serverDetails.mods` in `en_EN.json`; the page's
  script gets them through `MODS_TEXT` in `panel_handler.py`. Page:
  `templates/panel/server_mods.html`, `css/partial/crafty-mods.css`.
- **Tested:** `tests/classes/helpers/test_modrinth.py` (43: detection,
  versions, facets, file checks, install with dependencies, replacing,
  a damaged download, one at a time, turn off/on/remove and what they
  refuse, the version list, a chosen version and the ones refused;
  Modrinth is faked).
  `dev/handoff-tools/test_mods.js` (needs the internet) on server 1:
  choose Paper 1.21.4, most downloaded, Show more, search "luckperms",
  install it (the jar lands in `plugins/`), turn it off and on, remove it
  (and `../server.properties` is refused), install it again, install again
  (no change), refused requests, installs the oldest LuckPerms from the
  Versions window (and the list then offers the update), goes back to the
  newest from the Installed row's Versions, then puts the oldest 1.21.4 LuckPerms and
  Chunky jars in `plugins/` and checks that "Update all (2)" replaces both,
  phone width; it deletes the `plugins` folder it made.
  Also run by hand against Modrinth: LuckPerms on a Paper folder, Chunky
  plus Fabric API on a Fabric folder. With Modrinth unreachable the API
  still listed a jar and search answered `MODRINTH_UNREACHABLE`.
- **Real servers (outside Crafty):** Paper 1.21.4 build 232 with LuckPerms
  and Chunky installed by `install()`: both "Enabling", `Done`. Fabric
  1.21.4 (loader 0.16.10) with Chunky, which brought Fabric API: "Loading
  43 mods" lists both, `Done`. On the real folders, with the jar renamed
  `server.jar`, the type and version are still found (Paper's
  `version_history.json`, Fabric's `.fabric`).
- **Real Velocity 3.4.0 (build 566, outside Crafty):** after one start
  (which writes `velocity.toml`) the jar named `server.jar` is still found
  as Velocity, search lists LuckPerms first, `install()` put
  `LuckPerms-Velocity-5.5.71.jar` in `plugins/`, `versions()` lists the
  `-velocity` versions, and Velocity printed "Loaded plugin luckperms
  5.5.71" and "Successfully enabled".
- **Real NeoForge 21.1.264 (Minecraft 1.21.1, outside Crafty):** with the
  start command Crafty makes for NeoForge (`@libraries/net/neoforged/
  neoforge/21.1.264/unix_args.txt`) it is found as NeoForge 1.21.1;
  `install()` put `Chunky-NeoForge-1.4.23.jar` in `mods/`; the server
  listed "Chunky 1.4.23 (chunky)" among its mods and reached `Done`. With
  a plain `java -jar server.jar` command the type is still NeoForge (its
  library folder), and the Minecraft version now comes from the name of
  `libraries/net/neoforged/neoforge/<version>` (it was missing before).
- **A real Paper server run by Crafty itself:** Paper 1.21.4 build 232
  imported into Crafty from a zip (Create server, import), jar name
  `paper-1.21.4-232.jar`, start command `java -Xms1024M -Xmx2048M -jar
  paper-1.21.4-232.jar nogui`. The Mods API found it as Paper 1.21.4,
  installed LuckPerms and Chunky, and after Start (from Crafty) both
  plugins were enabled and the server reached `Done`. With the server
  running: search does not offer spark (it has no Bukkit files on
  Modrinth, and installing it by ID answers `NO_COMPATIBLE_VERSION`);
  turning Chunky off and on says "Restart the server to load the new
  files."; after Restart (from Crafty) Chunky was enabled again. The
  message after Turn on named `x.jar.disabled`; it now names `x.jar`
  (`test_mods.js` checks it).
- In the cloud sandbox Crafty (the `crafty` user) cannot read the sandbox's
  CA bundle, so Modrinth calls fail there unless Crafty is started with
  `REQUESTS_CA_BUNDLE` pointing at a readable copy. On a normal machine
  nothing is needed. Errors like that now come back as
  `MODRINTH_UNREACHABLE` instead of a traceback.

**Follow-ups (not done yet):**

1. ~~Choose a version other than the newest.~~ Done (search results and
   Installed rows).
2. Modpacks (`.mrpack`) and data packs are not handled.
3. ~~Forge, and servers run by Crafty itself.~~ Done: Paper (above),
   Forge 1.21.1 and 1.20.1, NeoForge 1.21.1 (see "Session 13"). Fabric
   and Velocity were only run outside Crafty.
4. Add the Mods tab to the README (screenshot) once the owner has seen it.
5. ~~"Update all" for when several jars have updates.~~ Done.

### Update check (done)

- Upstream asked GitLab for Crafty's tags, so the fork would have shown
  "Update Available!" (linking to upstream's releases) for every upstream
  release; following it replaces the fork with upstream.
- `Helpers.check_remote_version()` now reads
  `https://api.github.com/repos/GiorgosPap777/Better-Crafty/releases/latest`
  (drafts and pre-releases are skipped; no release yet means 404, which is
  "no update") and compares its `tag_name` with the Better Crafty version.
  `Helpers.FORK_REPO` and `FORK_RELEASES` hold the repo name and the link.
  The announcement (bell menu) and the footer link go to the fork's
  releases page. Runs at start and every 12 hours, as before.
- Upstream's announcements feed (`craftycontrol.com/notify`) is still
  shown; it carries Crafty news and security notes.
- In the cloud sandbox the check logs "Unable to check" because the crafty
  user cannot read the sandbox's CA bundle; that is the sandbox only.

### Versions (done)

- `app/config/version.json` keeps upstream's `major`/`minor`/`sub` (the
  Crafty version the fork is based on: user agents, webhooks, support logs
  and the API still report it) and gains `"better_crafty": "1.0.0"`.
  `Helpers.get_fork_version()` reads it. The footer shows
  "Version: Better Crafty 1.0.0 (Crafty 4.11.0)".
- Docker installs get the new file on every start: `docker_launcher.sh`
  copies `version.json` from the image into the config volume.
- Semantic versions: bump the third number for fixes, the second for new
  features, the first for big or breaking changes. When merging a new
  upstream release, update `major`/`minor`/`sub` to it as well.

### Making a release

1. Set `better_crafty` in `app/config/version.json` (for example `1.1.0`),
   add a section to `CHANGELOG.md` if wanted, commit and push.
2. Make the tag `v1.1.0` (or `1.1.0`; since session 12 both start the
   build; it must match the version, or the `docker` job stops with an
   error). Cloud sessions cannot push tags (403), so the owner makes it on
   GitHub: Releases → Draft a new release → Choose a tag → type it →
   "Create new tag on publish", Target: the working branch.
3. GitHub Actions runs the checks and publishes the image as `1.1.0`,
   `1.1` and `latest`.
4. The Release (same page as step 2: what changed, Publish) is what makes
   running panels show "Update Available!" (the check reads releases, not
   bare tags; `1.1.0` and `v1.1.0` both parse).

### Tests on GitHub (done)

`.github/workflows/ci.yml` ("Tests and Docker image"), on every push and
pull request except ones that change only `**.md` or `docs/**`:

- `lint`: `black --check app tests main.py` and `pylint app tests main.py`
  (tool versions pinned: black 26.5.1, pylint 4.1.3, pytest 9.1.1). To
  make pylint pass: renamed the `java_props` fixture
  (`@pytest.fixture(name=...)`), two `not x` instead of `x == []`, and two
  upstream chained comparisons (`backup_mgr.remove_old_backups`,
  `passkey_controller`), same behaviour.
- `tests`: pytest on Python 3.10, 3.11, 3.12, 3.13 and 3.14 (3.10 and 3.14
  checked here with `uv`: 170 pass).
- `commands`: `node dev/command-data/test_complete.js`.
- `startup`: starts Crafty with `--daemon --ignore`, waits for
  `/api/v2/crafty/check` to say ok, then expects `/login` to return 200 and
  `app/config/default-creds.txt` to exist (simulated here on a clean copy).
- `docker`: needs all four; runs on pushes to the default branch and on
  version tags only (`v*` or `[0-9]*`). Publishes
  `<DOCKERHUB_USERNAME>/better-crafty` when both secrets exist; without
  them it says so and publishes nothing. Tags:
  `edge` for every default-branch push, `latest` + `X.Y.Z` + `X.Y` for a
  `vX.Y.Z` tag (so `latest` only moves on a release), `sha-<commit>`
  always. A tag that does not match `better_crafty` fails the job.
- Action versions are the newest majors as of 2026-10-17 (checkout,
  setup-python, setup-node v7; metadata-action v6; qemu, buildx, login v4;
  build-push v7), checked with actionlint 1.7.7. **Runs on GitHub pass**
  (`57ed1545` and `7bbdc549`: all nine jobs, image pushed to `ghcr.io`
  and Docker Hub).
- The browser tests in `dev/handoff-tools/` are not in CI (they need Java,
  the fake server and test data); run them by hand as before.
- The draft `dev/handoff-tools/docker-publish.yml` was removed.

### Error pop-ups (done)

- Every `bootbox` pop-up that showed the API's `error` / `error_data`
  (titles, messages, and plain `bootbox.alert(...)`) now passes it through
  `escapeHtml()`: 5 JS files and 26 templates, nearly all upstream code.
  A check that finds none left:
  `grep -rnE "(title|message): *[A-Za-z_.]+\.(error|error_data)\b" app/frontend --include=*.html --include=*.js | grep -v "escapeHtml\|/vendors/"`.
- `escapeHtml()` (`misc.js`) now takes `undefined`/`null` (gives `""`), so
  a missing error text cannot break a pop-up. The login page did not load
  `misc.js`; it does now (the password-reset answer is escaped too).
- The "MFA required" 403 (`base_handler.py`) used to send a link in
  `error_data`; it is now the plain warning text, because pages show
  `error_data` as text. The MFA page is linked from the warning in the
  user menu. The `otp.goToPage` translation is no longer used.
- Checked in the browser with a scratch script: the login reset answer
  and a terminal error containing `<img onerror=...>` show as text and run
  nothing; then `test_files`, `test_audit`, `test_backups`, `test_login`
  and `crawl.js` all pass.

### "Database is locked" (fixed, upstream bug)

- Seen during the browser tests: after `test_audit`, every save from the
  web pages (new backup, server settings) failed at once with
  `sqlite3.OperationalError: database is locked`, until Crafty restarted.
  The owner's real server would hit it too: the stats task writes every
  minute.
- Cause: `get_backups_by_server(model=True)` returned a lazy peewee cursor.
  The backup settings page (`/panel/edit_backup`) puts it in the page data
  and never reads it, and Tornado keeps template data alive until Python's
  garbage collector runs (the template namespace is a reference cycle). A
  half-read cursor keeps an SQLite read snapshot open on the web thread's
  connection, so once another thread writes, that connection's writes fail
  with `SQLITE_BUSY_SNAPSHOT` ("database is locked", no waiting).
- Fix: it returns a list (`app/classes/models/management.py`); every
  caller only loops over it or takes `len()`. Regression test
  `tests/classes/models/test_backups_query.py` fails with the old code.
- Checked for others: with the garbage collector turned off in the test
  Crafty (through `gdb`), `crawl.js` (every page) and the browser tests
  left no half-read cursor behind after the fix. API handlers do not
  have the problem (nothing keeps their data alive). Rule for new code:
  put lists or dicts, not query results, into page data.

### Restart with in-game warnings (done)

What the owner approved: "A restart action that warns players in the game
first ("Restarting in 5 minutes…"), which you could also schedule."

- **Panel:** the ⋮ menu next to Start/Restart/Stop has "Restart with
  warning…" (Java and Bedrock servers only: their console has `say`). It
  asks how long (1, 2, 5, 10, 15 or 30 minutes; 5 first), then a yellow
  bar under the buttons shows "Restarting in m:ss" with "Cancel restart".
  The bar is on every server sub page, follows the live stats, and comes
  back after a reload. At zero it goes away and the status shows
  "Restarting...".
- **In the game:** `say Restarting in 5 minutes.` at the start, then at
  30/15/10/5/2/1 minutes, 30 and 10 seconds, and each of the last five
  seconds. Cancel says `Restart cancelled.`
- **Nobody online:** it restarts at once (counted with the same ping as the
  Players tile). If the ping fails, it warns anyway. A stopped server is
  simply started, like the plain Restart button.
- **Ends a countdown:** Cancel, Stop, Kill, the plain Restart, an
  executable update, or the server stopping or crashing (checked before
  each warning). Starting a new warned restart replaces the old one.
- **Schedules:** choosing "Restart Server" shows "Warn players first"
  (No warning or one of the times). It is stored in the schedule's
  `action_id` (backups keep the backup id there), so no database change.
  The restart happens that long after the scheduled time.
- **API:** `POST /api/v2/servers/<id>/action/restart_server/<minutes>`
  answers `{"restart_in": seconds}` (0 = restarted at once; another
  minutes value gives 400 `INVALID_WARNING_TIME`).
  `POST .../action/cancel_restart` cancels (409 `NO_RESTART_PENDING` if
  there is none or the restart already began). `GET .../stats` and the
  live websocket stats carry `restart_in` (seconds, or null). The task API
  checks a restart's `action_id` too; it now also checks on PATCH (not
  only POST) that a backup schedule's id is one of this server's backups,
  and answers 405 `BACKUP_NOT_FOUND` instead of a server error for an
  unknown id.
- **How:** `app/classes/shared/restart_countdown.py` (a thread per
  countdown; a lock makes a Cancel in the last second either win or
  report "too late", never both). `ServerInstance` holds the current one
  (`start_restart_countdown`, `cancel_restart_countdown`,
  `restart_countdown_left`). The panel button calls the API directly; a
  schedule goes through the command queue (`tasks.command_watcher`).
  Counting the players pings the server (up to a few seconds), so the API
  handler does it off the web thread.
- **Not done (ideas):** a custom message, a warning before a scheduled
  stop, showing the warning time in the schedules list (it shows the
  action name only, as before).
- **Checked:** 21 unit tests (`tests/classes/shared/test_restart_countdown.py`,
  with a fake clock: warning times, cancel, stop, the last-second race,
  nobody online), and `dev/handoff-tools/test_restart_warned.js` (about 2
  minutes: dialog, banner, console text, reload, Cancel, Stop, a full one
  minute countdown that restarts the fake server, the schedule form, phone
  width). `test_server.js` and `crawl.js` still pass.

### Minecraft 26.1 save layout (players fixed)

Found while planning the world tools, by reading the 26.3 server jar (it is
no longer obfuscated): 26.1 moved files inside the world folder, and
converts older worlds the first time it loads them.

- Player files: `playerdata/`, `stats/`, `advancements/` became
  `players/data/`, `players/stats/`, `players/advancements/`. The Players
  tab looked only in the old folders, so it listed nobody on 26.x servers.
  `player_data.player_folder()` now uses the new folder when it exists.
  The keys inside the player files did not change. Test:
  `test_players_folder_of_minecraft_26`.
- Dimensions: `DIM-1` and `DIM1` became `dimensions/minecraft/the_nether`
  and `dimensions/minecraft/the_end`; the overworld's region files moved to
  `dimensions/minecraft/overworld`. World-level data moved out of
  `level.dat` into `data/minecraft/*.dat`, and the dragon fight is in
  `dimensions/minecraft/the_end/data/minecraft/ender_dragon_fight.dat`.
  The world tools handle both layouts.

### World tools (done)

What the owner approved: "World tools (download the world as a zip, reset
the Nether or the End)".

- **Panel:** a World tab after Backup, for Java and Bedrock servers. It
  needs the Backup permission (a backup can replace the world anyway). It
  shows the world's name, the version that last saved it, the seed (with a
  copy button), when it was last saved and its size; a "Download world"
  button; and a card for each dimension (Overworld, Nether, End) with its
  size, its folders and the players who logged off there.
- **Download:** a zip of the world folders (Bukkit's `world_nether` and
  `world_the_end` too), named `<server>-<world>-<date>-<time>.zip`, with
  paths as in the server folder, so it unpacks straight into another
  server. Region files and other compressed files are stored, not
  compressed again (fast). `session.lock` and links are left out.
  - While a Java server runs, Crafty sends `save-off` and
    `save-all flush`, waits for "Saved the game" (up to 30 seconds; the
    zip is made anyway and the page says so), zips, then sends `save-on`.
    A Bedrock server must be stopped: its console cannot hold off saving.
  - The zip is made in the background in `temp/world-downloads/` (free
    disk space is checked first). The page asks every 2 seconds and starts
    the download when it is ready; after a reload it shows a "Download
    zip" button instead. A zip downloads once, only for the user who made
    it, within an hour; then it is deleted.
- **Reset:** Java only, with the server stopped and no backup running. A
  dialog explains what happens, names the players who logged off in that
  dimension (they come back at the same spot), and needs a tick ("cannot
  be undone"). It deletes the dimension's folders in every layout
  (`DIM-1`/`DIM1`; Bukkit's `world_nether/DIM-1` and `world_the_end/DIM1`;
  26.1's `dimensions/minecraft/the_nether` and `.../the_end`).
  - For the End up to 1.21 it first removes the dragon fight record from
    `level.dat` (`Data.DragonFight`; `Data.DimensionData."1".DragonFight`
    before 1.16; also Bukkit's `world_the_end/level.dat`). With the old
    record a new End gets no dragon, exit portal or gateways; without it
    the game looks at the End again, spawns a dragon and makes them. If
    `level.dat` cannot be read, nothing is deleted. From 26.1 the record is
    in the End's own folder and goes with it.
  - The overworld cannot be reset here.
- One world tool at a time per server: a download and a reset never
  overlap.
- **API** (Backup permission; the audit log records each reset and each
  downloaded zip):
  - `GET /api/v2/servers/<id>/world`: what the page shows (`edition`,
    `name`, `folder`, `exists`, `size`, `version`, `seed` as a string,
    `last_played` in seconds, `dimensions`, `running`, `busy`, and this
    user's `download`).
  - `POST .../world/download` starts a zip (404 `WORLD_NOT_FOUND`; 409
    `WORLD_BUSY`, or `STOP_SERVER_FIRST` for a running Bedrock server; 507
    `OUT_OF_SPACE`). `GET .../world/download` gives its state: `zipping`;
    `ready` with `token`, `filename`, `size`, `files` and `saved`; or
    `failed` with `error` and `message`. `GET .../world/download/<token>`
    sends the zip once (404 `DOWNLOAD_NOT_FOUND`).
  - `POST .../world/reset` with `{"dimension": "the_nether"}` or
    `"the_end"` answers `{"removed": [folders], "dragon_reset": bool}`.
    Errors: 400 `INVALID_JSON`, `INVALID_DIMENSION`, `NOT_SUPPORTED`; 409
    `SERVER_RUNNING`, `BACKUP_RUNNING`, `WORLD_BUSY`, `NOTHING_TO_RESET`;
    500 `LEVEL_DAT_ERROR`, `RESET_FAILED`.
- **How:** `app/classes/helpers/world_tools.py` (the world and its
  dimensions in each layout, the zip, the download jobs, the reset);
  `player_data.remove_tag` (cuts a tag out of an NBT file: a compound has
  no length field, so that is safe) and `players_by_dimension`;
  `ServerInstance.flush_and_hold_saves` in `server.py`
  (`ServerOutBuf.total` counts console lines, to find the new ones after
  the buffer is trimmed); `app/classes/web/routes/api/servers/server/world.py`;
  `templates/panel/server_world.html`; `css/partial/crafty-world.css`.
- **Not done (ideas):** uploading a world from a zip, resetting the
  overworld or choosing a new seed, reading Bedrock's `level.dat` (the page
  shows only the name and size for Bedrock), a progress bar for the zip.
- **Checked:** 30 unit tests (`tests/classes/helpers/test_world_tools.py`:
  the three layouts, links, the dragon record in both places and in
  Bukkit's End, a broken `level.dat`, folders outside the server, the zip's
  contents, one-time tokens) and `dev/handoff-tools/test_world.js` (35
  checks: API errors, the page, a download while stopped and while
  running, reset refused while running, the End and Nether resets, Cancel,
  phone width). `crawl.js` (now with the World tab), `test_server.js` and
  `test_players.js` still pass. The tests' NBT writer moved to
  `tests/classes/helpers/nbt_writer.py`.

### Off-site backups (done)

The owner's pitch: "Backups to another disk, a network share or cloud
storage. A backup on the same disk doesn't help if that disk dies."

- **Storage places** (superuser only): Panel Config → new tab "Off-site
  storage" (`/panel/offsite`). A place is a **folder** (another disk or a
  mounted network share) or **S3-compatible storage** (AWS S3, Backblaze
  B2, Cloudflare R2, Wasabi, MinIO, ...: address, bucket, optional folder
  prefix, region, access key, secret key). Add, edit, Test, remove. The
  secret key never goes to the browser (`has_secret`); leaving it empty
  when editing keeps the saved one.
- **Folder safety:** Test writes a marker file `.better-crafty-offsite`
  into the folder; copies refuse a folder without it ("not connected"), so
  an unmounted disk's empty mount point is never filled. Test warns when
  the folder is on the same disk as the backups; folders inside the
  servers or backups folders are refused.
- **S3:** hand-written AWS Signature V4 client (`requests` only, no new
  package), path-style addresses except virtual-host for `*.amazonaws.com`
  buckets without dots; region guessed from the address; multipart upload
  above 16 MiB with retries; Test warns about `http://` addresses.
- **Per backup** (backup's settings page, zip backups only): "Off-site
  copy" section: choose the place and how many copies to keep there (0
  keeps all); it saves at once. Shows how the last copy went, a progress
  bar while copying, "Copy now", and the list of copies there; each copy
  is marked "Also here" or has "Bring back", which downloads it into the
  backup folder (named like a local backup, time set from the name) so it
  can be restored as usual.
- After every zip backup the newest backup is copied in the background
  (`server.backup_server` → `backup_mgr.offsite.start_copy`); one copy at a
  time per backup config, a backup finishing meanwhile is copied after.
  A failed copy notifies the server's users. Copies are named
  `<prefix>/<backup_id>/<server-name>_<YYYY-mm-dd_HH-MM-SS>.zip`.
- The Backups tab shows an "Off-site copy" fact per backup (place, copying,
  copied when, or the last copy failed).
- Removing a place stops the backups that used it (they keep their local
  backups; the copies already there are kept).
- Database: migration `20261017_offsite_copies` (table `offsite_targets`;
  columns `offsite_id`, `offsite_keep`, `offsite_status` on `backups`),
  then `20261018_offsite_nullable` (those three columns accept NULL).
- **Going back to the original Crafty:** the original does not know the
  three columns and leaves them out when it adds a backup. With the
  columns NOT NULL (peewee's `add_columns` gives them no database default)
  it failed with `NOT NULL constraint failed: backups.offsite_id`. Fixed
  by `20261018_offsite_nullable` (peewee's `drop_not_null`, a table
  rewrite that keeps the rows) and by reading NULL as "no off-site copy"
  (`offsite_id or ""`, `offsite_keep or 0`, `keep_newest` with None).
  Tested by hand on a copy of a real install: upgrade (rows kept), the
  original Crafty 4.11.0 (`fe65b372`) on that database adds a backup and
  shows the Backups page, then this fork reads that backup (no off-site
  copy, settings page and PATCH fine), and a brand-new install ends with
  the new migration. Unit test:
  `test_backups_added_by_the_original_crafty`.
- API: `/api/v2/crafty/offsite` (GET list, POST add),
  `/api/v2/crafty/offsite/test` (POST, also with `target_id` to reuse the
  saved secret), `/api/v2/crafty/offsite/<id>` (PATCH, DELETE);
  `/api/v2/servers/<id>/backups/backup/<id>/offsite` (GET status and
  copies, `?copies=0` skips the list; PATCH place and keep; POST
  `{"action": "copy"}` or `{"action": "fetch", "name": ...}`), Backup
  permission. Errors use `Refused` (moved to
  `app/classes/web/routes/api/refused.py`, shared with the World API).
- **Docker:** a folder place must be mounted into the container (for
  example `-v /mnt/backupdisk:/crafty/offsite`, then use `/crafty/offsite`
  as the folder). Put that in the README's Install section.
- **Checked:** 23 unit tests (`tests/classes/helpers/test_offsite.py`: the
  signer against AWS's published examples, names, settings, folder place,
  S3 against a fake server with multipart, retries and errors) and 6
  (`tests/classes/shared/test_offsite_copies.py`: copying after backups,
  keep, a missing disk, bring back, removing a place, backups added by the
  original Crafty);
  `dev/handoff-tools/test_offsite.js` passed every check against a folder
  and a local S3 server (versitygw in Docker: `docker run -d -p 7070:7070
  -e ROOT_ACCESS_KEY=testkey -e ROOT_SECRET_KEY=testsecret123
  versity/versitygw posix /tmp/vgw`, then create the bucket), desktop and
  phone. Without the `S3_*` variables the script tests only the folder.
- **Not done (ideas):** SFTP or WebDAV places, encrypting copies before
  upload, copying snapshot backups, a test against real AWS or B2 (only
  versitygw and the fake were used).

### Upstream (checked 2026-10-17)

- Upstream's newest release is still `v4.11.0` (`fe65b372`). Their `dev`
  branch has 21 commits towards 4.11.1 (Hytale bans format, a file manager
  speed-up, ANSI colours in the terminal, Bedrock NetherNet stats, a
  per-server ping mode with a database migration `20261005_ping_mode`).
- Not merged: it is unreleased, it has a database migration, and the
  terminal and config tab parts will conflict with this fork's changes.
  Merge when 4.11.1 is released (`git fetch upstream`, merge the tag,
  resolve conflicts, run every check and browser test), then bump
  `major`/`minor`/`sub` and release.

### Files (session 12)

- `app/classes/helpers/helpers.py`, `app/classes/shared/tasks.py`,
  `app/classes/web/panel_handler.py`, `server_handler.py`,
  `app/frontend/templates/footer.html`, `app/config/version.json`
- `.github/workflows/ci.yml` (new), `tests/classes/helpers/test_update_check.py`
  (new), `test_server_properties.py`, `test_command_data.py`,
  `app/classes/shared/backup_mgr.py`, `app/classes/controllers/passkey_controller.py`
- Pop-ups: `static/assets/js/shared/misc.js`, `files.js`, `editor.js`,
  `root-dir.js`, `userSettings.js`, `backupCodes.js`, 26 templates,
  `app/classes/web/base_handler.py`
- Database lock: `app/classes/models/management.py`,
  `tests/classes/models/test_backups_query.py` (new)
- 26.1 player folders: `app/classes/helpers/player_data.py`,
  `tests/classes/helpers/test_player_data.py`
- Warned restart: `app/classes/shared/restart_countdown.py` (new),
  `server.py`, `tasks.py`, `app/classes/controllers/servers_controller.py`,
  `app/classes/web/routes/api/servers/server/action.py`, `stats.py`,
  `tasks/index.py`, `tasks/task/index.py`,
  `templates/panel/parts/details_stats.html`, `server_schedule_edit.html`,
  `css/partial/crafty-server-overview.css`, `en_EN.json`,
  `tests/classes/shared/test_restart_countdown.py` (new),
  `dev/handoff-tools/test_restart_warned.js` (new)
- World tools: `app/classes/helpers/world_tools.py` (new),
  `player_data.py`, `server.py`,
  `app/classes/web/routes/api/servers/server/world.py` (new),
  `api_handlers.py`, `panel_handler.py`,
  `templates/panel/server_world.html` (new), `server_controls_list.html`,
  `m_server_controls_list.html`, `css/partial/crafty-world.css` (new),
  `en_EN.json`, `tests/classes/helpers/test_world_tools.py` (new),
  `tests/classes/helpers/nbt_writer.py` (new, moved out of
  `test_player_data.py`), `dev/handoff-tools/test_world.js`,
  `world_fixtures.py` (new), `setup_testdata.py`, `player_fixtures.py`,
  `crawl.js`, `fake_server/FakeServer.java` and `server.jar`
- Off-site backups: `app/classes/helpers/offsite.py` (new),
  `app/classes/models/offsite.py` (new), `management.py`,
  `app/classes/shared/offsite_copies.py` (new), `backup_mgr.py`,
  `server.py`, `translation.py` (`translate_section`),
  `app/classes/web/routes/api/crafty/offsite.py` (new),
  `.../servers/server/backups/backup/offsite.py` (new),
  `app/classes/web/routes/api/refused.py` (new), `world.py`,
  `api_handlers.py`, `panel_handler.py`,
  `app/migrations/20261017_offsite_copies.py` (new),
  `templates/panel/offsite.html` (new), `server_backup_edit.html`,
  `server_backup.html`, `crafty_config_list.html`,
  `m_crafty_config_list.html`, `css/partial/crafty-offsite.css` (new),
  `en_EN.json`, `tests/classes/helpers/test_offsite.py` (new),
  `tests/classes/shared/test_offsite_copies.py` (new),
  `dev/handoff-tools/test_offsite.js` (new), `crawl.js`

## Session 13: Forge, NeoForge and server memory (done)

The owner asked what was still open, then to start with whatever needs
most attention and, when done, give suggestions for later and stop. The
biggest untested case was the Mods tab on Forge, so real servers were made
through Crafty's own Create server (download, 1 to 3 GB) and run by it.

- **Mods tab on servers made and run by Crafty:**
  - Forge 1.21.1 (52.1.20, started with `forge-1.21.1-52.1.20-shim.jar`):
    found as Forge 1.21.1. Installed Chunky, and Waystones, which brought
    Balm; all three loaded and the server reached `Done`. While it ran:
    the Installed list named all three from Modrinth; Turn off and Turn on
    said to restart; Fabric API was refused (`NO_COMPATIBLE_VERSION`) and
    is not in search; an older Waystones from the version list was offered
    the update, which put the newest back; after Restart (from Crafty) the
    newest Waystones loaded.
  - Forge 1.20.1 (47.4.28, started with
    `@libraries/net/minecraftforge/forge/.../unix_args.txt`): found as
    Forge 1.20.1; Waystones (with Balm) and Chunky loaded, `Done`.
  - NeoForge 1.21.1 (21.1.265): found as NeoForge 1.21.1; Waystones (with
    Balm) and Chunky loaded, `Done`.
- **Fixed (upstream bug): memory lost on Forge 1.17 to 1.20.2 and on every
  NeoForge server** (`app/classes/installers/modded.py`, `_handle_mid`).
  After the installer, Crafty rewrote the start command as
  `java @user_jvm_args.txt @libraries/.../unix_args.txt nogui "$@"`. It had
  no `-Xms` / `-Xmx`, so the memory picked when creating the server was
  dropped (Java takes a quarter of the machine's memory by default) and
  the Config page showed no memory fields; and `"$@"` (`%*` on Windows),
  which is for the shell, reached the server as an argument. Now:
  `java @user_jvm_args.txt -Xms1024M -Xmx3072M @libraries/.../unix_args.txt nogui`.
  The flags come after `user_jvm_args.txt`, so the Config page's setting
  wins over that file. Checked on the running servers (`jcmd ... VM.flags`)
  and on the Config page. Servers made before this keep their old command
  (no memory fields); adding `-Xms1024M -Xmx4096M` after
  `@user_jvm_args.txt` in the start command brings the fields back.
- **Fixed (upstream): 1 GB in the create wizard became 1000M**
  (`Helpers.float_to_string`), so the Config page showed 0.977 and 2.93 GB
  for 1 and 3. It is now 1024M per GB, rounded to whole MiB, as imports
  already were. A Paper server made by download with 1 to 3 GB gets
  `-Xms1024M -Xmx3072M`; the Config page shows 1 and 3.
- Tests: `tests/classes/installers/test_modded.py` (new: the Forge 1.20.1
  and NeoForge commands keep the memory, without `"$@"`), and
  `test_java_memory.py` (the wizard's GB become whole MiB). 301 pass
  then.
- In the cloud sandbox, Java started by Crafty can download only with the
  sandbox's Java proxy settings (`JAVA_TOOL_OPTIONS`), which the usual
  start scripts remove (they print into the console); the Forge and
  NeoForge installers download their libraries, so Crafty was started
  without removing them. On a normal machine nothing is needed.

### Suggestions for later (given to the owner)

1. **Modpacks:** make a new server from a Modrinth modpack (`.mrpack`):
   pick a pack, Crafty sets up the loader and downloads every mod.
2. **Data packs:** install Modrinth data packs into the world's
   `datapacks` folder (works on plain vanilla servers too).
3. **Mod update notices:** a badge on the dashboard when a server's mods
   or plugins have updates, and an optional scheduled "update all" before
   a restart (with a backup first).
4. **Let Bedrock players join:** one button that installs Geyser (on
   Modrinth) and Floodgate (from GeyserMC) and opens the Bedrock port.
5. **Server software updates:** move Paper or Purpur to the newest build,
   or to a new Minecraft version, from the panel, with a backup first.
6. **Crash explainer:** when a server crashes, show the reason in plain
   words from the crash report ("mod X needs Y", "needs Java 21").
7. **Memory fields for older Forge and NeoForge servers:** offer to add
   the memory flags when the start command has none.
8. **Copy a server:** clone a server (or save it as a template) to try
   changes without touching the real one.

### Files (session 13)

- `app/classes/installers/modded.py`, `app/classes/helpers/helpers.py`
- `tests/classes/installers/test_modded.py` (new),
  `tests/classes/helpers/test_java_memory.py`
- `CLAUDE.md` (test count), `handoff.md`

## Session 14: Dashboard and server tabs cleanup (done)

The owner sent screenshots of the two most visited pages and asked for a
general cleanup and a nicer look, starting with those.

- **Server page tabs** (`parts/server_controls_list.html`, used by all 15
  server pages; the phone copy `m_server_controls_list.html` is gone):
  one row of tabs with an icon each. When they don't fit (phones, narrow
  windows) the row scrolls sideways, the edges fade, arrow buttons appear
  and the open tab is scrolled into view. All 12 fit at 1540 px wide. The
  phone's old "Server Controls" drop-down is replaced by the same row. A
  failed backup turns the Backup tab red with a mark; an update waiting
  turns Update Center yellow (`details_stats.html`). "Player Controls" is
  now "Players". The styles are under "Server page tabs" in `crafty.css`.
- **Dashboard** (`dashboard.html`, new `partial/crafty-dashboard.css`,
  new `parts/dashboard_actions.html` and `parts/dashboard_status.html`,
  shared by the table and the phone cards):
  - Top: one row of tiles (Servers with online/offline, Players, CPU,
    Memory, one per monitored disk), each with a bar that turns yellow at
    70% (75% for disks) and red at 90%. Before, the colours were fixed
    (memory was always red).
  - Servers card: search box (with icon) and the column gear next to
    Stop All and Create New Server; no "Showing 1 to 3 of 3 entries".
  - Table: bold server names, a drag handle that shows on hover, square
    start/stop/restart/kill/clone buttons, CPU and memory as a number
    over a small bar, status as the same pills as the server page.
  - Phone: one card per server (name, status, buttons; the arrow shows
    CPU, memory, size, players, port, version).
  - Live updates now also change the online/offline counts and hide or
    show Stop All; the phone cards update too (before they never did).
    Unknown versions show "—" instead of "False"; usage shows one decimal.
  - Removed: the inline `<style>` (moved to the new CSS file), old unused
    rules in `crafty.css` (`.actions_serveritem`, `#desc_id`,
    `.disk-usage`, `.server-desc`), a duplicated `id="host_storage"` and
    stray closing tags.
- **Fixed (upstream bug): host CPU was divided by the number of cores**
  (`remote_stats/stats.py`, `try_get_cpu_usage`): `psutil.cpu_percent()`
  is already for the whole machine, so 40% on 8 cores showed 5%. The
  owner's screenshot showed "0.02". Per-server CPU still divides (a
  process's percent can go above 100). Test:
  `tests/classes/remote_stats/test_host_cpu.py` (new). 303 pass.
- **Fixed (upstream): no tab lit on the add/edit backup pages**
  (`panel_handler.py` set `"backups"`, the tab checks `"backup"`).
- Checked: the dashboard at 1540, 1100 and 390 px wide; a server started
  and stopped (counts, pills, buttons, Stop All, phone cards change
  live); search; the column gear; all server sub-pages and the add pages
  (tabs there, right tab lit, no page errors, desktop and phone);
  `crawl.js`, `test_server.js`, `test_world.js`, `test_backups.js` pass.
  (`test_backups.js` expects only the default plan plus its own; remove
  other plans from server 1 first.)

### Files (session 14)

- `app/frontend/templates/panel/dashboard.html`,
  `parts/dashboard_actions.html` (new), `parts/dashboard_status.html`
  (new), `parts/server_controls_list.html`, `parts/details_stats.html`,
  `parts/m_server_controls_list.html` (deleted), the 15 `server_*.html`
  pages that include the tabs
- `app/frontend/static/assets/css/crafty.css`,
  `partial/crafty-dashboard.css` (new)
- `app/classes/remote_stats/stats.py`, `app/classes/web/panel_handler.py`
- `app/translations/en_EN.json` (`dashboard.searchServers`, "Players")
- `tests/classes/remote_stats/test_host_cpu.py` (new)
- `dev/handoff-tools/test_world.js`, `readme_shots.js` (new tab selectors)
- `CLAUDE.md` (test count), `handoff.md`

## Session 15: Terminal, Config, Backups; Unraid; special items (done)

- **Terminal** (`server_term.html`, `partial/crafty-terminal.css`): the
  command line is joined to the bottom of the output like a real
  terminal, stays dark when typing in it (the theme turns focused boxes
  light lavender), purple `>` prompt, the send button inside it (only the
  icon on phones). The output is darker (`--deep-bg`), "No console output
  yet" sits in the middle, and the panel lines up with the tab bar.
- **Config** (`server_config.html`, `partial/crafty-config.css`): two
  columns on wide screens (`.config-grid`, `.config-span` for a full row;
  inputs line up at the bottom of each row), one on phones. Bigger boxes
  (0.875rem text, 2.5rem high), bold labels with the help text under
  them, commands and paths in the monospace font, the working directory
  as a dashed locked box, section headers with a purple icon and a line
  under them, sections on the darker background. The save bar is a
  floating card that stays at the bottom while scrolling; Cancel is a
  quiet button. The page's inline `<style>` for switches was the same as
  `crafty.css` and is gone.
- **Backups** (`partial/crafty-backup-list.css`): plan cards on the darker
  background, smaller pills, labels like the dashboard's, wider fact
  columns. The pill says "Default" (it said "Default Backup" next to a plan
  usually called "Default Backup"; `serverBackups.default`).
- **Unraid template** (`docker/unraid.xml`): image
  `giorgospap777/better-crafty`, our GitHub for the project, support
  (Issues), template and icon; new description; no Discord or Ko-fi;
  folders under `/mnt/user/appdata/better-crafty/` so it does not share
  folders with a Crafty 4 install by accident.
- Checked: the three pages at 1540 and 390 px, the Terminal with a
  running server's output; `test_config.js`, `test_backups.js`,
  `test_server.js`, `test_complete.js`, `test_complete_phone.js` pass
  (`test_complete_phone.js` failed once on "chat cannot change it" and
  passed on the next two runs; a timing flake, the console code did not
  change), the tab crawl and `crawl.js` show no errors.
- **Items in a shulker box or bundle** (`server_admin_controls.html`,
  `crafty-players.css`): the owner could not see an enchanted sword's
  enchantments inside a shulker box. Each item in the box is now a button;
  its details (enchantments, durability, potion...) show in a second box
  under the contents, and the shulker box stays selected. Works with and
  without item pictures. Also fixed: the yellow outline of the selected
  slot disappeared on the slot just clicked (the focus rule removed it).
  The test player's shulker box now holds an enchanted diamond sword
  (`player_fixtures.py`); `test_item_icons.js` and `test_player_details.js`
  click it and check its enchantments.
- **Special items** (`item_icons.py`): the last items with no picture are
  drawn: banners (pole, bar and cloth in each of the 16 colours), the
  decorated pot, the dragon head, the piglin head and the four copper golem
  statues. Boxes and poses copied from the game's model code (`Cube` with
  the part's pose, mirroring and single flat faces, like `ModelPart`). Now
  1657 of 1658 items have a picture (all but air).
- **Drawing fix**: faces were drawn back to front by their middle, which
  goes wrong when a small box stands on a big face (a scale of the dragon
  head vanished). Each picture now keeps how near every pixel is and a
  face only covers what is behind it. This also fixed the ledge of
  shelves, the posts of walls, the piglin's snout and the banner's bar.
  Drawing every picture takes about 4.6 s instead of 3.2 s. Glass, ice,
  slime and honey look the same as before.
- Tests: `test_item_icons.py` checks a small box on a slab stays in front,
  that mirrored boxes still face outwards with their texture flipped, and
  that a banner, a pot and a statue are drawn (306 pass). The test player's
  ender chest holds a banner, the two heads, a pot and a statue
  (`player_fixtures.py`); the pictures were checked in the page.

### Files (session 15)

- `app/frontend/templates/panel/server_term.html`, `server_config.html`
- `app/frontend/static/assets/css/partial/crafty-terminal.css`,
  `crafty-config.css`, `crafty-backup-list.css`
- `app/translations/en_EN.json` (`serverBackups.default`,
  `serverPlayerManagement.contentsHint`)
- `app/frontend/templates/panel/server_admin_controls.html`,
  `partial/crafty-players.css` (items in a box)
- `dev/handoff-tools/player_fixtures.py`, `test_item_icons.js`,
  `test_player_details.js`
- `app/classes/helpers/item_icons.py`,
  `tests/classes/helpers/test_item_icons.py` (special items, drawing fix)
- `docker/unraid.xml`, `handoff.md`

## Session 16: new server from a modpack; data packs; mod update notices

The first of the bigger features (number 1 in "Suggestions for later",
session 13). Picked first because it is the one most asked for in modded
server panels and it reuses the Modrinth and Forge code already here.

### What the owner sees

- A **Modpack** tab in the new server pages (after Minecraft-Java, on all
  five pages). It lists Modrinth's most downloaded modpacks that can run on
  a server (packs Modrinth marks as client only are left out), with a
  search and "Show more". Each row has the icon, author, description,
  downloads, newest Minecraft versions and loaders.
- **Choose** loads the pack's versions into "Modpack version" (newest
  release picked; each shows its number, Minecraft version, loader, date)
  and fills in the server name. Or **upload a `.mrpack`**: the page reads
  it and shows its Minecraft version, loader, file count and size, and how
  many files are only for players.
- Memory (2 and 6 GB to start, the minimum never above the maximum), port,
  roles, **Build Server!**. The browser goes to the new server's Terminal,
  which shows each step ("Java 21 will run the server", "Downloaded 9 of
  18 files", "The modpack is installed"). The lines are kept, so the
  Terminal shows them when opened later too, until the server's first
  start. The EULA is asked on the first start, like any new server.

### How a pack is built (`app/classes/helpers/modpacks.py`)

1. Read `modrinth.index.json` (format 1, game minecraft) and check every
   file: a safe path inside the server folder, an `https` link on
   `cdn.modrinth.com`, `github.com`, `raw.githubusercontent.com` or
   `gitlab.com`, a sha512, at most 256 MB. Files marked
   `env.server: unsupported` and `resourcepacks/`, `shaderpacks/` are left
   out. Limits: pack 1 GB, 2000 files, 16 GB in all; overrides 50000 files,
   4 GB.
2. Ask Mojang for the Minecraft version (it also says which Java it
   needs). Pick the oldest installed Java that is new enough
   (`helper.find_java_installs()`; the Docker image has 8, 11, 17, 21 and
   25); with none, `java`.
3. Check the free disk space (pack size plus 1 GB), download the files 6 at
   a time (sha512 and size checked, a hidden `.part` file renamed when
   done, one retry), then copy `overrides/` and `server-overrides/`
   (server wins; `client-overrides/` ignored).
4. Set `server-port` and `eula.txt` from the wizard (a pack's own
   `eula=true` does not count), write `crafty-modpack.json` (where the pack
   came from, its version, loader and files, for a later "update the
   pack").
5. Set up the loader: **vanilla** (Mojang's `server.jar`, sha1 checked),
   **Fabric** (the server launcher from `meta.fabricmc.net`), **Quilt**
   (the installer from `maven.quiltmc.org`, sha512 checked, run with
   `install server ... --download-server`, then deleted), **Forge** and
   **NeoForge** (the installer from their maven, sha1 checked when the
   maven has one, then run by the same code as the Java wizard's Forge
   servers; `modded.py` now keeps the chosen Java instead of `java`).
6. The command is `"<java>" -Xms…M -Xmx…M -jar <jar> nogui`.

Errors (a bad pack, a download that fails, no space, an unknown Minecraft
version, an installer that fails) end the install with "The modpack could
not be installed: …" in the Terminal and a pop-up; the server stays so its
files can be looked at, and can be deleted.

### API

- `GET /api/v2/crafty/modpacks/?query=&offset=`: one page of packs.
- `GET /api/v2/crafty/modpacks/versions/?project_id=`: a pack's versions.
- `GET /api/v2/crafty/modpacks/file/?name=`: what is in an uploaded
  `.mrpack` (name inside `import/upload`; `.mrpack` only, no paths).
- `POST /api/v2/servers/` with `minecraft_java_create_data.create_type`
  `"modpack"` and `modpack_create_data` (`project_id` and `version_id`, or
  `archive_name`; `mem_min`, `mem_max`, `server_properties_port`).
- All need superuser or "create server". Uploads use the import upload
  route, which now takes `.mrpack`.

### Tested

- `tests/classes/helpers/test_modpacks.py` (51), `test_modpack.py` (4) and
  a new `test_modded.py` case, all with fake downloads; 362 pass.
- `dev/handoff-tools/test_modpack.js` (needs the internet): the tab, the
  list, search, choosing, versions, refused requests, an upload (a small
  pack made by the script), phone width, then a real build of "Server
  Optimized" (Fabric, Minecraft 1.21.1, 18 mods, 15 MB): mods, launcher,
  Java 21, memory, port, EULA, record, no leftover files; deletes the
  server at the end.
- **Not tried here:** running the Quilt, Forge or NeoForge installers and
  starting a built server. The cloud container may not run downloaded
  jars. The installers are run the same way as the Java wizard's Forge
  servers, which were tried in session 13. The owner should build one
  Forge, one NeoForge and one Quilt pack, and start one.

### Ideas for later

- "Update the pack" from `crafty-modpack.json` (keep the world and
  configs the owner changed).
- CurseForge packs (needs an API key from CurseForge).
- Show the pack's name and version on the Mods tab.

### Files (session 16)

- New: `app/classes/helpers/modpacks.py`, `app/classes/installers/modpack.py`,
  `app/classes/web/routes/api/crafty/modpacks.py`,
  `app/frontend/templates/server/modpack_wizard.html`,
  `tests/classes/helpers/test_modpacks.py`,
  `tests/classes/installers/test_modpack.py`,
  `dev/handoff-tools/test_modpack.js`
- Changed: `app/classes/helpers/modrinth.py` (modpack search, versions,
  a shared `download()`), `app/classes/installers/modded.py` (keeps the
  Java), `app/classes/shared/import_helper.py`,
  `app/classes/shared/main_controller.py`,
  `app/classes/web/routes/api/servers/index.py` (schema),
  `app/classes/web/routes/api/api_handlers.py`,
  `app/classes/web/server_handler.py` (`modpack_step1`),
  `app/classes/helpers/file_helpers.py` and
  `app/classes/web/routes/api/crafty/imports/upload.py` (`.mrpack`),
  `app/frontend/static/assets/js/shared/upload.js` (a `modpack` upload;
  the uploaded name is escaped), `partial/crafty-mods.css`, the four other
  wizard pages (tab), `app/translations/en_EN.json` (`modpackWizard`),
  `tests/classes/installers/test_modded.py`, `CLAUDE.md`, `handoff.md`

### Data packs (the second bigger feature)

Data packs work on every Java server, vanilla too, so they help the
servers the Mods tab could do nothing for.

What the owner sees: the Mods tab has two buttons at the top, **Mods and
plugins** and **Data packs**. A server whose type is not found (vanilla)
opens on Data packs; the choice is remembered per server in the browser.
The Mods and plugins view of such a server says "A vanilla server cannot
load mods or plugins, but it can use data packs" with a link. The Data
packs view shows the Minecraft version and the folder
(`<level-name>/datapacks/`), the packs in it (zips, turned off zips and
pack folders), and the same search, Versions list, Install, Update, Update
all, Turn off and Remove as for mods. A pack folder (one made by hand) can
only be removed: the game loads any folder whatever its name. When the
server is running, the message says to type `/minecraft:reload` (works on
Paper too, where `/reload` means plugins) or restart. Before the first
start the world folder is made, and the game uses the packs when it makes
the world (what world generation packs like Terralith need).

How: `app/classes/helpers/datapacks.py` reuses the Modrinth code
(`modrinth.py` gained shared pieces: `search_projects`, `loader_versions`,
`version_summary`, `checked_file`, `identify`, `get_projects`,
`only_one`, `sha1_of`). Search facets `project_type:datapack` and the
version; versions and updates with loader `datapack`; the version's zip
(its main file if a zip, else its first zip; a project can put the mod jar
in the same version); turned off is `x.zip.disabled`; required data packs
are installed too, and the names Modrinth has no data pack for are listed.
The folder is refused when `level-name` points outside the server or
`datapacks` is a link; links and hidden files inside it are skipped.

API (Files permission, like the mods): `GET /api/v2/servers/{id}/datapacks/`
(`?game_version=`), `GET .../datapacks/search/?query=&offset=`,
`GET .../datapacks/versions/?project_id=`, `POST .../datapacks/install/`
(`project_id`, `version_id`, `game_version`), `POST .../datapacks/pack/`
(`file`, `action` enable, disable or remove). Each change goes in the audit
log.

Tested: `tests/classes/helpers/test_datapacks.py` (15, fake Modrinth);
377 pass. `dev/handoff-tools/test_datapacks.js` (needs the internet) on
server 1: opens on Data packs, version, list, refused requests, installs
Terralith, off and on, an older version and its update, a pack folder,
removing both, switching views, phone width. `test_mods.js` now clicks
Mods and plugins first (server 1's type is not found).

Not done: turning off a pack folder (would need the game's own
`/datapack disable` while running); a "Reload now" button (sending
commands needs another permission).

Files: new `app/classes/helpers/datapacks.py`,
`app/classes/web/routes/api/servers/server/datapacks.py`,
`tests/classes/helpers/test_datapacks.py`,
`dev/handoff-tools/test_datapacks.js`; changed `modrinth.py` (shared
pieces), `api_handlers.py` (routes), `panel_handler.py` (`MODS_TEXT`),
`server_mods.html`, `crafty-mods.css`, `en_EN.json` (`serverMods`),
`test_mods.js`, `CLAUDE.md`, `handoff.md`.

### Mod update notices (the third bigger feature)

What the owner sees:

- On the **dashboard**, a purple puzzle badge with a number next to a
  server's name (table and phone cards) when its mods, plugins or data
  packs have updates on Modrinth. Hovering lists them ("Updates on
  Modrinth: Chunky (1.4.28 → 1.4.40)"); clicking opens the Mods tab. Only
  users with the Files permission on the server see it.
- The same number on the server's **Mods** tab in the tab bar. It goes
  away as soon as the updates are installed on the Mods tab.
- A new schedule action, **Update mods and plugins** (Java servers only),
  with a line explaining it. When it runs it checks Modrinth; with nothing
  to update it does nothing (no backup, no restart). Otherwise it stops the
  server, makes a backup with the server's default backup, installs every
  update, and starts the server again if it was running. With no backup
  set up, or a failed backup, nothing is updated. The result goes to the
  notification bell and the audit log ("Updated on Survival: ...").
- The schedule list now shows actions in words ("Restart Server", "Update
  mods and plugins") instead of `restart`.

How: `app/classes/helpers/mod_updates.py`. Crafty checks every Minecraft
Java server 2 minutes after starting and then every 6 hours (a job in
`tasks.py`, 2 seconds between servers), and the Mods tab refreshes a
server's entry whenever it lists the files. The result is kept in
`app/config/db/servers/<id>/mod_updates.json` (so the dashboard reads a
small file and asks Modrinth nothing, and it survives a restart), with the
server type and Minecraft version chosen on the Mods tab when Crafty could
not find them (a choice wins over what is found; opening the tab without a
choice, when the type is found, clears it). Only files that are turned on
count: installing an update would turn a turned off file back on. For the
same reason the Mods tab's "Update all" now leaves turned off files out
(each still has its own "Update to" button). The scheduled task is the
command `update_mods_server` (`tasks.py` command watcher), run by
`ServerInstance.update_mods` in `server.py`.

Tested: `tests/classes/helpers/test_mod_updates.py` (14) and
`tests/classes/shared/test_update_mods.py` (5, the task's steps with a fake
server); 396 pass. `dev/handoff-tools/test_mod_updates.js` (needs the
internet) on server 1: an old Chunky jar gives the badge (desktop and
phone) and the tab number, updating it on the Mods tab clears both, a
turned off jar is not counted, the schedule form and list, then the task
run now updates the jar after a backup, and run again with nothing to do
makes no backup. `test_mods.js` and `test_datapacks.js` still pass.

Not done: warning the players before the task restarts the server (the
restart action has this; the update task stops at once, only when there
are updates); a setting to turn the 6-hourly check off (it sends only file
hashes to Modrinth, like opening the Mods tab).

Files: new `app/classes/helpers/mod_updates.py`,
`tests/classes/helpers/test_mod_updates.py`,
`tests/classes/shared/test_update_mods.py`,
`dev/handoff-tools/test_mod_updates.js`; changed `server.py`
(`update_mods`), `tasks.py` (job and command), `panel_handler.py`
(`mod_updates()` for the dashboard and server pages), the Mods and data
packs API handlers (keep the result, `update_count`), `dashboard.html`,
`parts/server_controls_list.html`, `server_mods.html` (tab number, Update
all), `server_schedule_edit.html`, `server_schedules.html`,
`crafty-dashboard.css`, `crafty.css`, `en_EN.json`, `CLAUDE.md`,
`handoff.md`.

## Session 17: Bedrock players (stopped by the owner)

The owner said "Continue", then "Ok wrap up your work, push and stop". The
container had been replaced, so the setup in "Development setup" was done
again (396 tests, pylint clean). Then the fourth bigger feature was built.

### What the owner sees

A "Bedrock players" card at the top of the Mods tab (mods and plugins
view) for Paper, Purpur, Folia, Spigot, Fabric, Quilt, NeoForge, Velocity,
Waterfall and BungeeCord. It has a Bedrock port box and one button, "Let
Bedrock players join". The button installs:

- Geyser from Modrinth (`wKkoqHrH`).
- Floodgate: from Modrinth (`bWrNNfkb`) on Fabric, Quilt and NeoForge. The
  plugin is not on Modrinth, so on Paper, Spigot and the proxies it comes
  from GeyserMC's download site (`download.geysermc.org`, checked with its
  sha256).
- ViaVersion (Modrinth `P1OZGk5p`) on Paper, Purpur, Folia and Spigot when
  the server is older than the newest Minecraft version Geyser speaks (or
  its version is unknown). Geyser's plugin says in its log that it needs
  ViaVersion then.

After that the card says players can join on port N, to open N for both
TCP and UDP, and (in Docker) to publish it for both. The button becomes
"Update Geyser and Floodgate". Running it again downloads only what
changed, and takes out other copies of Geyser or Floodgate (an old file
name, a turned off one). On Forge the card says Geyser does not run there.

### Facts found (no need to redo)

- Since October 2026 Bedrock uses NetherNet: the Geyser port needs **TCP
  and UDP** (TCP for signaling, UDP for the game). Built-in signaling works
  without setup. See geysermc.org/blog/preparing-for-nethernet.
- Geyser turns on Floodgate's login by itself when both are on the same
  server ("Auto-setting to Floodgate authentication" in `GeyserImpl`).
- Geyser 2.12 writes its config from code (no `config.yml` in the jar), so
  Crafty does not write one. A port other than Geyser's own goes into the
  start command as `-DgeyserUdpPort=N` right after `java`. GeyserMC made
  that system property for hosting panels, and it wins over `config.yml`.
  Setting the port back to the config's (or 19132) takes the flag out.
  Changing the command needs the Config permission. A start command that
  does not start Java is refused with a message to set the port in
  Geyser's `config.yml`.
- Port choice: from 19132 up, skipping every other server's Crafty port,
  a Bedrock server's `server-port` and `server-portv6`, and other servers'
  Geyser ports (from their command, their Geyser `config.yml`, or 19132).
- Jar ids, read from the jars (not by file name): Geyser is
  `Geyser-Spigot`, `Geyser-BungeeCord`, `geyser` (Velocity),
  `geyser-fabric`, `geyser_neoforge`; Floodgate is `floodgate`
  everywhere.
- On Fabric and NeoForge Geyser has a build for each Minecraft version, so
  an older server gets an older Geyser. Those older builds may be too old
  for current Bedrock clients (NetherNet came in build 1237).

### Tried here

- API, on the local Crafty: Paper 1.21.4 (Geyser, Floodgate, ViaVersion),
  Paper 26.3 (no ViaVersion), Fabric 1.21.4 (Geyser-Fabric, Fabric API,
  Floodgate-Fabric), running it again, port changes in and out of the
  command, port taken by another server, bad ports, Forge, Paper 1.12.2
  (no Geyser version).
- `dev/handoff-tools/test_bedrock.js`: all passed (desktop and phone).
- The servers were **not** started with Geyser: the cloud container may
  not run downloaded jars. The owner should try a real Paper and a real
  Fabric server with a Bedrock client.

### Left to do

1. Docker and docs: `docker/docker-compose.yml`, `README.md`,
   `docker/DOCKERHUB.md` and `docker/unraid.xml` publish 19132 for UDP
   only. Add 19132 for TCP (Geyser needs both now). Text only, no
   screenshots.
2. Unit tests for `app/classes/helpers/bedrock.py` (port choice,
   `command_with_port`, `_yaml_port`, `jar_id`, `needs_viaversion`,
   `setup` with fake installs). Pytest is still 396.
3. Maybe: a "Restart now" button after setup.

### Files (session 17)

New: `app/classes/helpers/bedrock.py`,
`app/classes/web/routes/api/servers/server/bedrock.py` (`POST
/api/v2/servers/<id>/bedrock` with `port`, and `platform`/`game_version`
like installs), `dev/handoff-tools/test_bedrock.js`. Changed:
`modrinth.py` (`download()` takes `sha256`), the Mods API handler (adds
`bedrock` to the list), `api_handlers.py`, `panel_handler.py`
(`MODS_TEXT`), `server_mods.html` (the card), `crafty-mods.css`,
`en_EN.json` (`serverMods.bedrock*`), `handoff.md`.

## Development setup (any machine)

Written for Linux, macOS and Windows, but so far only run on Linux (the
cloud containers): if a step fails on the owner's PC, fix it and update this
section. Commands are for a terminal in the repo root. On Windows use
`python` and `.venv\Scripts\activate`.

### Needs

- Python 3.10 or newer (upstream code uses `match`; 3.13 used so far), Git.
- Node.js 18 or newer (22 used so far), for the browser tests.
- Java 8 or newer on the PATH, for the fake Minecraft server in the tests.
- Docker Desktop, only for the session 6 Docker work.

### Python and the quick checks

```
python3 -m venv .venv
. .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt pytest black pylint
pytest -q tests                 # 396 pass
black --check app tests
node dev/command-data/test_complete.js   # command suggestions engine, no browser
```

`pylint` uses the repo's `.pylintrc`. Since session 12 the whole code base
is clean and GitHub fails the build otherwise: `pylint app tests main.py`
must print no messages (about 40 seconds).

### Run Crafty from the checkout

```
python main.py -d -i
```

- Serves `https://localhost:8443` with a self-signed certificate. `-d`
  skips the interactive prompt; `-i` ignores a stale `session.lock`. Stop
  it with Ctrl+C.
- The first start writes `app/config/default-creds.txt` with the `admin`
  password. Everything Crafty creates (`servers/`, `backups/`, `logs/`,
  `import/`, `temp/`, the database) is already in `.gitignore`; this was
  checked on a fresh run.
- On Linux it refuses to run as root.
- **Templates are cached:** restart Crafty after editing anything in
  `app/frontend/templates/`. CSS and JS changes only need a browser reload.

### Test data

With Crafty running on a fresh checkout (no servers yet), in the same venv:

```
python dev/handoff-tools/setup_testdata.py
```

It reads the admin password from `default-creds.txt` (`--password` to give
it), and makes:

- two servers, "Survival World" and "Creative Build", imported from a zip
  of the fake server. It logs "Starting minecraft server version 1.21.1"
  and "Done", answers `list`, `say`, `stop`, `save-off`, `save-on` and
  `save-all`, and prints an error for anything else. Server 2 has no
  `logs/` folder on purpose. Test data made before session 12 has the old
  fake server without the save commands: copy
  `dev/handoff-tools/fake_server/server.jar` into `servers/<server 1 id>/`
  (with the server stopped) or `test_world.js` fails its running checks.
- in server 1: `server.properties`, ban, op and whitelist files, a
  `logs/latest.log`, odd file names, 520 files in `many/`, save files for
  five players (`player_fixtures.py`: modern and 1.12-era formats, and one
  with no known name), and a small world with a Nether and an End
  (`world_fixtures.py`; run `python dev/handoff-tools/world_fixtures.py
  servers/<server 1 id>` to add it to older test data).
- one backup of server 1.
- a role "Moderators" (id 1 on a fresh Crafty; `crawl.js` opens it).
- user `tester` / `TesterPass123` with 2FA.

It writes `token`, `mfa.json` and `local.json` in `dev/handoff-tools/`
(gitignored). Run it once per fresh Crafty; to start over, stop Crafty and
delete `servers/`, `backups/`, `import/` and `app/config/db/`, or use a new
clone. `--crafty-dir` and `--url` point it at a Crafty somewhere else.

By default some player, item, chat and file names contain HTML
(`<img onerror>`) for the escaping checks; `--no-xss` uses plain names (for
screenshots). Windows does not allow `<` and `>` in file names, so there the
HTML file name is skipped and the checks in `test_files.js` that look for it
fail; that is expected.

### Browser tests

```
cd dev/handoff-tools
npm install
npx playwright install chromium
node test_config.js
```

Each prints `PASS` or `FAIL` lines, and most save screenshots in
`dev/handoff-tools/shots/` (gitignored). The warning about
`NODE_TLS_REJECT_UNAUTHORIZED` is expected (self-signed certificate).
Settings come from `local.json`; the environment variables `CRAFTY_URL`,
`CRAFTY_DIR`, `CRAFTY_TOKEN`, `S1`, `S2`, `B1` and `CHROME` override them
(see `local.js`).

| Script | Checks |
|---|---|
| `test_login.js` | Login page: 2FA, backup codes, cooldown, redirects |
| `test_server.js` | Start, stop, kill and the Terminal on a running server |
| `test_complete.js`, `test_complete_phone.js` | Command suggestions in the Terminal (desktop, phone) |
| `test_config.js` | Config tab and the server.properties editor |
| `test_players.js` | Players tab: lists, ban, op, whitelist |
| `test_player_details.js` | Player details window without item pictures (prints results to read) |
| `test_item_icons.js` | Item pictures: game-style inventory, tooltip, contents, ender chest, phone, offer and progress (needs pictures, see Session 10) |
| `test_player_running.js` | Player actions on a running server (prints results to read) |
| `test_backups.js` | Backups tab |
| `test_files.js` | Files tab: rename, upload, escaping, many files |
| `test_logs.js` | Logs tab |
| `test_audit.js` | Schedule and webhook switches, restore errors, editor saves |
| `test_restart_warned.js` | Restart with in-game warnings: dialog, countdown, Cancel, schedules, phone (about 2 minutes; leaves server 1 running) |
| `test_world.js` | World tab: download (stopped and running), reset of the End and the Nether, phone; writes the test world again at the end |
| `test_mods.js` | Mods tab: choose the server type, most downloaded, search, install LuckPerms from Modrinth, turn it off and on, remove it, refused requests, phone; needs the internet, deletes the `plugins` folder it made |
| `test_mod_updates.js` | Update notices on server 1: an old Chunky jar gives the dashboard badge (desktop and phone) and the Mods tab number, updating clears them, a turned off jar is not counted, the schedule form and list, the task run now (backup, then update) and again with nothing to do; needs the internet, puts `plugins/` back and deletes the backup it made |
| `test_bedrock.js` | Bedrock players card on the Mods tab: server 1 as Paper 1.21.4 gets Geyser, Floodgate and ViaVersion, the port goes into the start command and back out, server 2 is offered the next port and refused server 1's, Forge, phone; needs the internet, puts `plugins/` and the start commands back |
| `test_datapacks.js` | Mods tab's Data packs: opens on it for server 1, version, list, refused requests, install Terralith, off and on, older version and update, a pack folder, remove, phone; needs the internet, deletes the `datapacks` folder it made |
| `test_modpack.js` | Modpack tab: list, search, choose a version, refused requests, upload a `.mrpack`, phone, then builds a small Fabric pack and checks its files; needs the internet, deletes the server it made |
| `test_offsite.js` | Off-site storage page and a backup's off-site copy: folder place always; S3 too when `S3_ENDPOINT`, `S3_BUCKET`, `S3_KEY`, `S3_SECRET` are set (see Session 12) |
| `crawl.js` | Opens every panel page (desktop and phone), reports page errors; `node crawl.js [substring]` |
| `chk_metrics.js` | Metrics chart zoom |
| `shot.js`, `panel.js`, `shot_files.js`, `shot_metrics.js`, `shot_header.js` | Screenshots only |
| `readme_shots.js` | README screenshots (see Session 5) |

Known noise, not bugs: 424 responses on the console (Crafty could not fetch
its news feed, e.g. without internet), ServiceWorker certificate errors
(self-signed certificate), and in `crawl.js` errors from the Ko-fi, Patreon
and GitLab widgets on the Credits, Contribute and similar pages (upstream,
third-party sites).

Notes:

- Login cooldown: 3 failed logins in 3 minutes lock the account for 5
  minutes, so do not run `test_login.js` twice back to back. It uses one
  of the 6 2FA backup codes per run and remembers the next one in
  `backup_idx`; after 5 runs make a fresh Crafty and run the setup again.
- The other scripts log in with the API token as a cookie, so they never
  touch the cooldown.
- `test_complete.js`, `test_server.js` and `test_player_running.js` start
  server 1 and stop it again.
- `start.sh`, `start_before.sh`, `stop.sh` and `sync.sh` are for the cloud
  containers of sessions 1-10 (a `crafty` user, `/home/crafty/run`). They
  are not needed on a PC.
