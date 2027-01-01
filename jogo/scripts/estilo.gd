class_name Estilo
## Paleta compartilhada pelo menu, sala, enciclopédia e partida.
const TINTA := Color("#fffcef")
const FRACO := Color("#bcc1ca")
const AZUL := Color("#ffca69")
const MEL := Color("#e0e3e8")
const FIO := Color("#41444a")
const CLARO := Color.WHITE
static var fontes := {}

static func fonte(peso := 700) -> SystemFont:
	if not fontes.has(peso):
		var f := SystemFont.new()
		f.font_names = PackedStringArray(["Bahnschrift", "Trebuchet MS", "Arial"])
		f.font_weight = peso
		f.hinting = TextServer.HINTING_NORMAL
		f.subpixel_positioning = TextServer.SUBPIXEL_POSITIONING_DISABLED
		f.antialiasing = TextServer.FONT_ANTIALIASING_GRAY
		fontes[peso] = f
	return fontes[peso]

static func placa(nome: String, folga := 12, luz := 1.0) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	var cores := {"painel":"#191c20fa","vaga":"#282c32","vs":"#463920","sel":"#514024","verde":"#ffc455","verm":"#943c41","azul":"#285398","bot":"#303640","cinza":"#292d32"}
	s.bg_color = Color(cores.get(nome, "#24272d")) * Color(luz,luz,luz)
	s.border_color = AZUL if nome in ["sel","vs","verde"] or luz > 1 else FIO
	s.set_border_width_all(1)
	s.set_corner_radius_all(9)
	s.set_content_margin_all(folga)
	return s

static func tema() -> Theme:
	var t := Theme.new(); t.default_font = fonte(); t.default_font_size = 21
	for c in ["LineEdit", "Label"]: t.set_color("font_color", c, TINTA)
	var foco := StyleBoxFlat.new(); foco.draw_center = false; foco.border_color = Color.WHITE; foco.set_border_width_all(4); foco.set_expand_margin_all(2); t.set_stylebox("focus", "Button", foco)
	t.set_stylebox("normal", "LineEdit", placa("vaga", 14)); t.set_stylebox("focus", "LineEdit", placa("vs", 14)); t.set_color("font_placeholder_color", "LineEdit", FRACO); t.set_color("caret_color", "LineEdit", TINTA); t.set_color("selection_color", "LineEdit", Color("#ffc438")); t.set_color("font_selected_color", "LineEdit", TINTA)
	t.set_stylebox("panel", "PanelContainer", placa("painel", 20)); t.set_stylebox("panel", "TooltipPanel", placa("vaga", 10)); t.set_color("font_color", "TooltipLabel", TINTA); t.set_font_size("font_size", "TooltipLabel", 18)
	for b in ["VScrollBar", "HScrollBar"]:
		var g := func(cor: Color) -> StyleBoxFlat: var s := StyleBoxFlat.new(); s.bg_color = cor; s.set_content_margin_all(4); return s
		t.set_stylebox("scroll", b, g.call(Color("#30343b"))); t.set_stylebox("grabber", b, g.call(FRACO)); t.set_stylebox("grabber_highlight", b, g.call(AZUL)); t.set_stylebox("grabber_pressed", b, g.call(AZUL))
	return t

static func texto(s: String, tam := 21, cor := TINTA, quebra := false, peso := 700) -> Label:
	var l := Label.new()
	# Os glifos já têm antialiasing. Evita um segundo filtro em escalas fracionárias.
	l.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	l.text = s
	l.add_theme_font_size_override("font_size", tam)
	l.add_theme_color_override("font_color", cor)
	l.add_theme_font_override("font", fonte(peso))
	if cor == CLARO: l.add_theme_color_override("font_shadow_color", Color(0, 0, 0, .45)); l.add_theme_constant_override("shadow_offset_x", 0); l.add_theme_constant_override("shadow_offset_y", 3)
	l.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	if quebra: l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	return l

## Botão liso, só com a moldura: "normal" solto e "ligado" quando escolhido (vazio = botão comum).
static func bloco(normal: String, ligado := "") -> Button:
	var b := Button.new(); b.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND; b.add_theme_stylebox_override("normal", placa(normal)); b.add_theme_stylebox_override("hover", placa(normal, 12, 1.09)); b.add_theme_stylebox_override("pressed", placa(ligado if ligado else normal, 12, 1.0 if ligado else .86)); b.add_theme_stylebox_override("hover_pressed", placa(ligado if ligado else normal, 12, 1.05 if ligado else .86)); b.add_theme_stylebox_override("disabled", placa("cinza", 8, .72)); b.toggle_mode = ligado != ""; return b

## O que vai dentro de um bloco, já descontando a moldura; não atrapalha o clique.
static func dentro(b: Button, c: Control, folga := 8, pe := 8) -> void:
	c.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT); c.offset_left = folga; c.offset_top = folga; c.offset_right = -folga; c.offset_bottom = -folga - pe; c.mouse_filter = Control.MOUSE_FILTER_IGNORE; b.add_child(c)

static func botao(s: String, acao: Callable, peca := "bot", tam := 24, ligado := "") -> Button:
	var b := bloco(peca, ligado); var l := texto(s, tam, Color("#191a1e") if peca == "verde" else TINTA); l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; l.vertical_alignment = VERTICAL_ALIGNMENT_CENTER; dentro(b, l, 4, 0); b.set_meta("letra", l)
	b.custom_minimum_size = Vector2(fonte().get_string_size(s, HORIZONTAL_ALIGNMENT_LEFT, -1, tam).x + 52, tam * 1.3 + 34)
	if acao.is_valid(): b.pressed.connect(acao)
	return b

static func desliga(b: Button) -> void:
	b.disabled = true; b.mouse_default_cursor_shape = Control.CURSOR_ARROW; var l: Label = b.get_meta("letra"); l.add_theme_color_override("font_color", FRACO); l.remove_theme_color_override("font_shadow_color")

static func foto(t: Texture2D, cobre := false) -> TextureRect:
	var i := TextureRect.new(); i.texture = t; i.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; i.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED if cobre else TextureRect.STRETCH_KEEP_ASPECT_CENTERED; i.mouse_filter = Control.MOUSE_FILTER_IGNORE; return i

static func risco() -> ColorRect:
	var r := ColorRect.new(); r.color = FIO; r.custom_minimum_size.y = 1; return r

static func coluna(folga := 12) -> VBoxContainer:
	var v := VBoxContainer.new(); v.add_theme_constant_override("separation", folga); v.mouse_filter = Control.MOUSE_FILTER_IGNORE; return v

static func linha(folga := 12) -> HBoxContainer:
	var h := HBoxContainer.new(); h.add_theme_constant_override("separation", folga); h.mouse_filter = Control.MOUSE_FILTER_IGNORE; return h

static func rolagem(c: Control) -> ScrollContainer:
	var r := ScrollContainer.new(); r.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED; r.add_child(cresce(c, true, false)); return r

static func cresce(c: Control, h := true, v := true) -> Control:
	if h: c.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	if v: c.size_flags_vertical = Control.SIZE_EXPAND_FILL
	return c

## Prende um pedaço da tela: âncoras (esq, cima, dir, baixo) de 0 a 1 e a distância em pontos até cada uma.
static func prende(c: Control, a: Vector4, d: Vector4) -> Control:
	c.anchor_left = a.x; c.anchor_top = a.y; c.anchor_right = a.z; c.anchor_bottom = a.w; c.offset_left = d.x; c.offset_top = d.y; c.offset_right = d.z; c.offset_bottom = d.w; return c

static func limpar(n: Node) -> void:
	for c in n.get_children(): n.remove_child(c); c.queue_free()
