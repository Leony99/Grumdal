class_name TelaSala
extends Control
## A sala: aqui se escolhe o jogo, a raça e os times, e se vê quem está em cada lugar. "Começar" abre a partida.
signal ir(tela: String)
const LETRAS := "ABCDEFGHJKMNPQRSTUVWXYZ23456789"
const MAX := 16
const PRONTOS := ["pimpa", "castelo"]   # jogos que já abrem a partida
var S: Dictionary = Dados.sala
var palco := Palco.new()
var lado := Estilo.coluna(10)      # as opções da partida e os lugares
var rol: ScrollContainer
var conta := Estilo.texto("", 21, Estilo.FRACO)
var aviso := Estilo.texto("", 18, Estilo.FRACO, true)
var centro := PanelContainer.new() # raça e classe, ou o mapa
var frases := {}
var comeca: Button
var jogo: Dictionary

func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT); palco.set_anchors_and_offsets_preset(PRESET_FULL_RECT); add_child(palco)
	if S.codigo == "": for i in 6: S.codigo += LETRAS[randi() % LETRAS.length()]
	_topo(); add_child(centro); _jogadores(); _jogos()

func _topo() -> void:
	var h := Estilo.linha(14); add_child(Estilo.prende(h, Vector4(0, 0, 1, 0), Vector4(24, 20, -24, 88))); h.add_child(Estilo.botao("Voltar", func(): ir.emit("menu"))); h.add_child(Estilo.texto("  Sala " + S.codigo, 44, Estilo.CLARO)); var cp := Estilo.botao("Copiar código", Callable(), "cinza", 21); h.add_child(cp)
	cp.pressed.connect(func(): DisplayServer.clipboard_set(S.codigo); cp.get_meta("letra").text = "Copiado!"; await get_tree().create_timer(1.5).timeout; if is_instance_valid(cp): cp.get_meta("letra").text = "Copiar código")
	h.add_child(Estilo.cresce(Control.new())); (h.get_child(-1) as Control).mouse_filter = MOUSE_FILTER_IGNORE; h.add_child(Estilo.botao("Enciclopédia", func(): ir.emit("enciclopedia")))

func _jogos() -> void:
	var p := PanelContainer.new(); add_child(Estilo.prende(p, Vector4(0, 0, 0, 1), Vector4(24, 108, 440, -24))); var c := Estilo.coluna(12); p.add_child(c); c.add_child(Estilo.texto("Escolha o jogo", 30)); var g := ButtonGroup.new()
	for j in Dados.JOGOS:
		var b := Estilo.bloco("vaga", "sel"); b.button_group = g; b.tooltip_text = j.nome; b.pressed.connect(_jogo.bind(j)); var d := Estilo.coluna(4); var im := Estilo.foto(load("res://interface/capa_%s.webp" % j.id), true); im.clip_contents = true; d.add_child(Estilo.cresce(im)); d.add_child(Estilo.texto(" " + j.nome, 27)); var f := Estilo.texto(j.frase, 18, Estilo.MEL, true); var mf := MarginContainer.new(); mf.mouse_filter = MOUSE_FILTER_IGNORE; mf.add_theme_constant_override("margin_left", 6); mf.add_child(f); mf.visible = false; d.add_child(mf); frases[j.id] = mf; Estilo.dentro(b, d, 12, 2); b.size_flags_vertical = SIZE_EXPAND_FILL; b.size_flags_stretch_ratio = 1.0; b.toggled.connect(func(l: bool): mf.visible = l; b.size_flags_stretch_ratio = 1.42 if l else 1.0); c.add_child(b)
		if j.id == Dados.pref.jogo: b.button_pressed = true; _jogo(j)

func _jogadores() -> void:
	var p := PanelContainer.new(); add_child(Estilo.prende(p, Vector4(1, 0, 1, 1), Vector4(-464, 108, -24, -24))); var c := Estilo.coluna(10); p.add_child(c); var h := Estilo.linha(); h.add_child(Estilo.cresce(Estilo.texto("Jogadores", 30))); h.add_child(conta); c.add_child(h); rol = Estilo.rolagem(lado); c.add_child(Estilo.cresce(rol)); c.add_child(aviso)
	comeca = Estilo.botao("Começar", func(): ir.emit("partida"), "verde", 32); comeca.custom_minimum_size.y = 80; c.add_child(comeca)

func _jogo(j: Dictionary) -> void:
	jogo = j; Dados.pref.jogo = j.id; Dados.guardar(); rol.scroll_vertical = 0; _tudo()

func _tudo() -> void:
	_centro(); _lado(); _modelo()

## ---- quem está em cada lugar ----
## Um grupo por time: {nome, cor, n (lugares)}. No cada um por si, um grupo só, sem nome.
func _grupos() -> Array:
	var q: Dictionary = S[jogo.id]
	match jogo.id:
		"castelo": return [{"nome": "Time azul", "cor": "#2563eb", "n": q.n}, {"nome": "Time vermelho", "cor": "#d42a1f", "n": q.n}]
		"elfos": return [{"nome": "Elfos", "cor": "#1f9d3a", "n": q.elfos}, {"nome": "Trolls", "cor": "#d8342c", "n": q.trolls}]
	if not q.times: return [{"nome": "", "cor": "", "n": q.n}]
	var l := []
	for i in q.equipes.size(): l.append({"nome": "Time %d" % (i + 1), "cor": Dados.CORES[i], "n": q.equipes[i]})
	return l

func _meu() -> int: return 0 if jogo.id == "pimpa" and not S.pimpa.times else int(S[jogo.id].meu)

func _entrar(i: int) -> void:
	S[jogo.id].meu = i; _lado(); _modelo()

func _lado() -> void:
	Estilo.limpar(lado); var q: Dictionary = S[jogo.id]; var gs := _grupos(); var total := 0
	for g in gs: total += int(g.n)
	conta.text = "%d lugares" % total
	if jogo.id == "pimpa":
		lado.add_child(_escolha([[false, "Cada um por si"], [true, "Times"]], q.times, func(v): q.times = v; _lado()))
		if q.times:
			var h := Estilo.linha(8); lado.add_child(h); var cria := _botao("Criar time", func(): q.equipes.append(mini(q.equipes[0], MAX - total)); _lado(), "Mais um time na partida"); h.add_child(Estilo.cresce(cria)); h.add_child(Estilo.cresce(_botao("Sortear", _sortear, "Põe cada pessoa num time sorteado")))
			if total >= MAX: Estilo.desliga(cria)
		else: lado.add_child(_linha("Quantos jogam", _passo(q.n, 2, MAX, func(v): q.n = v; _lado())))
	elif jogo.id == "castelo": lado.add_child(_escolha([[1, "1 x 1"], [2, "2 x 2"], [3, "3 x 3"]], q.n, func(v): q.n = v; _lado()))
	for i in gs.size(): _time(gs, i, total)
	lado.add_child(Estilo.risco()); lado.add_child(_linha("Computador completa", _escolha([[true, "Sim"], [false, "Não"]], S.bots, func(v): S.bots = v; _lado())))
	lado.add_child(Estilo.texto("Força do computador", 20)); lado.add_child(_escolha([[0, "Manso"], [1, "Normal"], [2, "Bravo"]], S.dif, func(v): S.dif = v; _lado()))
	var vale: bool = S.bots and jogo.id in PRONTOS; aviso.text = "Falta adversário: deixe o computador completar." if jogo.id in PRONTOS else "A partida deste jogo ainda está sendo feita."; aviso.visible = not vale; comeca.disabled = not vale; comeca.modulate.a = 1.0 if vale else .55

func _time(gs: Array, i: int, total: int) -> void:
	var g: Dictionary = gs[i]; var q: Dictionary = S[jogo.id]; var eu := i == _meu(); var c := Estilo.coluna(5)
	if g.nome:
		var h := Estilo.linha(10); var cor := ColorRect.new(); cor.color = Color(g.cor); cor.custom_minimum_size = Vector2(12, 34); cor.size_flags_vertical = SIZE_SHRINK_CENTER; h.add_child(cor); h.add_child(Estilo.cresce(Estilo.texto(g.nome, 23)))
		var piso := 1
		if jogo.id == "pimpa":
			h.add_child(_passo(g.n, piso, g.n + MAX - total, func(v): q.equipes[i] = v; _lado()))
			if gs.size() > 2: var x := _botao("×", func(): q.equipes.remove_at(i); q.meu = maxi(0, q.meu - 1) if q.meu >= i and q.meu > 0 else q.meu; _lado(), "Tirar o " + g.nome); x.custom_minimum_size.x = 48; h.add_child(x)
		elif jogo.id == "elfos":
			if i == 0: h.add_child(_passo(g.n, piso, _mapa()[3], func(v): q.elfos = v; _lado()))
			else: h.add_child(_passo(g.n, piso, 2, func(v): q.trolls = v; _lado()))
		c.add_child(h)
	for k in int(g.n):
		var meu := eu and k == 0
		if meu:
			var p := PanelContainer.new(); p.add_theme_stylebox_override("panel", Estilo.placa("vs", 8)); p.custom_minimum_size.y = 52; var h := Estilo.linha(10); p.add_child(h); var f := Estilo.foto(Dados.rosto(["elfo", "troll"][i] if jogo.id == "elfos" else Dados.pref.raca)); f.custom_minimum_size = Vector2(38, 36); h.add_child(f); h.add_child(Estilo.cresce(Estilo.texto(Dados.pref.nome if Dados.pref.nome else "Peão", 21))); h.add_child(Estilo.texto("você ", 18, Estilo.FRACO)); c.add_child(p)
		else:
			var b := Estilo.bloco("vaga"); b.custom_minimum_size.y = 46; var h := Estilo.linha(8); h.add_child(Estilo.cresce(Estilo.texto("Computador" if S.bots else "Lugar livre", 19, Estilo.FRACO))); Estilo.dentro(b, h, 12, 0); c.add_child(b)
			if g.nome and not eu: h.add_child(Estilo.texto("Entrar", 18, Estilo.AZUL)); b.tooltip_text = "Entrar: " + g.nome; b.pressed.connect(_entrar.bind(i))
			else: b.disabled = true; b.add_theme_stylebox_override("disabled", Estilo.placa("vaga")); b.mouse_default_cursor_shape = CURSOR_ARROW
	lado.add_child(c)

func _sortear() -> void:
	var n: int = S.pimpa.equipes.size(); S.pimpa.meu = (int(S.pimpa.meu) + randi_range(1, n - 1)) % n; _lado()

## ---- peças ----
func _botao(s: String, acao: Callable, dica := "") -> Button:
	var b := Estilo.botao(s, acao, "cinza", 19 if s.length() > 1 else 30); b.custom_minimum_size.y = 50; b.tooltip_text = dica; return b

func _escolha(l: Array, atual, acao: Callable) -> HBoxContainer:
	var h := Estilo.linha(6); var g := ButtonGroup.new()
	for o in l: var b := Estilo.botao(o[1], Callable(), "cinza", 19, "sel"); b.custom_minimum_size = Vector2(66, 50); b.button_group = g; b.set_pressed_no_signal(o[0] == atual); b.pressed.connect(func(): acao.call(o[0])); h.add_child(Estilo.cresce(b))
	return h

func _passo(v: int, de: int, ate: int, acao: Callable) -> HBoxContainer:
	var h := Estilo.linha(4)
	for d in [-1, 1]:
		var b := _botao("−" if d < 0 else "+", func(): acao.call(v + d), "Menos um lugar" if d < 0 else "Mais um lugar"); b.custom_minimum_size.x = 48
		if v + d < de or v + d > ate: Estilo.desliga(b)
		h.add_child(b)
		if d < 0: var n := Estilo.texto(str(v), 23); n.custom_minimum_size.x = 34; n.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; h.add_child(n)
	return h

func _linha(s: String, c: Control) -> HBoxContainer:
	var h := Estilo.linha(10); h.add_child(Estilo.cresce(Estilo.texto(s, 20))); h.add_child(c); return h

## ---- embaixo, no meio: raça e classe, ou o mapa ----
func _mapa() -> Array:
	for m in Dados.MAPAS: if m[0] == S.elfos.mapa: return m
	return Dados.MAPAS[0]

func _centro() -> void:
	Estilo.limpar(centro); var c := Estilo.coluna(8); centro.add_child(c); var alto := 290 if jogo.id == "pimpa" else 172
	Estilo.prende(centro, Vector4(0, 1, 1, 1), Vector4(456, -alto - 24, -480, -24)); palco.livre = Rect2(.29, .13, .41, .83 - (alto + 24) / 900.0); var g := ButtonGroup.new(); var l := Estilo.linha(6)
	if jogo.id == "elfos":
		var m := _mapa(); c.add_child(_titulo("Mapa", "%s, para até %d Elfos" % [m[2], m[3]])); c.add_child(Estilo.cresce(l))
		for o in Dados.MAPAS: var b := Estilo.botao(o[1], func(): S.elfos.mapa = o[0]; S.elfos.elfos = o[4]; _centro(); _lado(), "vaga", 18, "sel"); b.button_group = g; b.custom_minimum_size.x = 60; b.set_pressed_no_signal(o[0] == m[0]); (b.get_meta("letra") as Label).autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; b.tooltip_text = "%s, para até %d Elfos" % [o[2], o[3]]; l.add_child(Estilo.cresce(b))
		return
	var r := Dados.raca(Dados.pref.raca); c.add_child(_titulo(r.nome, r.frase)); c.add_child(Estilo.cresce(l))
	for o in Dados.racas: var b := Estilo.bloco("vaga", "sel"); b.button_group = g; b.tooltip_text = o.nome; b.set_pressed_no_signal(o.id == r.id); b.pressed.connect(func(): Dados.pref.raca = o.id; Dados.guardar(); _tudo()); Estilo.dentro(b, Estilo.foto(Dados.rosto(o.id)), 8, 4); l.add_child(Estilo.cresce(b))
	if jogo.id != "pimpa": return
	var ks: Array = []; var k := {}
	for o in Dados.lados("pimpa"): if o.id == r.id: ks = o.grupos[0].itens
	for i in ks: if i.id == S.classe: k = i
	c.add_child(_titulo(k.nome, k.texto)); var l2 := Estilo.linha(6); c.add_child(Estilo.cresce(l2)); var g2 := ButtonGroup.new()
	for i in ks: var b := Estilo.bloco("vaga", "sel"); b.button_group = g2; b.tooltip_text = i.nome; b.set_pressed_no_signal(i.id == S.classe); b.pressed.connect(func(): S.classe = i.id; _centro(); _modelo()); Estilo.dentro(b, Estilo.foto(Dados.mini(i.mods[1])), 6, 2); l2.add_child(Estilo.cresce(b))

func _titulo(a: String, b: String) -> HBoxContainer:
	var h := Estilo.linha(14); h.add_child(Estilo.texto(a, 27)); var f := Estilo.texto(b, 18, Estilo.FRACO); f.clip_text = true; f.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS; f.tooltip_text = b; f.mouse_filter = MOUSE_FILTER_STOP; f.size_flags_vertical = SIZE_FILL; h.add_child(Estilo.cresce(f, true, false)); return h

func _modelo() -> void:
	var m := "ent" if _meu() == 0 else "brigao"; var vermelho := false
	if jogo.id == "pimpa": m = "pm_%s_%s_2" % [Dados.pref.raca, S.classe]
	elif jogo.id == "castelo": m = Dados.ROSTOS[Dados.pref.raca][0]; vermelho = _meu() == 1
	palco.mostrar("res://blocos/%s.blo" % m, "parado", 0, false, vermelho)
