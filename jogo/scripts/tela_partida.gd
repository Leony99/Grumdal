class_name TelaPartida
extends Control
## A partida: liga o motor, manda os cliques e as teclas e mostra o que ele responde.
signal ir(tela: String)
var motor := Motor.new()
var mundo: Mundo
var painel := Painel.new()
var opcoes := {}
var dt := .1
var al := 0.0
var espera := false        # já pediu o próximo passo
var prox = null            # o passo que já chegou e ainda não entrou
var pronto := false
var seguir := -1
var moveu_mouse := false
var pausado := false
var veloc := 1
var sobre := ""
var placar := false
var arrasta := Vector2(-1, -1)
var caixa := false
var puxa = null            # o ponto do chão agarrado com o botão do meio
var clique_dir := 0.0
var sons := {}
var tocam: Array[AudioStreamPlayer] = []
var carrega := Estilo.texto("Preparando o mapa…", 40, Estilo.CLARO)
var acabou := false
var mouse := Vector2(200, 200)   # vem dos próprios eventos: o ponto exato do clique, mesmo com a janela engasgada
var online := false       # opcoes.net traz o começo da partida vindo do servidor
var menu := false
var queda: Label
var mapa := {}
static var ultima := {}

func _ready() -> void:
	mouse = get_local_mouse_position(); if not Rect2(Vector2.ZERO, get_viewport_rect().size).has_point(mouse): mouse = get_viewport_rect().size / 2   # aberto com o mouse fora da janela: a câmera não sai andando
	set_anchors_and_offsets_preset(PRESET_FULL_RECT); mouse_filter = MOUSE_FILTER_IGNORE; carrega.set_anchors_and_offsets_preset(PRESET_FULL_RECT); carrega.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; add_child(carrega); if opcoes.is_empty(): opcoes = ultima
	ultima = opcoes; for i in 10: var a := AudioStreamPlayer.new(); add_child(a); tocam.append(a)
	if not motor.ligar(): carrega.text = motor.caiu; return
	online = opcoes.has("net"); painel.online = online
	if online:
		queda = Estilo.texto("", 30, Estilo.CLARO); add_child(queda)
		ultima = {}; if int(opcoes.net.get("passo", 0)) > 50: carrega.text = "Refazendo a partida…"
		Rede.parou.connect(_parou); Rede.mudou.connect(_ligacao); motor.pede({"t": "abrir", "jogo": opcoes.jogo, "net": opcoes.net}); return
	var o := opcoes.duplicate(true); o.t = "abrir"; if not o.has("semente"): o.semente = randi() % 1000000000
	motor.pede(o)

func _exit_tree() -> void:
	motor.desligar(); RenderingServer.global_shader_parameter_set("neblina_tam", Vector4.ZERO)

func _monta(r: Dictionary) -> void:
	mapa = r.mapa; dt = r.dt; mundo = Mundo.new(); add_child(mundo); mundo.novos(r.m); mundo.montar(r.mapa, r.cores, dt); add_child(painel); painel.mundo = mundo; painel.mapa.poe(r.mapa); painel.comando.connect(_comando); painel.sobre.connect(func(q): sobre = q; _pede({"t": "olha"})); painel.carta.connect(func(i): _pede({"t": "carta", "i": i})); painel.pediu.connect(_pediu)
	painel.no_mapa.connect(_no_mapa)
	seguir = int(r.get("segue", -1))
	if r.has("nev"): mundo.neblina(r.nev, painel.mapa)
	mundo.recebe(r); painel.poe(r.hud); carrega.queue_free(); pronto = true
	if online: queda.set_anchors_and_offsets_preset(PRESET_CENTER_TOP, PRESET_MODE_MINSIZE, 130); queda.grow_horizontal = GROW_DIRECTION_BOTH; move_child(queda, -1); _ligacao(); _parou()

## Alguém pôs ou tirou a pausa.
func _parou() -> void:
	if not pronto or not is_inside_tree(): return
	var era := pausado; pausado = not Rede.pausada.is_empty(); menu = false; var q: String = Rede.pausada.get("nome", ""); painel.menu(pausado, "%s jogo" % ("Você pausou o" if Rede.dentro() and q == Rede.eu().nome else q + " pausou o")); _pede({"t": "pausa", "liga": pausado})
	if era and not pausado: painel.avisa("O jogo continuou.", "bom")

func _ligacao() -> void: queda.text = "" if Rede.ligado or not Rede.ativa else "A conexão caiu. Tentando voltar…"

func _no_mapa(p: Vector2, b: int) -> void:
	if b == 1: _soltar(); mundo.vista.x = p.x; mundo.vista.y = p.y
	else: _pede({"t": "clique", "b": 2, "x": p.x, "z": p.y, "mini": true})

func _pede(m: Dictionary) -> void:
	if not mundo: return
	var p := mouse; var c := mundo.ponto(p); m.v = [snappedf(mundo.vista.x, .01), snappedf(mundo.vista.y, .01), snappedf(mundo.vista.z, .1)]; m.sobre = sobre; var livre := not _no_painel()
	m.r = [snappedf(c.x, .01), snappedf(c.y, .01)] if livre else null; m.sob = mundo.sob(p) if livre else []; motor.pede(m)

func _no_painel() -> bool:
	var c := get_viewport().gui_get_hovered_control(); return c != null and c != self and (painel == c or painel.is_ancestor_of(c))

func _comando(k: String) -> void: _pede({"t": "cmd", "k": k})

func _process(d: float) -> void:
	for r in motor.chegou(): _chegou(r)
	if not pronto: return
	d = minf(d, .1); _camera(d)
	if not pausado:
		# online, a tela anda um pouco atrás do servidor e acerta o ritmo pelo que está esperando na fila, para a rede poder tremer sem travar
		var folga := Rede.fila.size() + (1 if prox != null or espera else 0) + 1.0 - al - 1.6 if online else 0.0
		al += d / dt * (1.0 + clampf(folga * .12, -.25, .6))
		if not espera and prox == null and al > 1.0 - maxf(.3, .025 / dt):
			if not online: espera = true; _pede({"t": "q", "dt": dt * veloc, "n": veloc})
			elif Rede.fila.size(): espera = true; var n := Rede.fila.size() - 1 if Rede.fila.size() > 8 else 1; _pede({"t": "q", "dt": dt, "n": 1, "net": Rede.fila.slice(0, n)}); Rede.fila = Rede.fila.slice(n)
		if al >= 1.0:
			if prox != null: mundo.recebe(prox); prox = null; al = fmod(al, 1.0)
			else: al = 1.0
	mundo.quadro(al, d if not pausado else 0.0); if caixa or arrasta.x >= 0: queue_redraw()

func _chegou(r: Dictionary) -> void:
	if online: for o in r.get("sai", []): Rede.manda(o)
	if r.t == "erro": push_error(r.erro); if not pronto: carrega.text = "A partida não abriu."
	if r.t == "erro": espera = false; return
	if r.t == "abriu": _monta(r); _efeitos(r.fx); return
	mundo.novos(r.m); if r.has("hud"): painel.poe(r.hud)
	if r.has("segue"): seguir = int(r.segue)
	if r.has("cam"): mundo.vista.x = r.cam[0]; mundo.vista.y = r.cam[1]
	if r.has("nev"): mundo.neblina(r.nev, painel.mapa)
	if r.has("guia"): mundo.guia(r.guia)
	if r.has("tema"): mapa.tons = r.tema.tons; mundo.pinta(mapa); mundo.enfeita(r.tema.itens); painel.mapa.poe(mapa); painel.mapa.queue_redraw()
	mouse_default_cursor_shape = CURSOR_CROSS if r.get("cur", "") else CURSOR_ARROW; Input.set_default_cursor_shape(Input.CURSOR_CROSS if r.get("cur", "") else Input.CURSOR_ARROW)
	if r.t == "q": espera = false; prox = r
	elif r.has("ob") or r.has("u"): mundo.recebe(r)
	if r.get("menu"): _pediu("pausa")
	_efeitos(r.fx)

func _efeitos(l: Array) -> void:
	for f in l:
		if mundo.efeito(f): continue
		match f[0]:
			"msg": painel.avisa(f[1], f[2])
			"flut": painel.sobe(f[1], f[2], f[3], f[4], f[5])
			"som": _som(f[1], f[2])

func _som(q: String, v: float) -> void:
	if Dados.pref.mudo or Dados.pref.volume == 0: return
	if not sons.has(q): sons[q] = load("res://sons/%s.wav" % q) if ResourceLoader.exists("res://sons/%s.wav" % q) else null
	if sons[q] == null: return
	for a in tocam: if not a.playing: a.stream = sons[q]; a.volume_db = linear_to_db(v * .55); a.pitch_scale = randf_range(.95, 1.06); a.play(); return

func _soltar() -> void:
	if seguir < 0: return
	seguir = -1
	_pede({"t": "olha", "solta": true})

func _camera(d: float) -> void:
	var v := Vector2.ZERO; var m := mouse
	if puxa != null: var v2: Vector2 = puxa - mundo.plano(m); mundo.vista.x += v2.x; mundo.vista.y += v2.y
	elif get_window().has_focus() and not pausado:
		var borda := moveu_mouse and Rect2(Vector2.ZERO, size).has_point(m)
		if borda and m.x < 5 or Input.is_physical_key_pressed(KEY_LEFT): v.x -= 1
		if borda and m.x > size.x - 6 or Input.is_physical_key_pressed(KEY_RIGHT): v.x += 1
		if borda and m.y < 5 or Input.is_physical_key_pressed(KEY_UP): v.y -= 1
		if borda and m.y > size.y - 6 or Input.is_physical_key_pressed(KEY_DOWN): v.y += 1
	if puxa != null or v != Vector2.ZERO: _soltar()
	elif seguir >= 0 and mundo.agora.has(seguir):
		var u: Array = mundo.agora[seguir]
		var a: Array = mundo.antes.get(seguir, u)
		mundo.vista.x = lerpf(a[2], u[2], al)
		mundo.vista.y = lerpf(a[4], u[4], al)
	mundo.vista.x += v.x * mundo.vista.z * d * .95; mundo.vista.y += v.y * mundo.vista.z * d * .95; mundo.camera(d); painel.mapa.visao = PackedVector2Array([mundo.ponto(Vector2.ZERO), mundo.ponto(Vector2(size.x, 0)), mundo.ponto(size), mundo.ponto(Vector2(0, size.y))])

func _pediu(q: String) -> void:
	match q:
		"fechar_placar": placar = false; _pede({"t": "placar", "liga": false})
		"placar": placar = not placar; _pede({"t": "placar", "liga": placar})
		"pausa" when online:
			if pausado: Rede.manda({"t": "pausa", "v": false})
			else: menu = not menu; painel.menu(menu, "Menu")
		"parar": Rede.manda({"t": "pausa", "v": true})
		"pausa": pausado = not pausado; painel.menu(pausado); _pede({"t": "pausa", "liga": pausado})
		"ver": veloc = 1 if online else 3; _pede({"t": "ver"})
		"som":
			Dados.pref.mudo = not (Dados.pref.mudo or Dados.pref.volume == 0)
			if Dados.pref.volume == 0: Dados.pref.volume = 50
			Dados.aplicar_som(Dados.pref.volume,Dados.pref.mudo)
			Dados.guardar()
			painel.bts.som.get_meta("letra").text = "Som: desligado" if Dados.pref.mudo else "Som: ligado"
		"sair":
			if online: Rede.manda({"t": "desistir"}); Rede.largar()
			ir.emit("sala")
		"de_novo": ir.emit("partida")

func _input(e: InputEvent) -> void:
	if pronto and e is InputEventMouseMotion: moveu_mouse = true
	if e is InputEventMouse: mouse = make_input_local(e).position
	if puxa != null and (e is InputEventMouseButton and e.button_index == MOUSE_BUTTON_MIDDLE and not e.pressed or e is InputEventMouseMotion and not e.button_mask & MOUSE_BUTTON_MASK_MIDDLE): puxa = null

func _unhandled_input(e: InputEvent) -> void:
	if not pronto: return
	if e is InputEventMouseButton:
		var p := mouse
		if e.button_index == MOUSE_BUTTON_WHEEL_UP and e.pressed: mundo.quer = clampf(mundo.quer * .89, mundo.perto, mundo.longe)
		elif e.button_index == MOUSE_BUTTON_WHEEL_DOWN and e.pressed: mundo.quer = clampf(mundo.quer * 1.12, mundo.perto, mundo.longe)
		elif e.button_index == MOUSE_BUTTON_MIDDLE: puxa = mundo.plano(p) if e.pressed else null
		elif pausado: return
		elif e.button_index == MOUSE_BUTTON_RIGHT and e.pressed:
			var t := Time.get_ticks_msec() / 1000.0; var g := mundo.ponto(p); _pede({"t": "clique", "b": 2, "x": g.x, "z": g.y, "dois": t - clique_dir < .3, "shift": e.shift_pressed}); clique_dir = t
		elif e.button_index == MOUSE_BUTTON_LEFT:
			if e.pressed: arrasta = p
			elif arrasta.x >= 0:
				var g := mundo.ponto(p)
				if p.distance_to(arrasta) > 8: _pede({"t": "caixa", "ids": mundo.caixa(Rect2(arrasta, p - arrasta).abs()), "shift": e.shift_pressed})
				else: _pede({"t": "clique", "b": 0, "x": g.x, "z": g.y, "shift": e.shift_pressed})
				arrasta = Vector2(-1, -1); queue_redraw()
		get_viewport().set_input_as_handled()
	elif e is InputEventKey:
		if e.keycode == KEY_TAB:
			if not e.echo and e.pressed != placar: placar = e.pressed; _pede({"t": "placar", "liga": placar})
			get_viewport().set_input_as_handled(); return
		if not e.pressed or e.keycode == KEY_F11: return
		get_viewport().set_input_as_handled()
		if e.keycode == KEY_ESCAPE:
			if e.echo: return
			if painel.placar.visible and not (pausado or menu): _pediu("fechar_placar")
			elif pausado or menu: _pediu("pausa")
			else: _pede({"t": "esc"})
			return
		if pausado or e.echo and e.keycode != KEY_SPACE: return
		_pede({"t": "tecla", "k": _nome(e), "shift": e.shift_pressed, "ctrl": e.ctrl_pressed})

static func _nome(e: InputEventKey) -> String:
	if e.keycode == KEY_SPACE: return " "
	if e.keycode == KEY_DELETE: return "Delete"
	return OS.get_keycode_string(e.keycode) if e.keycode < 128 or e.keycode >= KEY_F1 and e.keycode <= KEY_F12 else ""

func _draw() -> void:
	var p := mouse
	if arrasta.x >= 0 and p.distance_to(arrasta) > 8:
		var r := Rect2(arrasta, p - arrasta).abs(); draw_rect(r, Color(1, .82, .2, .14)); draw_rect(r, Color("#ffd23a"), false, 2)
