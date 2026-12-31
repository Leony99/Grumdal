// Formato das mensagens do servidor para a tela. Roda no servidor (empacotar) e no navegador (abrir, aplicar).
// Pacote: [u32 tamanho do JSON][JSON: acontecimentos, projéteis, jogadores][11 bytes por peão]
(g => {
  const POR_PEAO = 11, r2 = v => Math.round(v * 100) / 100, VOLTA = Math.PI * 2;
  const FX = ['grito', 'pedra', 'fumaca', 'bencao'], UP = ['arma', 'elmo', 'escudo', 'costas', 'luvas', 'comida', 'torre', 'fogueira', 'mina'], TAL = ['raca', 'poder', 'critico', 'roubo', 'super', 'classe'];
  const PEDE_JOGADORES = new Set(['compra', 'talento', 'nivel', 'super', 'poder', 'queda', 'fora', 'fim', 'bau', 'pegou', 'oferta', 'carta', 'mobs', 'chefe', 'chefeMorto']);

  /* ---- servidor ---- */
  const jogador = p => [Math.round(p.ouro), Math.round(p.madeira), +p.vivo, p.mortes, r2(p.xp), p.nivel, p.pontos, UP.map(k => p.up[k]), TAL.map(k => p.tal[k]), r2(p.cdPoder), r2(p.cdSuper), p.lugar,
    p.predios.map(b => b.vivo ? Math.max(1, Math.ceil(b.hp)) : 0), FX.reduce((a, k, i) => a | (p.fx[k] > 0) << i, 0), [r2(p.enc.x), r2(p.enc.z)], +!!p.bot, Object.entries(p.cartas).filter(c => c[1]), p.ofertas];
  const bau = b => [b.id, r2(b.x), r2(b.z), b.o, b.m, +!!b.raro, r2(b.progresso || 0), +!!b.disputa];
  function acontecimento(e) {
    const o = {};
    for (const k in e) { const v = e[k];
      if (v === null || v === undefined || v === false) continue;
      if (k === 'p' || k === 'de') o[k] = v.i; else if (k === 'u') o.u = v.p.i; else if (k === 'b') o.b = v.tipo ? [v.p.i, v.p.predios.indexOf(v)] : bau(v);
      else o[k] = typeof v === 'number' ? r2(v) : v === true ? 1 : v; }
    return o;
  }
  function empacotar(J, passos, completo) {
    const c = { h: passos, t: r2(J.t), e: J.ev.map(acontecimento) }, novos = [];
    for (const f of J.voo) if (!f.foi) { f.foi = true; const a = f.v || { x: f.ax, z: f.az }; novos.push([f.t, r2(f.x), r2(f.z), r2(a.x), r2(a.z), r2(f.k), f.dur]); }
    if (novos.length) c.v = novos; if (J.ruina) c.r = 1;
    if (completo || J.ev.some(e => PEDE_JOGADORES.has(e.t))) { c.j = J.js.map(jogador); c.b = J.baus.map(bau); c.w = [r2(J.selva.nv), J.chefao.nv]; }
    if (!c.b && J.baus.some(b => b.raro)) c.b = J.baus.map(bau);
    for (const u of J.un) if (u.p.chefe) (c.auras ||= {})[u.id & 65535] = u.raridade;
    const txt = new TextEncoder().encode(JSON.stringify(c)), buf = new ArrayBuffer(4 + txt.length + J.un.length * POR_PEAO), d = new DataView(buf);
    d.setUint32(0, txt.length); new Uint8Array(buf, 4, txt.length).set(txt); let o = 4 + txt.length;
    for (const u of J.un) {
      d.setUint16(o, u.id & 65535); d.setUint8(o + 2, u.p.i); d.setInt16(o + 3, Math.round(u.x * 200)); d.setInt16(o + 5, Math.round(u.z * 200));
      d.setUint8(o + 7, Math.round(((u.rot % VOLTA) + VOLTA) % VOLTA / VOLTA * 255)); d.setUint8(o + 8, Math.max(u.morto ? 0 : 1, Math.min(255, Math.round(u.hp / u.max * 255))));
      d.setUint8(o + 9, (u.super && 1) | (u.extra && 2) | (u.anda && 4) | (u.morto && 8) | (u.alvo && 16) | (u.golpe && 32) | (u.fogo > 0 && 64) | (u.atord > 0 && 128)); d.setUint8(o + 10, Math.max(0, Math.min(255, Math.round(u.cd * 100)))); o += POR_PEAO;
    }
    return buf;
  }

  /* ---- navegador ---- */
  function abrir(buf) {
    const d = new DataView(buf), n = d.getUint32(0), c = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))); c.un = [];
    for (let o = 4 + n; o + POR_PEAO <= buf.byteLength; o += POR_PEAO) c.un.push([d.getUint16(o), d.getUint8(o + 2), d.getInt16(o + 3) / 200, d.getInt16(o + 5) / 200, d.getUint8(o + 7) / 255 * VOLTA, d.getUint8(o + 8) / 255, d.getUint8(o + 9), d.getUint8(o + 10) / 100]);
    return c;
  }
  // põe o pacote dentro da partida J, que foi montada com a mesma semente do servidor (o mapa sai igual)
  function aplicar(J, c, primeiro) {
    J.t = c.t; J.ruina = !!c.r; J.mapa = J.mapa || new Map();
    if (c.j) {
      c.j.forEach((v, i) => { const p = J.js[i]; [p.ouro, p.madeira] = v; p.vivo = !!v[2]; p.mortes = v[3]; p.xp = v[4]; p.nivel = v[5]; p.pontos = v[6]; UP.forEach((k, a) => p.up[k] = v[7][a]); TAL.forEach((k, a) => p.tal[k] = v[8][a]);
        p.cdPoder = v[9]; p.cdSuper = v[10]; p.lugar = v[11]; FX.forEach((k, a) => p.fx[k] = v[13] >> a & 1); p.enc = { x: v[14][0], z: v[14][1] }; p.bot = !!v[15]; for (const k in p.cartas) p.cartas[k] = 0; for (const [k, n] of v[16]) p.cartas[k] = n; p.ofertas = v[17]; });
      // Só recalcula depois de receber os talentos e cartas de todos os aliados.
      J.bases.forEach(p => { const v = c.j[p.i]; J.recalc(p); p.predios.forEach((b, a) => { b.hp = v[12][a]; b.vivo = b.hp > 0; }); });
      J.forca(J.selva, c.w[0]); J.forca(J.chefao, c.w[1]);

    }
    const mapa = new Map();
    J.un = c.un.map(([id, dono, x, z, rot, hp, bits, cd]) => {
      const p = J.times[dono]; let u = J.mapa.get(id);
      if (!u) { const s = p.tam || (bits & 1 ? 1.75 : 1); u = { id, p, x, z, rot, hp: 0, s, r: .64 * p.R.raio * s, super: !!(bits & 1), extra: !!(bits & 2), at: Math.random() * 6, nasc: primeiro ? 0 : .35, flash: 0, morto: 0, ordem: null }; }
      if (p.chefe) u.raridade = c.auras[id];
      const max = p.chefe ? J.vidaSelvagem(u) : p.st.vida * (u.super ? p.st.sVida : 1); if (u.hp && hp * max < u.hp - 1) u.flash = 1;
      u.px = u.x; u.pz = u.z; u.x = x; u.z = z; u.quer = rot; u.max = max; u.hp = hp * max; u.anda = bits & 4 ? 1 : 0; if (bits & 8) { u.morto = u.morto || (primeiro ? 2 : .001); u.hp = 0; } else u.morto = 0;
      u.alvo = bits & 16 ? true : null; u.golpe = bits & 32 ? 1 : 0; u.fogo = bits & 64 ? 1 : 0; u.atord = bits & 128 ? 1 : 0; u.cd = cd; mapa.set(id, u); return u;
    });
    if (c.b) J.baus = c.b.map(v => Object.assign(J.baus.find(b => b.id === v[0]) || {}, {
      id: v[0], x: v[1], z: v[2], o: v[3], m: v[4], raro: v[5], progresso: v[6], disputa: v[7]
    }));
    J.mapa = mapa;
    for (const [t, x, z, ax, az, k, dur] of c.v || []) J.voo.push({ t, x, z, ax, az, v: { x: ax, z: az }, k, dur });
    for (const e of c.e) {
      const o = { ...e }; if ('p' in e) o.p = J.times[e.p]; o.de = 'de' in e ? J.times[e.de] : null; if ('u' in e) o.u = { p: J.times[e.u] };
      if (e.b) o.b = e.b.length === 2 ? J.js[e.b[0]].predios[e.b[1]] : { id: e.b[0], x: e.b[1], z: e.b[2], o: e.b[3], m: e.b[4], raro: e.b[5] };
      if (e.t === 'golpe' && e.pr) for (const p of J.bases) for (const b of p.predios) if (Math.hypot(b.x - e.x, b.z - e.z) < .1) b.flash = 1;
      if (e.t === 'fim') J.fim = o.p; J.ev.push(o);
    }
  }
  // o que anda sozinho na tela entre um pacote e outro
  function enfeitar(J, dt) {
    for (const u of J.un) { u.cd -= dt; u.flash = Math.max(0, u.flash - dt * 6); u.nasc = Math.max(0, u.nasc - dt); if (u.morto) u.morto += dt; let q = u.quer - u.rot; q = Math.atan2(Math.sin(q), Math.cos(q)); u.rot += q * Math.min(1, dt * 14); }
    for (const p of J.js) { p.cdPoder = Math.max(0, p.cdPoder - dt); p.cdSuper = Math.max(0, p.cdSuper - dt); if (p.base === p) for (const b of p.predios) b.flash = Math.max(0, (b.flash || 0) - dt * 6); }
    for (const f of J.voo) f.k += dt / f.dur; J.voo = J.voo.filter(f => f.k < 1);
  }
  const Protocolo = { empacotar, abrir, aplicar, enfeitar };
  if (typeof module !== 'undefined') module.exports = Protocolo; else g.Protocolo = Protocolo;
})(typeof window !== 'undefined' ? window : globalThis);
