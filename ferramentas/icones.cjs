// Junta os desenhos dos botões das partidas em jogo/dados/icones.json: node ferramentas/icones.cjs <pasta site do Struplay>
const fs = require('fs'), path = require('path'), S = process.argv[2], vm = require('vm');
const c = vm.createContext({ window: {} }); vm.runInContext(fs.readFileSync(path.join(S, 'comum/icones.js'), 'utf8') + ';globalThis.IC = typeof Icones !== "undefined" ? Icones : window.Icones', c); const comum = { ...c.IC };
const tira = (f, ini, fim) => { const t = fs.readFileSync(path.join(S, f), 'utf8'), a = t.indexOf(ini); return t.slice(a, t.indexOf(fim, a)); };
vm.runInContext(tira('pimp-my-peon/jogo.js', 'const I = {', '\n// t:') + ';globalThis.PI = I', c); vm.runInContext('globalThis.Icones = IC;' + tira('troll-and-elves/jogo.js', 'const IC = {', '\nconst icone').replace('const IC', 'globalThis.EL'), c);
fs.writeFileSync(path.join(__dirname, '../jogo/dados/icones.json'), JSON.stringify({ pimpa: { ...c.PI }, comum, elfos: { ...c.EL } })); console.log(Object.keys(c.PI).length, Object.keys(comum).join(' '), Object.keys(c.EL).length);
