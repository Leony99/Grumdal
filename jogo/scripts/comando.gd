class_name Comando
extends Control
## Um botão da partida: ícone em pixels, tecla, preço, nível e espera. É desenhado à mão para poder mudar a toda hora sem custo.
signal clicou(id: String)
static var icones := {}
static var fotos := {}
static var letra: Font
var d := {}
var id := ""
var em_cima := false
var aperta := 0.0

static func icone(jogo: String, k: String) -> Texture2D:
	var c := jogo + ":" + k
	if not fotos.has(c):
		if icones.is_empty(): icones = JSON.parse_string(FileAccess.get_file_as_string("res://dados/icones.json"))
		var s: String = icones.get(jogo, {}).get(k, icones.comum.get(k, "")); fotos[c] = null
		if s:
			var i := Image.new(); i.load_svg_from_string('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="22" height="22"><g fill="#fff">%s</g></svg>' % s); fotos[c] = ImageTexture.create_from_image(i)
	return fotos[c]

func _init(tam := Vector2(66, 72)) -> void:
	custom_minimum_size = tam; mouse_default_cursor_shape = CURSOR_POINTING_HAND; texture_filter = TEXTURE_FILTER_NEAREST; if not letra: letra = Estilo.fonte()
	mouse_entered.connect(func(): em_cima = true; queue_redraw()); mouse_exited.connect(func(): em_cima = false; queue_redraw())

func poe(n: Dictionary) -> void:
	if n.hash() != d.hash(): d = n; id = n.id; texture_filter = TEXTURE_FILTER_LINEAR_WITH_MIPMAPS if n.has("item") else TEXTURE_FILTER_NEAREST; queue_redraw()

func _gui_input(e: InputEvent) -> void:
	if e is InputEventMouseButton and e.button_index == MOUSE_BUTTON_LEFT and e.pressed: aperta = .1; clicou.emit(id); queue_redraw(); accept_event()

func _process(t: float) -> void:
	if aperta > 0: aperta -= t; if aperta <= 0: queue_redraw()

func _txt(s: String, x: float, y: float, tam: int, cor: Color, al := HORIZONTAL_ALIGNMENT_LEFT, larg := -1.0) -> void:
	draw_string(letra, Vector2(x, y), s, al, larg, tam, cor)

## A imagem de um modelo ("nome@nível") ou de um item ("itens/nome"). Fica guardada: solta, a placa de vídeo a perde antes de desenhar.
static func imagem(k: String) -> Texture2D:
	if not fotos.has(k): fotos[k] = Dados.mini([k.get_slice("@", 0), int(k.get_slice("@", 1)) if "@" in k else 0])
	return fotos[k]

## Item: a imagem ocupa o botão; o preço vai embaixo, a tecla no canto e a espera por cima.
func _item() -> void:
	var ok: bool = d.ok == 1; var on: bool = d.on == 1; var y0 := 2.0 if aperta > 0 else 0.0; var preco: bool = str(d.id).begins_with("it:"); draw_style_box(Estilo.placa("sel" if on else "vaga", 0, 1.25 if em_cima else 1.0), Rect2(Vector2(0, y0), size))
	if d.img:
		var l := minf(size.x - 6, size.y - (26 if preco else 6)); var q := Rect2((size.x - l) / 2, y0 + 3, l, l); draw_texture_rect(imagem(d.img), q, false, Color.WHITE if ok or on else Color(.5, .5, .54))
		var h: float = d.get("h", 0.0)
		if h > 0: draw_rect(Rect2(q.position + Vector2(0, l * (1.0 - h)), Vector2(l, l * h)), Color(0, 0, 0, .6))
	if d.t: draw_string_outline(letra, Vector2(6, y0 + 16), d.t, HORIZONTAL_ALIGNMENT_LEFT, -1, 14, 5, Color.BLACK); _txt(d.t, 6, y0 + 16, 14, Color.WHITE)
	if preco:
		var s: String = d.a if d.a else d.m; _txt(s, 0, y0 + size.y - 7, 16, (Color("#ffd06d") if d.a else Color("#a8de81")) if ok else Color("#8d909a"), HORIZONTAL_ALIGNMENT_CENTER, size.x)
	elif d.a: draw_string_outline(letra, Vector2(0, y0 + size.y * .5 + 7), d.a, HORIZONTAL_ALIGNMENT_CENTER, size.x, 18, 6, Color.BLACK); _txt(d.a, 0, y0 + size.y * .5 + 7, 18, Color.WHITE, HORIZONTAL_ALIGNMENT_CENTER, size.x)

func _draw() -> void:
	if d.is_empty(): return
	if d.has("item"): _item(); return
	var ok: bool = d.ok == 1; var on: bool = d.get("on", 0) == 1; var aceso: bool = ok and not on; var r := Rect2(Vector2(0, 2 if aperta > 0 else 0), size); draw_style_box(Estilo.placa("sel" if on else "vaga", 0, 1.08 if em_cima else 1.0 if ok or on else .86), r)
	if aceso:
		draw_rect(r.grow(-2), Color("#484337" if not em_cima else "#68572f"), true)
		draw_rect(r.grow(-1), Color("#ffce3c" if em_cima else "#ffac18"), false, 2)
	var t := Estilo.TINTA if ok else Color("#bec3cf"); var y0 := r.position.y; var img: String = d.get("img", "") if d.get("img") else ""; var ic: Texture2D = null; var cor := Color.WHITE
	if img: ic = imagem(img)
	elif d.get("ic"): ic = icone(Dados.pref.jogo, d.ic); cor = Color(d.cor if d.get("cor") else "#8a6a3a").lightened(.3)
	if ic:
		if aceso and not img: cor = Color("#ffda81")
		var l := minf(48,size.y-19) if img else 26.0; var q := Rect2(Vector2((size.x - l) / 2, y0 + (3 if img else 14)), Vector2(l, l)); if not ok: cor = cor.lerp(Color("#9a917f"), .65)
		if not img: draw_texture_rect(ic, Rect2(q.position + Vector2(0, 2), q.size), false, Color(0, 0, 0, .22))
		draw_texture_rect(ic, q, false, cor)
	if d.has("rotulo"): _txt(d.rotulo, 0, y0 + 60, 16, t, HORIZONTAL_ALIGNMENT_CENTER, size.x)
	if d.get("t"): _txt(str(d.t), 7, y0 + 14, 13, Estilo.FRACO)
	if d.get("nv"): _txt(str(d.nv), 0, y0 + 14, 13, Estilo.AZUL, HORIZONTAL_ALIGNMENT_RIGHT, size.x - 7)
	if d.has("pip"):
		var n := int(d.pip[1]); var w := (size.x - 16) / n
		for i in n: draw_rect(Rect2(8 + i * w, y0 + size.y - 15, w - 2, 6), Color("#2f78b8") if i < d.pip[0] else Color("#cdbd98"))
	else:
		var a: String = d.get("a", ""); var m: String = d.get("m", ""); var pago := a != "" and a[0].is_valid_int()
		if a or m:
			var ta := 16 if (a + m).length() < 8 else 14; var wa := letra.get_string_size(a, 0, -1, ta).x; var wm := letra.get_string_size(m, 0, -1, ta).x if m else 0.0; var x := (size.x - wa - (wm + 6 if m else 0.0)) / 2
			_txt(a, x, y0 + size.y - 8, ta, (Color("#ffd06d") if pago else t) if ok else Color("#b7b8bb"))
			if m: _txt(m, x + wa + 6, y0 + size.y - 8, ta, Color("#a8de81") if ok else Color("#8a9470"))
	var h: float = d.get("h", 0.0)
	if h > 0: draw_rect(Rect2(5, y0 + 5 + (size.y - 10) * (1.0 - h), size.x - 10, (size.y - 10) * h), Color(.16, .12, .06, .5))
