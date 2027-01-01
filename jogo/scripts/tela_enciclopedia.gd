class_name TelaEnciclopedia
extends Control
## Enciclopédia: na beirada, a Base (as raças) e, embaixo, um menu por jogo; depois a lista, o modelo no meio e a ficha à direita.
signal ir(tela: String)
const MODOS := [["parado", "Parado"], ["anda", "Andando"], ["golpe", "Atacando"]]
var palco := Palco.new()
var lista := Estilo.coluna(6)
var rol: ScrollContainer
var ficha := Estilo.coluna(8)
var rf: ScrollContainer
var barra := Estilo.coluna(8)
var tit := Estilo.texto("", 38)
var frase := Estilo.texto("", 19, Estilo.FRACO, true)
var aba := "unidades"
var raca: Dictionary
var item: Dictionary
var nivel := 1
var modo := "parado"
var vermelho := false
var abas := {}
var botoes := {}
var jogo := "base"
var menu := Estilo.coluna(5)
const MENUS := [["base", "Base"], ["pimpa", "Pimp My Peon"], ["castelo", "Castle Wars"], ["elfos", "Troll and Elves"]]

func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT); palco.set_anchors_and_offsets_preset(PRESET_FULL_RECT); palco.livre = Rect2(.40, .05, .335, .70); add_child(palco)
	var e := Estilo.coluna(8); add_child(Estilo.prende(e, Vector4(0, 0, 0, 1), Vector4(20, 20, 214, -20))); e.add_child(Estilo.botao("Voltar", func(): ir.emit("menu"), "bot", 21)); (e.get_child(0) as Control).custom_minimum_size.y = 58; e.add_child(Estilo.cresce(Estilo.rolagem(menu)))
	var pl := PanelContainer.new(); add_child(Estilo.prende(pl, Vector4(0, 0, 0, 1), Vector4(226, 20, 630, -20))); var l := Estilo.coluna(8); pl.add_child(l); l.add_child(tit); l.add_child(frase); var ab := Estilo.linha(8); l.add_child(ab); var ga := ButtonGroup.new()
	for k in [["unidades", "Unidades"], ["construcoes", "Construções"], ["itens", "Itens"]]: var b := Estilo.botao(k[1], func(): aba = k[0]; _listar(); _primeiro(), "cinza", 21, "sel"); b.button_group = ga; b.custom_minimum_size.y = 58; abas[k[0]] = b; ab.add_child(Estilo.cresce(b))
	rol = Estilo.rolagem(lista); l.add_child(Estilo.cresce(rol))
	var pf := PanelContainer.new(); rf = Estilo.rolagem(ficha); pf.add_child(rf); pf.custom_minimum_size.x = 396; add_child(Estilo.prende(pf, Vector4(1, 0, 1, 0), Vector4(-416, 20, -20, 20)))
	var dica := Estilo.texto("Arraste para girar, role para aproximar", 18, Estilo.CLARO); dica.add_theme_color_override("font_outline_color", Color("#15171c")); dica.add_theme_constant_override("outline_size", 8); dica.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; barra.add_child(dica)
	barra.alignment = BoxContainer.ALIGNMENT_END; add_child(Estilo.prende(barra, Vector4(0, 1, 1, 1), Vector4(646, -280, -436, -20))); _time(); abrir(Dados.pref.raca)

func _time() -> void:
	var p := PanelContainer.new(); p.add_theme_stylebox_override("panel", Estilo.placa("painel", 16)); add_child(Estilo.prende(p, Vector4(1, 1, 1, 1), Vector4(-416, -112, -20, -20))); var h := Estilo.linha(12); p.add_child(h); h.add_child(Estilo.cresce(Estilo.texto("Cor do time", 22))); var g := ButtonGroup.new()
	for c in [[false, "bot", "Time azul"], [true, "verm", "Time vermelho"]]:
		var b := Estilo.bloco(c[1], c[1]); b.button_group = g; b.button_pressed = c[0] == vermelho; b.tooltip_text = c[2]; b.custom_minimum_size = Vector2(60, 50); b.size_flags_vertical = SIZE_SHRINK_CENTER; b.pressed.connect(func(): vermelho = c[0]; _palco(true)); var m := ReferenceRect.new(); m.editor_only = false; m.border_color = Color("#ffc438"); m.border_width = 5; m.set_anchors_and_offsets_preset(PRESET_FULL_RECT); m.offset_left = -5; m.offset_top = -5; m.offset_right = 5; m.offset_bottom = 5; m.mouse_filter = MOUSE_FILTER_IGNORE; m.visible = b.button_pressed; b.toggled.connect(func(l: bool): m.visible = l); b.add_child(m); h.add_child(b)

func abrir(id: String, qual := "", de := "base") -> void:
	jogo = de; var l := Dados.lados(de); raca = l[0]
	for r in l: if r.id == id: raca = r
	if de == "base": Dados.pref.raca = raca.id; Dados.guardar()
	var tem_itens: bool = raca.grupos.any(func(g): return g.tipo == "itens"); abas.itens.visible = tem_itens; if aba == "itens" and not tem_itens: aba = "unidades"
	_menu(); abas[aba].button_pressed = true; tit.text = raca.nome; frase.text = raca.frase; _listar()
	if qual == "": _primeiro()
	else: _procurar(qual)

## Base e um menu por jogo: o aberto mostra as raças ou os lados.
func _menu() -> void:
	Estilo.limpar(menu); var g := ButtonGroup.new()
	for m in MENUS:
		var aberto: bool = m[0] == jogo; var b := Estilo.bloco("bot" if aberto else "cinza"); b.custom_minimum_size.y = 52; b.tooltip_text = "As raças que os jogos usam" if m[0] == "base" else "Tudo o que existe no " + m[1]; var h := Estilo.linha(6); var cor := Estilo.AZUL if aberto else Estilo.TINTA; h.add_child(Estilo.cresce(Estilo.texto(m[1], 19, cor))); h.add_child(Estilo.texto("▾" if aberto else "▸", 19, cor)); Estilo.dentro(b, h, 12, 4); b.pressed.connect(func(): if jogo != m[0]: abrir(raca.id, "", m[0])); menu.add_child(b)
		if not aberto: continue
		for r in Dados.lados(jogo):
			var q := Estilo.bloco("painel", "sel"); q.button_group = g; q.set_pressed_no_signal(r.id == raca.id); q.tooltip_text = r.nome; q.pressed.connect(abrir.bind(r.id, "", jogo)); var c := Estilo.linha(8); var f := Estilo.foto(Dados.rosto(r.rosto if r.has("rosto") else r.id)); f.custom_minimum_size.x = 44; c.add_child(f); c.add_child(Estilo.cresce(Estilo.texto(r.nome, 18))); Estilo.dentro(q, c, 8, 6); q.custom_minimum_size.y = 40; q.size_flags_vertical = SIZE_EXPAND_FILL if Dados.lados(jogo).size() > 4 else SIZE_FILL; if Dados.lados(jogo).size() <= 4: q.custom_minimum_size.y = 72
			menu.add_child(q)

func _procurar(id: String) -> void:
	for g in raca.grupos:
		for i in g.itens:
			if i.id == id: aba = g.tipo; abas[aba].button_pressed = true; _listar(); _mostrar(i); return

func _primeiro() -> void:
	for g in raca.grupos:
		if g.tipo == aba: _mostrar(g.itens[0], g.itens[0].mods.size() if aba == "unidades" else 1); return

func _listar() -> void:
	Estilo.limpar(lista); rol.scroll_vertical = 0; var bg := ButtonGroup.new()
	for g in raca.grupos:
		if g.tipo != aba: continue
		lista.add_child(Estilo.texto(g.nome, 21, Estilo.AZUL)); var q := GridContainer.new(); q.columns = 4; q.add_theme_constant_override("h_separation", 6); q.add_theme_constant_override("v_separation", 6); lista.add_child(q)
		for i in g.itens: q.add_child(_quadro(i, bg))

func _quadro(i: Dictionary, bg: ButtonGroup) -> Button:
	var b := Estilo.bloco("vaga", "vs"); b.button_group = bg; b.custom_minimum_size = Vector2(86, 122); b.tooltip_text = i.nome; b.set_meta("id", i.id); b.pressed.connect(func(): _mostrar(i, i.mods.size() if g_uni() else 1)); var c := Estilo.coluna(0); c.add_child(Estilo.cresce(_icone(i, 44) if i.has("ic") else Estilo.foto(Dados.mini(i.mods[-1], true))))
	var tam := 14
	while tam > 11 and Array(i.nome.split(" ")).any(func(w): return Estilo.fonte().get_string_size(w, HORIZONTAL_ALIGNMENT_LEFT, -1, tam).x > 74): tam -= 1
	var n := Estilo.texto(i.nome, tam, Estilo.TINTA, true); n.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; n.vertical_alignment = VERTICAL_ALIGNMENT_CENTER; n.custom_minimum_size.y = 34; n.max_lines_visible = 2; n.add_theme_constant_override("line_spacing", -3); c.add_child(n); Estilo.dentro(b, c, 5, 0); return b

## Item de jogo não tem modelo: aparece pelo ícone, e o palco mostra a loja que o vende.
func _icone(i: Dictionary, tam: int) -> TextureRect:
	var t := Estilo.foto(Comando.icone(jogo, i.ic)); t.modulate = Color(i.cor).lightened(.18); t.custom_minimum_size = Vector2(tam, tam); t.texture_filter = TEXTURE_FILTER_NEAREST; return t

func _mostrar(i: Dictionary, nv := 1) -> void:
	var mesmo: bool = item == i; item = i; nivel = nv
	for b in lista.find_children("*", "Button", true, false): if b.has_meta("id") and b.get_meta("id") == i.id: b.set_pressed_no_signal(true)
	_palco(mesmo); _barra(); _ficha()

func g_uni() -> bool: return aba == "unidades"

func _palco(mantem: bool) -> void:
	var m: Array = item.mods[nivel - 1]; palco.mostrar("res://blocos/%s.blo" % m[0], modo if g_uni() else "parado", int(m[1]), mantem, vermelho)

## Embaixo do modelo: o movimento da tropa e os visuais (níveis da construção, equipamento do peão).
func _barra() -> void:
	for c in barra.get_children(): if c is HBoxContainer: barra.remove_child(c); c.queue_free()
	if g_uni():
		var h := Estilo.linha(10); h.alignment = BoxContainer.ALIGNMENT_CENTER; barra.add_child(h); var g := ButtonGroup.new(); var um: bool = item.mods.size() == 1
		for m in MODOS: var b := Estilo.botao(m[1], func(): modo = m[0]; _palco(true), "painel", 24 if um else 19, "sel"); b.button_group = g; b.button_pressed = m[0] == modo; b.custom_minimum_size = Vector2(160, 74 if um else 54); h.add_child(b)
	if item.mods.size() > 1:
		var h := Estilo.linha(10); h.alignment = BoxContainer.ALIGNMENT_CENTER; barra.add_child(h); var g := ButtonGroup.new()
		for n in range(1, item.mods.size() + 1):
			var b := Estilo.bloco("painel", "sel"); b.button_group = g; b.button_pressed = n == nivel; b.tooltip_text = _visual(n); b.custom_minimum_size = Vector2(104, 138 if n == nivel else 118); b.size_flags_vertical = SIZE_SHRINK_END; b.pressed.connect(func(): _mostrar(item, n))
			var c := Estilo.coluna(0); c.add_child(Estilo.cresce(Estilo.foto(Dados.mini(item.mods[n - 1])))); var t := Estilo.texto(item.rotulo[n - 1] if item.has("rotulo") else Dados.romano(n), 15 if item.has("rotulo") else 24); t.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; c.add_child(t); Estilo.dentro(b, c, 6, 6); h.add_child(b)

func _visual(n: int) -> String:
	if not item.has("rotulo"): return "Nível " + Dados.romano(n)
	var r: String = item.rotulo[n - 1]; return r if not r[0].is_valid_int() else ("Nível " if r.is_valid_int() else "Níveis ") + r

func _ficha() -> void:
	Estilo.limpar(ficha); rf.scroll_vertical = 0; var i := item; if i.has("ic"): ficha.add_child(_icone(i, 88))
	ficha.add_child(Estilo.texto(i.nome + (" " + Dados.romano(nivel) if i.mods.size() > 1 and not i.has("rotulo") else ""), 34, Estilo.TINTA, true))
	if i.papel: ficha.add_child(Estilo.texto(i.papel, 21, Estilo.AZUL, true))
	if i.has("veio"): var p := PanelContainer.new(); p.add_theme_stylebox_override("panel", Estilo.placa("vs", 12)); p.add_child(Estilo.texto(i.veio, 18, Estilo.MEL, true)); ficha.add_child(p)
	if i.texto: ficha.add_child(Estilo.texto(i.texto, 20, Estilo.TINTA, true, 500))
	if i.has("rotulo"): ficha.add_child(Estilo.texto(_visual(nivel), 21, Estilo.AZUL))
	for d in i.dados[nivel - 1]:
		if d[1] == "": ficha.add_child(Estilo.texto(d[0], 21, Estilo.AZUL)); continue
		if d[1].length() > 46: ficha.add_child(Estilo.texto(d[0], 21, Estilo.AZUL)); ficha.add_child(Estilo.texto(d[1], 18, Estilo.TINTA, true, 500)); continue
		var h := Estilo.linha(14); var a := Estilo.texto(d[0], 20, Estilo.FRACO); a.size_flags_vertical = SIZE_FILL; a.vertical_alignment = VERTICAL_ALIGNMENT_TOP; h.add_child(a); var b := Estilo.texto(d[1], 20, Estilo.TINTA, true); b.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT; h.add_child(Estilo.cresce(b, true, false)); ficha.add_child(h); ficha.add_child(Estilo.risco())
	if i.has("magia"): ficha.add_child(Estilo.texto(i.magia.nome, 24, Estilo.AZUL, true)); ficha.add_child(Estilo.texto(i.magia.texto, 20, Estilo.TINTA, true, 500))
	_ajusta.call_deferred()

## A ficha tem o tamanho do texto; se não couber na tela, rola.
func _ajusta() -> void:
	await get_tree().process_frame
	if not is_inside_tree(): return
	var p := rf.get_parent() as Control; rf.custom_minimum_size.y = minf(ficha.get_combined_minimum_size().y, size.y - 200); p.size = Vector2(396, 0)
