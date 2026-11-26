// Bedrock players on the Mods tab: server 1 as Paper 1.21.4 gets Geyser,
// Floodgate and ViaVersion with one button; the card then says which port
// to open; another port goes into the start command and back out; server 2
// is offered the next free port and refused server 1's; Forge is told
// Geyser does not run there; phone width. Needs the internet
// (api.modrinth.com, cdn.modrinth.com, download.geysermc.org). Puts both
// servers' plugins folders and start commands back as they were at the end.
const L = require('./local');
const { chromium } = L;
const fs = require('fs');
const path = require('path');
const TOKEN = L.token();
const { S1, S2, BASE } = L;
const SHOTS = process.env.SHOTS || path.join(__dirname, 'shots');
const pluginsOf = (id) => path.join(L.RUN, 'servers', id, 'plugins');

(async () => {
  const had = { [S1]: fs.existsSync(pluginsOf(S1)), [S2]: fs.existsSync(pluginsOf(S2)) };
  const keep = { [S1]: had[S1] ? fs.readdirSync(pluginsOf(S1)) : [], [S2]: had[S2] ? fs.readdirSync(pluginsOf(S2)) : [] };
  const b = await chromium.launch(L.launchOptions);
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, ignoreHTTPSErrors: true });
  await ctx.addCookies([{ name: 'token', value: TOKEN, domain: L.HOST, path: '/', secure: true }]);
  // The Mods tab shows server 1 as Paper 1.21.4 and server 2 as Paper 26.3
  // (on the first page only: the test changes server 2 to Forge later)
  await ctx.addInitScript(([s1, s2]) => {
    const first = (key, value) => {
      if (localStorage.getItem(key) === null) localStorage.setItem(key, value);
    };
    try {
      first(`better-crafty-mods-${s1}`, JSON.stringify({ platform: 'paper', game_version: '1.21.4' }));
      first(`better-crafty-mods-${s2}`, JSON.stringify({ platform: 'paper', game_version: '26.3' }));
      first(`better-crafty-mods-kind-${s1}`, 'jar');
      first(`better-crafty-mods-kind-${s2}`, 'jar');
    } catch (e) { /* private window */ }
  }, [S1, S2]);
  const p = await ctx.newPage();
  const errors = [];
  p.on('pageerror', e => { if (!/ServiceWorker/.test(e.message)) errors.push('PAGEERROR ' + e.message); });
  p.on('console', m => { if (m.type() === 'error' && !/SSL|ServiceWorker|Failed to load resource/.test(m.text())) errors.push('CONSOLE ' + m.text()); });
  // 409: server 2 asks for server 1's port on purpose
  p.on('response', r => { if (r.status() >= 400 && r.status() !== 409 && !/announcements|service-worker|favicon/.test(r.url())) errors.push(`${r.status()} ${r.url().replace(BASE, '')}`); });
  const auth = { headers: { Authorization: 'Bearer ' + TOKEN } };
  const api = async (id, method, url, data) => {
    const res = await p.request.fetch(`${BASE}/api/v2/servers/${id}${url}`, { method, ...auth, data });
    let body = null;
    try { body = await res.json(); } catch (e) { /* not JSON */ }
    return { code: res.status(), body };
  };
  let failed = 0;
  const check = (ok, what) => { console.log((ok ? 'ok   ' : 'FAIL ') + what); if (!ok) failed++; };
  const command = async (id) => (await api(id, 'GET', '')).body.data.execution_command;
  const commands = { [S1]: await command(S1), [S2]: await command(S2) };
  const plugins = (id) => (fs.existsSync(pluginsOf(id)) ? fs.readdirSync(pluginsOf(id)) : []);
  const card = '#mods_bedrock';
  const openMods = async (id) => {
    await p.goto(`${BASE}/panel/server_detail?id=${id}&subpage=mods`);
    await p.waitForSelector(`${card}:not(.d-none) .mods-bedrock-title`, { timeout: 60000 });
  };

  // Not set up yet
  await openMods(S1);
  check(/Bedrock players/.test(await p.textContent(`${card} .mods-bedrock-title`)), 'the card is on the Mods tab');
  check(/phones, tablets, consoles/.test(await p.textContent(card)), 'it says what it is for');
  check(await p.inputValue('#mods_bedrock_port') === '19132', 'it offers port 19132');
  check(/Let Bedrock players join/.test(await p.textContent('.mods-bedrock-button')), 'the button says what it does');
  await p.locator(card).screenshot({ path: path.join(SHOTS, 'bedrock-card.png') });

  // One button
  await p.click('.mods-bedrock-button');
  await p.waitForSelector('#mods_status.alert-success', { timeout: 240000 });
  const done = await p.textContent('#mods_status');
  check(/Geyser-Spigot\.jar/.test(done) && /floodgate-spigot\.jar/.test(done) && /ViaVersion/.test(done), 'installs Geyser, Floodgate and ViaVersion: ' + done);
  const files = plugins(S1);
  check(files.includes('Geyser-Spigot.jar') && files.includes('floodgate-spigot.jar') && files.some(f => /^ViaVersion/.test(f)), 'the jars are in plugins/: ' + files.join(', '));
  await p.waitForSelector(`${card} .mods-bedrock-help`, { timeout: 30000 });
  const ready = await p.textContent(card);
  check(/can join this server on port 19132/.test(ready), 'the card says players can join on 19132');
  check(/TCP and UDP/.test(ready), 'and to open it for TCP and UDP');
  check(/Update Geyser and Floodgate/.test(await p.textContent('.mods-bedrock-button')), 'the button now updates');
  check(await p.locator('#mods_installed .mods-row', { hasText: 'Geyser' }).count() === 1, 'Geyser is in the installed list');
  check(await command(S1) === commands[S1], 'the start command is unchanged for 19132');
  await p.screenshot({ path: path.join(SHOTS, 'bedrock-ready.png'), fullPage: true });

  // Another port goes into the start command, and 19132 takes it out again
  await p.fill('#mods_bedrock_port', '19140');
  await p.click('.mods-bedrock-button');
  await p.waitForSelector('#mods_status.alert-success:has-text("19140")', { timeout: 120000 });
  check(/up to date/.test(await p.textContent('#mods_status')), 'nothing downloaded again');
  check((await command(S1)).includes('-DgeyserUdpPort=19140'), 'the start command gives Geyser 19140: ' + await command(S1));
  check(/port 19140/.test(await p.textContent(card)), 'the card shows 19140');
  await p.fill('#mods_bedrock_port', '19132');
  await p.click('.mods-bedrock-button');
  await p.waitForFunction(() => /port 19132/.test(document.querySelector('#mods_bedrock').textContent), null, { timeout: 120000 });
  check(await command(S1) === commands[S1], 'and 19132 takes it out again');

  // A refused port
  await p.fill('#mods_bedrock_port', '80');
  await p.click('.mods-bedrock-button');
  check(await p.evaluate(() => !document.querySelector('#mods_bedrock_port').checkValidity()), 'the page refuses port 80 before sending');

  // Server 2: the next free port, and server 1's is refused
  await openMods(S2);
  check(await p.inputValue('#mods_bedrock_port') === '19133', 'server 2 is offered 19133');
  await p.fill('#mods_bedrock_port', '19132');
  await p.click('.mods-bedrock-button');
  await p.waitForSelector('#mods_status.alert-danger', { timeout: 60000 });
  check(/19132 is used by/.test(await p.textContent('#mods_status')), 'server 1\'s port is refused: ' + await p.textContent('#mods_status'));
  check(plugins(S2).length === keep[S2].length, 'nothing was installed on server 2');

  // Forge
  const forge = (await api(S2, 'GET', '/modrinth?platform=forge&game_version=1.21.4')).body.data.bedrock;
  check(forge && forge.supported === false, 'Forge: not supported');
  await p.evaluate((s2) => localStorage.setItem(`better-crafty-mods-${s2}`, JSON.stringify({ platform: 'forge', game_version: '1.21.4' })), S2);
  await openMods(S2);
  check(/does not run on Forge/.test(await p.textContent(card)), 'the card says Geyser does not run on Forge');
  check(await p.locator('.mods-bedrock-button').count() === 0, 'with no button');

  // Phone width
  await p.setViewportSize({ width: 390, height: 844 });
  await openMods(S1);
  await p.waitForSelector(`${card} .mods-bedrock-help`, { timeout: 30000 });
  check(await p.isVisible('.mods-bedrock-button'), 'the button is on the phone page');
  const wide = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  check(wide <= 0, `no sideways scrolling at phone width (${wide})`);
  await p.locator(card).screenshot({ path: path.join(SHOTS, 'bedrock-phone.png') });

  // Put things back
  for (const id of [S1, S2]) {
    plugins(id).filter(f => !keep[id].includes(f)).forEach(f => fs.rmSync(path.join(pluginsOf(id), f), { recursive: true, force: true }));
    if (!had[id]) fs.rmSync(pluginsOf(id), { recursive: true, force: true });
    if (await command(id) !== commands[id]) await api(id, 'PATCH', '', { execution_command: commands[id] });
  }
  check(await command(S1) === commands[S1] && await command(S2) === commands[S2], 'start commands put back');

  check(errors.length === 0, 'no page errors' + (errors.length ? ': ' + errors.join(' | ') : ''));
  await b.close();
  console.log(failed ? `${failed} FAILED` : 'all passed');
  process.exit(failed ? 1 : 0);
})();
