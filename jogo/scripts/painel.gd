class_name Painel
extends Control
## O que fica por cima do mapa: recursos, tempo, minimapa, botões, cartinhas, balões e placar. Tudo vem pronto do motor.
signal comando(id: String)
signal sobre(q: String)
signal carta(i: int)
signal pediu(q: String)
signal no_mapa(p: Vector2, botao: int)
var bts := {}
var online := false   # com amigos: o menu não para o jogo, e a pausa vale para todos
var tit_menu: Label
var bt_parar: Button
var assina := {}
var esq := Estilo.coluna(6)
var topo := PanelContainer.new()
var baixo := Estilo.linha(4)
var guia := PanelContainer.new()
var soltos := Estilo.linha(6)
var cartas := PanelContainer.new()
var balao := PanelContainer.new()
var placar := PanelContainer.new()
var lista_placar: ScrollContainer
var ficha := PanelContainer.new()
var fim := PanelContainer.new()
var loja := PanelContainer.new()
var pausa := PanelContainer.new()
var avisos := Estilo.coluna(4)
var mapa := MiniMapa.new()
var voto := PanelContainer.new()
var flut := []
var mundo: Mundo
var rec := []
var tempo := Estilo.texto("", 23)
var sub := Estilo.texto("", 17, Estilo.FRACO)
var barras := Estilo.linha(8)
var xp: Array = []
var perfil: PanelContainer

func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT); mouse_filter = MOUSE_FILTER_IGNORE
	add_child(Estilo.prende(esq, Vector4(0, 0, 0, 0), Vector4(12, 12, 340, 400)))
	topo.add_theme_stylebox_override("panel", Estilo.placa("painel", 7)); add_child(topo); topo.set_anchors_and_offsets_preset(PRESET_CENTER_TOP); topo.grow_horizontal = GROW_DIRECTION_BOTH; topo.offset_top = 12; var c := Estilo.coluna(0); topo.add_child(c); var tl := Estilo.linha(12); tl.alignment = BoxContainer.ALIGNMENT_CENTER; tl.add_child(tempo); c.add_child(tl); c.add_child(barras); sub.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; c.add_child(sub)
	var h := Estilo.linha(8); add_child(h); h.set_anchors_and_offsets_preset(PRESET_TOP_RIGHT); h.grow_horizontal = GROW_DIRECTION_BEGIN; h.offset_top = 12; h.offset_right = -12
	for q in [["Placar", "placar"], ["Menu", "pausa"]]: var b := Estilo.botao(q[0], func(): pediu.emit(q[1]), "cinza", 19); b.custom_minimum_size.y = 44; b.focus_mode = FOCUS_NONE; h.add_child(b)
	mapa.clicou.connect(func(p, b): no_mapa.emit(p, b)); var pm := PanelContainer.new(); pm.add_theme_stylebox_override("panel", Estilo.placa("painel", 7)); pm.add_child(mapa); add_child(pm); pm.set_anchors_and_offsets_preset(PRESET_BOTTOM_LEFT); pm.grow_vertical = GROW_DIRECTION_BEGIN; pm.offset_left = 12; pm.offset_bottom = -12
	var col := Estilo.coluna(8); add_child(col); col.set_anchors_and_offsets_preset(PRESET_CENTER_BOTTOM); col.grow_horizontal = GROW_DIRECTION_BOTH; col.grow_vertical = GROW_DIRECTION_BEGIN; col.offset_bottom = -12; col.alignment = BoxContainer.ALIGNMENT_END; soltos.alignment = BoxContainer.ALIGNMENT_CENTER
	if Dados.pref.jogo == "pimpa":
		add_child(soltos)
		soltos.set_anchors_and_offsets_preset(PRESET_BOTTOM_LEFT)
		soltos.grow_vertical = GROW_DIRECTION_BEGIN
		soltos.offset_bottom = -128
		soltos.offset_left = 224
	else: col.add_child(soltos)
	baixo.alignment = BoxContainer.ALIGNMENT_CENTER; col.add_child(baixo)
	guia.visible = false
	guia.mouse_filter = MOUSE_FILTER_IGNORE
	guia.add_theme_stylebox_override("panel", Estilo.placa("vaga", 8))
	add_child(guia)
	guia.set_anchors_and_offsets_preset(PRESET_CENTER_TOP)
	guia.grow_horizontal = GROW_DIRECTION_BOTH
	guia.offset_top = 130
	add_child(avisos); avisos.set_anchors_and_offsets_preset(PRESET_BOTTOM_LEFT); avisos.grow_vertical = GROW_DIRECTION_BEGIN; avisos.offset_left = 16; avisos.offset_bottom = -290; avisos.alignment = BoxContainer.ALIGNMENT_END
	for p in [ficha, loja, cartas, voto, placar, pausa, fim]: p.visible = false; add_child(p); p.set_anchors_and_offsets_preset(PRESET_CENTER); p.grow_horizontal = GROW_DIRECTION_BOTH; p.grow_vertical = GROW_DIRECTION_BOTH
	voto.set_anchors_and_offsets_preset(PRESET_TOP_LEFT); voto.grow_horizontal = GROW_DIRECTION_END; voto.grow_vertical = GROW_DIRECTION_END; voto.position = Vector2(12, 112)   # ao lado, para não cobrir a base
	balao.visible = false; balao.mouse_filter = MOUSE_FILTER_IGNORE; balao.add_theme_stylebox_override("panel", Estilo.placa("painel", 14)); add_child(balao); ficha.set_anchors_and_offsets_preset(PRESET_BOTTOM_RIGHT); ficha.grow_horizontal = GROW_DIRECTION_BEGIN; ficha.grow_vertical = GROW_DIRECTION_BEGIN; ficha.offset_right = -12; ficha.offset_bottom = -12
	loja.grow_horizontal = GROW_DIRECTION_BEGIN; loja.grow_vertical = GROW_DIRECTION_END

func _mudou(k: String, v) -> bool:
	var h := hash(v); if assina.get(k) == h: return false
	assina[k] = h; return true

func _solto(c: Control, q: String) -> Control: c.mouse_filter = MOUSE_FILTER_STOP; c.mouse_entered.connect(func(): sobre.emit(q)); c.mouse_exited.connect(func(): sobre.emit("")); return c

func _bt(d: Dictionary, onde: Control, tam := Vector2(66, 72)) -> Comando:
	var b := Comando.new(tam); b.id = d.id; b.poe(d); b.clicou.connect(func(i): comando.emit(i)); _solto(b, "c:" + str(d.id)); onde.add_child(b); bts[d.id] = b; return b

static func icone(k: String, cor: String, tam := 26) -> TextureRect:
	var t := Estilo.foto(Comando.icone(Dados.pref.jogo, k)); t.modulate = Color("#e3e6eb") if cor == "#ffffff" else Color(cor).lightened(.18); t.custom_minimum_size = Vector2(tam, tam); t.texture_filter = TEXTURE_FILTER_NEAREST; return t

const RECURSO := {"ouro": ["moeda", "#d09010"], "madeira": ["lenha", "#5a8a2c"], "tropa": ["armas", "#4a78b0"], "wisps": ["wisp", "#2f9ac8"], "trabalho": ["martelo", "#2f9ac8"], "elfos": ["arvore", "#3a8a3a"], "mortos": ["chifres", "#b0402c"]}

func poe(d: Dictionary) -> void:
	# recursos: monta uma vez e depois só troca os números
	if rec.size() != d.rec.size():
		Estilo.limpar(esq); rec.clear(); var p := PanelContainer.new(); p.add_theme_stylebox_override("panel", Estilo.placa("painel", 7)); p.size_flags_horizontal = SIZE_SHRINK_BEGIN; esq.add_child(p); var c := Estilo.coluna(4); p.add_child(c); var h := Estilo.linha(14); c.add_child(h)
		for r in d.rec:
			var g := Estilo.linha(6); _solto(g, r[3]); var q: Array = RECURSO.get(r[0], ["moeda", "#d09010"]); g.add_child(icone(q[0], q[1])); var v := Estilo.coluna(-4); var a := Estilo.texto("", 23); var b := Estilo.texto("", 14, Estilo.FRACO); a.custom_minimum_size.x = 58; v.add_child(a); v.add_child(b); g.add_child(v); h.add_child(g); rec.append([a, b])
		if d.has("xp"):
			if perfil: perfil.queue_free()
			perfil = PanelContainer.new()
			perfil.add_theme_stylebox_override("panel",Estilo.placa("painel",7))
			add_child(Estilo.prende(perfil,Vector4(0,1,0,1),Vector4(12,-274,204,-206)))
			var ficha_xp := Estilo.coluna(3)
			perfil.add_child(ficha_xp)
			var classe: String = Dados.sala.classe
			for raca in Dados.lados("pimpa"):
				if raca.id != Dados.pref.raca: continue
				for item in raca.grupos[0].itens:
					if item.id == classe: ficha_xp.add_child(Estilo.texto(item.nome,19))

			var l := Estilo.linha(8); _solto(l, "d:nivel"); var n := Estilo.texto("", 16, Estilo.AZUL); var f := Barra.new(); f.cor = Color("#2f78b8"); f.custom_minimum_size = Vector2(80, 10); f.size_flags_vertical = SIZE_SHRINK_CENTER; l.add_child(n); l.add_child(Estilo.cresce(f, true, false)); ficha_xp.add_child(l); xp = [n, f]
		var mi := HFlowContainer.new(); mi.name = "minhas"; mi.mouse_filter = MOUSE_FILTER_IGNORE; mi.add_theme_constant_override("h_separation", 4); mi.add_theme_constant_override("v_separation", 4); mi.custom_minimum_size.x = 300; esq.add_child(mi)
	for i in rec.size(): rec[i][0].text = d.rec[i][1]; rec[i][1].text = d.rec[i][2]; rec[i][1].visible = d.rec[i][2] != ""
	if xp: xp[0].text = "Nível %d" % d.xp[0]; xp[1].v = d.xp[1]; xp[1].queue_redraw()
	tempo.text = d.tempo[0]; sub.text = d.tempo[1]; sub.visible = d.tempo[1] != ""
	if d.has("ba_topo") and _mudou("topo", d.ba_topo):   # as vidas dos castelos
		Estilo.limpar(barras)
		for q in d.ba_topo: var v := Estilo.coluna(0); v.add_child(Estilo.texto(q[0], 15, Estilo.FRACO)); var f := Barra.new(); f.cor = Color(q[2]); f.v = q[1]; f.custom_minimum_size = Vector2(210, 16); v.add_child(f); barras.add_child(_solto(v, q[3]))
	# botões
	var forma := []; for g in d.gr: forma.append([g.id, g.nome, g.bt.map(func(b): return b.id)])
	if _mudou("grupos", forma):
		Estilo.limpar(baixo)
		var total := 0
		for bloco in d.gr: total += bloco.bt.size()
		var linha: bool = Dados.pref.jogo == "pimpa" and total <= 23
		for g in d.gr:
			if g.bt.is_empty(): continue
			var p := PanelContainer.new(); p.add_theme_stylebox_override("panel", Estilo.placa("painel", 7)); p.size_flags_vertical = SIZE_SHRINK_END; baixo.add_child(p); var c := Estilo.coluna(4); p.add_child(c); var h := Estilo.linha(8); h.add_child(Estilo.texto(g.nome, 16, Estilo.AZUL)); var s := Estilo.texto("", 14, Estilo.FRACO); s.clip_text = true; s.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS; s.mouse_filter = MOUSE_FILTER_IGNORE; h.add_child(Estilo.cresce(s)); c.add_child(h); bts["sub:" + g.id] = s; var gr := GridContainer.new(); gr.columns = g.bt.size() if linha else int(g.get("col", ceili(g.bt.size() / 2.0))); gr.add_theme_constant_override("h_separation", 4); gr.add_theme_constant_override("v_separation", 4); c.add_child(gr)
			for b in g.bt: _bt(b, gr, Vector2(48 if linha else g.get("larg", 60), 84 if b.has("rotulo") else 62))
	for g in d.gr:
		if bts.has("sub:" + g.id) and is_instance_valid(bts["sub:" + g.id]): bts["sub:" + g.id].text = g.sub; bts["sub:" + g.id].tooltip_text = g.sub
		for b in g.bt: if bts.has(b.id): bts[b.id].poe(b)
	if _mudou("soltos", d.so.map(func(b): return b.id)):
		Estilo.limpar(soltos); for b in d.so: _bt(b, soltos, Vector2(58, 62))
	for b in d.so: bts[b.id].poe(b)
	if d.has("mi") and _mudou("minhas", d.mi):
		var m := esq.get_node("minhas"); Estilo.limpar(m)
		for q in d.mi:
			var b := PanelContainer.new(); b.add_theme_stylebox_override("panel", Estilo.placa("vaga", 6)); var h := Estilo.linha(3); h.add_child(icone(q[1], q[2], 22)); if q[3] > 1: h.add_child(Estilo.texto(str(int(q[3])), 15))
			b.add_child(h); m.add_child(_solto(b, q[0]))
	if _mudou("guia", d.get("gu")):
		guia.visible = d.get("gu") != null
		Estilo.limpar(guia)
		if guia.visible:
			var texto := _rico("[center]" + d.gu[0] + "[/center]", 18, 530)
			if d.gu[1]: texto.add_theme_color_override("default_color", Color("#ff8e80"))
			guia.add_child(texto)
			guia.reset_size()
	_cartas(d.get("ca")); _tabela(placar, d.get("pl")); _ficha(d.get("fi")); _loja(d.get("loja")); _balao(d.get("ba")); _fim(d.get("fim")); _voto(d.get("vo")); mapa.pontos = d.mm; mapa.queue_redraw()

func _cartas(q) -> void:
	cartas.visible = q != null; if q == null: assina.erase("cartas"); return
	if not _mudou("cartas", q): return
	Estilo.limpar(cartas); var c := Estilo.coluna(12); cartas.add_child(c); var h := Estilo.linha(); h.add_child(Estilo.cresce(Estilo.texto(q.t, 27))); if q.get("dp"): var b := Estilo.botao("Depois", func(): carta.emit(-1), "cinza", 18); b.focus_mode = FOCUS_NONE; h.add_child(b)
	c.add_child(h); var l := Estilo.linha(12); c.add_child(Estilo.cresce(l))
	for i in q.l.size():
		var k: Dictionary = q.l[i]; var b := Estilo.bloco("vaga"); b.focus_mode = FOCUS_NONE; b.custom_minimum_size = Vector2(236, 250); var v := Estilo.coluna(6); var f := ColorRect.new(); f.color = Color(k.cor); f.custom_minimum_size.y = 8; f.mouse_filter = MOUSE_FILTER_IGNORE; v.add_child(f); var ic := icone(k.ic, k.cor, 60); v.add_child(ic)
		for t in [[k.n, 23, Estilo.TINTA], [k.r, 16, Estilo.TINTA if k.cor == "#ffffff" else Color(k.cor).darkened(.45)], [k.x, 18, Estilo.TINTA]]: var x := Estilo.texto(t[0], t[1], t[2], true); x.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; v.add_child(x)
		Estilo.dentro(b, v, 14, 6); b.pressed.connect(func(): carta.emit(i)); l.add_child(b)

func _rico(s: String, tam := 18, larg := 330) -> RichTextLabel:
	var t := RichTextLabel.new(); t.bbcode_enabled = true; t.text = s; t.fit_content = true; t.scroll_active = false; t.custom_minimum_size.x = larg; t.mouse_filter = MOUSE_FILTER_IGNORE; for n in ["normal", "bold"]: t.add_theme_font_size_override(n + "_font_size", tam); t.add_theme_font_override(n + "_font", Estilo.fonte(500 if n == "normal" else 800))
	t.add_theme_color_override("default_color", Estilo.TINTA); return t

static func foto_item(k: String, tam: int) -> TextureRect:
	var t := Estilo.foto(Comando.imagem(k)); t.custom_minimum_size = Vector2(tam, tam); t.size_flags_vertical = SIZE_SHRINK_BEGIN; t.texture_filter = TEXTURE_FILTER_LINEAR_WITH_MIPMAPS; return t

## O cartão de um item: imagem, nome, raridade, preço, bônus, efeito e a frase dele. i = doItem() da ponte.
func _corpo_item(q: Array, i: Dictionary) -> VBoxContainer:
	var c := Estilo.coluna(5); c.custom_minimum_size.x = 350; var h := Estilo.linha(14); c.add_child(h); h.add_child(foto_item(i.img, 96)); var v := Estilo.coluna(1); h.add_child(Estilo.cresce(v)); var n := Estilo.linha(8); n.add_child(Estilo.cresce(Estilo.texto(q[0], 24))); if q[1]: n.add_child(Estilo.texto(q[1], 16, Estilo.FRACO))
	v.add_child(n); v.add_child(Estilo.texto(i.rar, 17, Color(i.cor)))
	if i.ouro: v.add_child(Estilo.texto(i.ouro, 19, Color("#ffd06d")))
	if i.madeira: v.add_child(Estilo.texto(i.madeira, 19, Color("#a8de81")))
	for l in q[3]: var r := Estilo.linha(8); r.add_child(Estilo.texto(l[1], 20, Color("#8fe39a"))); r.add_child(Estilo.texto(l[0], 19, Estilo.TINTA, false, 500)); c.add_child(r)
	if i.uso:
		var p := PanelContainer.new(); var s := StyleBoxFlat.new(); s.bg_color = Color("#272a33"); s.set_corner_radius_all(6); s.set_content_margin_all(9); p.add_theme_stylebox_override("panel", s); p.mouse_filter = MOUSE_FILTER_IGNORE; var u := Estilo.coluna(1); p.add_child(u); c.add_child(p)
		u.add_child(Estilo.texto("ATIVO" if i.ativo else "PASSIVO", 15, Color("#ffce3c" if i.ativo else "#8fc7ff"))); u.add_child(_rico(i.uso, 17, 320))
	if i.frase: c.add_child(Estilo.risco()); var f := Estilo.texto(i.frase, 17, Estilo.FRACO, true, 400); f.custom_minimum_size.x = 340; c.add_child(f)
	if q[4]: c.add_child(_rico(q[4], 16))
	return c

## [título, tecla, texto, [[nome, valor]], rodapé, veio do mapa, item]
func _corpo(q: Array) -> VBoxContainer:
	if q.size() > 6 and q[6]: return _corpo_item(q, q[6])
	var c := Estilo.coluna(4); var h := Estilo.linha(10); h.add_child(Estilo.cresce(Estilo.texto(q[0], 21))); if q[1]: h.add_child(Estilo.texto(q[1], 16, Estilo.FRACO))
	c.add_child(h); if q[2]: c.add_child(_rico(q[2]))
	for l in q[3]: var r := Estilo.linha(10); r.add_child(Estilo.cresce(Estilo.texto(l[0], 17, Estilo.FRACO))); r.add_child(Estilo.texto(l[1] if l.size() > 1 else "", 17)); c.add_child(r)
	if q[4]: c.add_child(_rico(q[4], 16))
	return c

func _balao(q) -> void:
	if pausa.visible or placar.visible or fim.visible: q = null
	balao.visible = q != null; if q == null: assina.erase("balao"); return
	if _mudou("balao", q):
		Estilo.limpar(balao); balao.add_child(_corpo(q)); var s := Estilo.placa("painel", 12)
		if q[6]: s.border_color = Color(q[6].cor); s.set_border_width_all(2)
		balao.add_theme_stylebox_override("panel", s); balao.reset_size()
	_segue()

func _segue() -> void:
	if not balao.visible: return
	var m := get_local_mouse_position(); var t := balao.size; balao.position = Vector2(clampf(m.x + 22, 8, size.x - t.x - 8), clampf(m.y - t.y - 16 if m.y > size.y * .5 else m.y + 26, 8, size.y - t.y - 8))

func _grade_tabela(q: Dictionary, cabecalho := true) -> VBoxContainer:
	var v := Estilo.coluna(3); var n: int = q.cab.size(); var ls: Array = [{"c": q.cab, "cab": 1}] if cabecalho else []; ls.append_array(q.l); var larg_cores := 76.0; for l in q.l: for k in l.c: if k is Array: larg_cores = maxf(larg_cores, k.size() * 19.0)
	for l in ls:
		if n == 3 and l.get("time") and v.get_child_count():
			var espaco := Control.new(); espaco.custom_minimum_size.y = 4; v.add_child(espaco)
		var h := Estilo.linha(12); var k := ColorRect.new(); k.custom_minimum_size = Vector2(12, 22); k.color = Color(l.cor) if l.has("cor") else Color(0, 0, 0, 0); k.size_flags_vertical = SIZE_SHRINK_CENTER; h.add_child(k)
		for i in n:
			if i < l.c.size() and l.c[i] is Array: h.add_child(_cores(l.c[i], larg_cores)); continue
			var x := Estilo.texto(str(l.c[i]) if i < l.c.size() else "", 20 if l.get("time") else 18, Estilo.FRACO if l.has("cab") or l.get("fora", 0) else Estilo.AZUL if l.get("eu", 0) else Estilo.TINTA); x.custom_minimum_size.x = larg_cores if q.l.size() and q.l[0].c[i] is Array else 210 if i == 0 else 130 if i == 1 and n > 4 else maxf(76, Estilo.fonte().get_string_size(str(q.cab[i]), 0, -1, 18).x + 8) if i > 1 or n > 4 else 190.0
			if n == 3:
				x.custom_minimum_size.x = [220, 245, 100][i]
				x.clip_text = true; x.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
				if l.get("time"): x.add_theme_color_override("font_color", Estilo.AZUL if not l.get("fora", 0) else Estilo.FRACO)
			if i > 1 or n > 4 and i > 0: x.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
			h.add_child(x)
		v.add_child(h)
	return v

## As cartinhas de alguém no placar: só a cor de cada uma, da primeira à última.
func _cores(l: Array, larg: float) -> HBoxContainer:
	var h := Estilo.linha(4); h.custom_minimum_size.x = larg; h.alignment = BoxContainer.ALIGNMENT_END; h.size_flags_vertical = SIZE_SHRINK_CENTER
	for c in l: var k := Panel.new(); var s := StyleBoxFlat.new(); s.bg_color = Color(c); s.border_color = Color("#eceef1"); s.set_border_width_all(2); k.add_theme_stylebox_override("panel", s); k.custom_minimum_size = Vector2(15, 21); k.mouse_filter = MOUSE_FILTER_IGNORE; h.add_child(k)
	return h

## Divide a lista perto da metade sem separar o título do time dos jogadores.
func _colunas_placar(q: Dictionary) -> Array:
	var linhas: Array = q.l
	if q.cab.size() != 3 or linhas.size() < 14: return [linhas]
	var meio := floori(linhas.size() / 2.0)
	if linhas[0].get("time"):
		var corte := 0
		for i in range(1, linhas.size()):
			if linhas[i].get("time") and (not corte or absi(i - meio) < absi(corte - meio)): corte = i
		if not corte: return [linhas]
		meio = corte
	return [linhas.slice(0, meio), linhas.slice(meio)]

func _preenche_lista(lista: ScrollContainer, q: Dictionary, altura: float) -> void:
	var pos := lista.scroll_vertical
	Estilo.limpar(lista)
	lista.mouse_force_pass_scroll_events = false
	lista.get_v_scroll_bar().custom_minimum_size.x = 20
	var colunas := Estilo.linha(24)
	lista.add_child(colunas)
	for linhas in _colunas_placar(q):
		if colunas.get_child_count(): colunas.add_child(VSeparator.new())
		colunas.add_child(_grade_tabela({"cab": q.cab, "l": linhas}, q.cab.size() != 3))
	var dimensoes := colunas.get_combined_minimum_size()
	var largura := minf(dimensoes.x + (24 if dimensoes.y > altura else 0), 1480)
	lista.custom_minimum_size = Vector2(largura, minf(altura, dimensoes.y + (22 if dimensoes.x > largura else 0)))
	lista.set_deferred("scroll_vertical", pos)

func _titulos_placar(q: Dictionary) -> HBoxContainer:
	var h := Estilo.linha(24)
	for linhas in _colunas_placar(q):
		if h.get_child_count(): h.add_child(VSeparator.new())
		h.add_child(_grade_tabela({"cab": q.cab, "l": []}))
	return h

func _tabela(p: PanelContainer, q) -> void:
	p.visible = q != null
	if q == null:
		if lista_placar: lista_placar.scroll_vertical = 0
		return
	if not _mudou("placar", q): return
	# O botão e a rolagem sobrevivem às atualizações de pontuação.
	if not p.get_child_count():
		var corpo := Estilo.coluna(8); p.add_child(corpo)
		var topo := Estilo.linha(); corpo.add_child(topo)
		topo.add_child(Estilo.cresce(Estilo.texto("Placar", 27)))
		var fechar := Estilo.botao("Fechar", func(): pediu.emit("fechar_placar"), "cinza", 19)
		fechar.custom_minimum_size = Vector2(122, 46); fechar.focus_mode = FOCUS_NONE; topo.add_child(fechar)
		if q.cab.size() == 3: corpo.add_child(_titulos_placar(q))
		lista_placar = ScrollContainer.new()
		corpo.add_child(lista_placar)
	_preenche_lista(lista_placar, q, 650)
	p.reset_size()

## A ficha de uma construção escolhida: {t, x, l, bt}
func _ficha(q) -> void:
	ficha.visible = q != null; if q == null: assina.erase("ficha"); return
	if _mudou("ficha", [q.t, q.x, q.l, q.bt.map(func(b): return b.id)]):
		Estilo.limpar(ficha); var c := _corpo([q.t, q.get("k", ""), q.x, q.l, q.get("r", ""), 0, q.get("item")]); ficha.add_child(c)
		if q.bt.size(): var g := GridContainer.new(); g.columns = mini(q.bt.size(), int(q.get("col", 0)) if q.get("col") else 5); g.add_theme_constant_override("h_separation", 4); g.add_theme_constant_override("v_separation", 4); c.add_child(g); for b in q.bt: _bt(b, g, Vector2(q.get("larg", 80), 76))
		ficha.reset_size()
	for b in q.bt: bts[b.id].poe(b)

## A loja de qualquer jogo que tenha itens: {t, x, abas: [{id, n, ic, on}], bt}
func _loja(q) -> void:
	loja.visible = q != null; if q == null: assina.erase("loja"); return
	if _mudou("loja", [q.t, q.x, q.bt.map(func(b): return b.id)]):
		Estilo.limpar(loja); var c := _corpo([q.t, "", q.x, [], ""]); loja.add_child(c); var h := Estilo.linha(4); c.add_child(h)
		for a in q.abas: var b := Estilo.bloco("sel" if a.on else "vaga"); b.focus_mode = FOCUS_NONE; b.custom_minimum_size = Vector2(0, 56); Estilo.dentro(b, foto_item(a.img, 46), 4, 4); b.pressed.connect(func(): comando.emit(a.id)); _solto(b, "c:" + str(a.id)); h.add_child(Estilo.cresce(b))
		var g := GridContainer.new(); g.columns = 5; g.add_theme_constant_override("h_separation", 4); g.add_theme_constant_override("v_separation", 4); c.add_child(g)
		for b in q.bt: _bt(b, g, Vector2(78, 98))
		loja.reset_size(); loja.set_anchors_and_offsets_preset(PRESET_TOP_RIGHT); loja.offset_right = -12; loja.offset_left = -12; loja.offset_top = 68; loja.offset_bottom = 68   # cresce para a esquerda e para baixo
	for b in q.bt: bts[b.id].poe(b)

func _fim(q) -> void:
	fim.visible = q != null; if q == null or not _mudou("fim", q): return
	Estilo.limpar(fim); var c := Estilo.coluna(12); fim.add_child(c); var t := Estilo.texto(q.t, 44); t.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; c.add_child(t); if q.x: var x := Estilo.texto(q.x, 20, Estilo.FRACO, true); x.custom_minimum_size.x = 560; x.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; c.add_child(x)
	if q.tab.cab.size() == 3: c.add_child(_titulos_placar(q.tab))
	var lista := ScrollContainer.new(); c.add_child(lista); _preenche_lista(lista, q.tab, 504)
	var h := Estilo.linha(); h.alignment = BoxContainer.ALIGNMENT_CENTER; c.add_child(h)
	for b in [["Voltar para a sala", "sair", "verde"]] if online else [["Jogar de novo", "de_novo", "verde"], ["Voltar para a sala", "sair", "cinza"]]: h.add_child(Estilo.botao(b[0], func(): pediu.emit(b[1]), b[2], 22))
	if q.get("ver"): h.add_child(Estilo.botao("Assistir ao resto", func(): pediu.emit("ver"), "cinza", 22))

## A votação do Castle Wars: {falta, castelo: [...], torres: [...]}
func _voto(q) -> void:
	voto.visible = q != null; if q == null: return
	if _mudou("voto", [q.c, q.t]):
		Estilo.limpar(voto)
		if q.get("espera", false):
			var aviso := Estilo.linha(18); voto.add_child(aviso)
			aviso.add_child(Estilo.texto("Aguardando o voto do outro time", 21))
			bts["voto_s"] = Estilo.texto("", 21, Estilo.AZUL); aviso.add_child(bts["voto_s"])
			voto.reset_size()
		else: _opcoes_voto(q)
	bts["voto_s"].text = "%d s" % int(q.falta)

func _opcoes_voto(q) -> void:
	var c := Estilo.coluna(8); voto.add_child(c); var h := Estilo.linha(); h.add_child(Estilo.cresce(Estilo.texto("Votação do time", 25))); var s := Estilo.texto("", 25, Estilo.AZUL); h.add_child(s); c.add_child(h); bts["voto_s"] = s
	var l := Estilo.linha(10); c.add_child(l)
	for g in [["Castelo: vale para o time", q.c, "castelo"], ["Torres e muralha", q.t, "torres"]]:
		var k := Estilo.coluna(6); l.add_child(k); k.add_child(Estilo.texto(g[0], 17, Estilo.FRACO))
		for o in g[1]:
			var b := Estilo.bloco("vaga", "sel"); b.focus_mode = FOCUS_NONE; b.set_pressed_no_signal(o.meu == 1); b.custom_minimum_size = Vector2(292, 100); b.tooltip_text = o.d; var v := Estilo.linha(6); var f := Estilo.foto(Dados.mini([o.mod, 3])); f.custom_minimum_size.x = 74; v.add_child(f); var d := Estilo.coluna(0); d.alignment = BoxContainer.ALIGNMENT_CENTER; v.add_child(Estilo.cresce(d))
			for t in [[o.n, 18, Estilo.TINTA], [o.b, 16, Estilo.AZUL], [o.v, 14, Estilo.MEL]]: var x := Estilo.texto(t[0], t[1], t[2]); x.clip_text = true; x.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS; d.add_child(x)
			Estilo.dentro(b, v, 6, 2); b.pressed.connect(func(): comando.emit("voto:%s:%s" % [g[2], o.r])); k.add_child(b)
	voto.reset_size()


func menu(liga: bool, titulo := "Jogo pausado") -> void:
	pausa.visible = liga; if not liga: return
	balao.visible = false
	if bt_parar: bt_parar.visible = titulo == "Menu"
	if pausa.get_child_count(): tit_menu.text = titulo; return
	var c := Estilo.coluna(10); pausa.add_child(c); var t := Estilo.texto(titulo, 36); tit_menu = t; t.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; c.add_child(t)
	for b in [["Continuar", "pausa", "verde"], ["Som: desligado" if Dados.pref.mudo or Dados.pref.volume == 0 else "Som: ligado", "som", "cinza"], ["Pausar para todos", "parar", "cinza"] if online else ["Recomeçar", "de_novo", "cinza"], ["Sair da partida", "sair", "verm"]]:
		var x := Estilo.botao(b[0], func(): pediu.emit(b[1]), b[2], 23); x.custom_minimum_size.x = 330; x.focus_mode = FOCUS_NONE; c.add_child(x); if b[1] == "som": bts["som"] = x
		if b[1] == "parar": bt_parar = x
	if bt_parar: bt_parar.visible = titulo == "Menu"
	c.add_child(_rico("Mouse na borda, setas ou botão do meio: mover o mapa\nRoda do mouse: aproximar\nTab: placar · Esc: este menu · F11: tela cheia", 17))

func avisa(t: String, tipo := "") -> void:
	var p := PanelContainer.new(); p.add_theme_stylebox_override("panel", Estilo.placa("vaga", 8)); p.mouse_filter = MOUSE_FILTER_IGNORE; p.size_flags_horizontal = SIZE_SHRINK_BEGIN; var l := Estilo.texto(t, 18, Color("#ff8e80") if tipo in ["ruim", "mau", "perigo"] else Color("#98eeb1") if tipo == "bom" else Estilo.TINTA, true); l.custom_minimum_size.x = minf(400, Estilo.fonte().get_string_size(t, 0, -1, 18).x + 6); p.add_child(l); avisos.add_child(p)
	if avisos.get_child_count() > 5: avisos.get_child(0).free()
	var w := p.create_tween(); w.tween_interval(5.0); w.tween_property(p, "modulate:a", 0.0, .6); w.tween_callback(p.queue_free)

func sobe(x: float, z: float, t: String, cor: String, y: float) -> void:
	if flut.size() < 60: flut.append([Vector3(x, y + mundo.altura(x, z), z), t, Color(cor), 0.0])

func _process(d: float) -> void:
	_segue(); if flut.size(): queue_redraw()
	for i in range(flut.size() - 1, -1, -1): flut[i][3] += d; if flut[i][3] > 1.1: flut.remove_at(i); queue_redraw()

func _draw() -> void:
	for f in flut:
		var p := mundo.cam.unproject_position(f[0] + Vector3.UP * f[3] * 1.4); var c: Color = f[2]; c.a = 1.0 - maxf(0, f[3] - .7) / .4; var t := Estilo.fonte(); var w := t.get_string_size(f[1], 0, -1, 21).x; draw_string_outline(t, p - Vector2(w / 2, 0), f[1], 0, -1, 21, 6, Color(.1, .06, .02, c.a * .85)); draw_string(t, p - Vector2(w / 2, 0), f[1], 0, -1, 21, c)

class Barra extends Control:
	var v := 0.0
	var cor := Color.GREEN
	func _draw() -> void: draw_rect(Rect2(Vector2.ZERO, size), Color("#e2e4e7")); draw_rect(Rect2(2, 2, size.x - 4, size.y - 4), Color("#464952")); draw_rect(Rect2(2, 2, (size.x - 4) * clampf(v, 0, 1), size.y - 4), cor); draw_rect(Rect2(2, 2, (size.x - 4) * clampf(v, 0, 1), (size.y - 4) * .4), cor.lightened(.22))

class MiniMapa extends Control:
	signal clicou(p: Vector2, botao: int)
	var fundo: Texture2D
	var nevoa: Texture2D
	var area := Rect2(0, 0, 1, 1)
	var pontos := []
	var visao := PackedVector2Array()
	func poe(m: Dictionary) -> void:
		area = Rect2(m.mini[0], m.mini[1], m.mini[2] - m.mini[0], m.mini[3] - m.mini[1]); var g: Dictionary = m.chao; var im := Image.create(int(g.w), int(g.h), false, Image.FORMAT_RGB8); var b := String(g.t).to_ascii_buffer()
		for y in int(g.h): for x in int(g.w): im.set_pixel(x, y, Color(m.tons[b[y * int(g.w) + x] - 48][1]))
		var r := Rect2i(roundi((area.position.x - g.x) / g.cel), roundi((area.position.y - g.z) / g.cel), roundi(area.size.x / g.cel), roundi(area.size.y / g.cel)).intersection(Rect2i(0, 0, int(g.w), int(g.h))); fundo = ImageTexture.create_from_image(im.get_region(r)); var k := minf(218 / area.size.x, 168 / area.size.y)
		custom_minimum_size = (area.size * k).round(); clip_contents = true; mouse_default_cursor_shape = CURSOR_POINTING_HAND; texture_filter = TEXTURE_FILTER_NEAREST
	func _gui_input(e: InputEvent) -> void:
		var b := 0
		if e is InputEventMouseButton and e.pressed and e.button_index in [1, 2]: b = e.button_index
		elif e is InputEventMouseMotion and e.button_mask & 1: b = 1
		if b: clicou.emit(area.position + e.position / size * area.size, b); accept_event()
	func _p(x: float, z: float) -> Vector2: return (Vector2(x, z) - area.position) / area.size * size
	func _draw() -> void:
		draw_texture_rect(fundo, Rect2(Vector2.ZERO, size), false); if nevoa: draw_texture_rect(nevoa, Rect2(Vector2.ZERO, size), false)
		for q in pontos:   # x, z, tamanho, cor, forma (0 redondo, 1 quadrado, 2 e 3 losango), borda
			var p := _p(q[0], q[1]); var r: float = q[2] / 2.0; var c := Color(q[3])
			if q[4] == 0: draw_rect(Rect2(p - Vector2(r, r) * .85, Vector2(r, r) * 1.7), c)
			elif q[4] == 1: draw_rect(Rect2(p - Vector2(r + 1.5, r + 1.5), Vector2(r + 1.5, r + 1.5) * 2), Color(q[5]) if q[5] else Color(.1, .07, .03)); draw_rect(Rect2(p - Vector2(r, r), Vector2(r, r) * 2), c)
			else: draw_colored_polygon(PackedVector2Array([p + Vector2(0, -r - 1), p + Vector2(r + 1, 0), p + Vector2(0, r + 1), p + Vector2(-r - 1, 0)]), c)
		if visao.size() == 4:
			var v := PackedVector2Array(); for q in [0, 1, 2, 3, 0]: v.append(_p(visao[q].x, visao[q].y))
			draw_polyline(v, Color.WHITE, 2)
