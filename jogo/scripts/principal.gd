extends Control
## Troca as telas. Com argumentos depois de "--", tira fotos e sai: serve para conferir e para gerar as miniaturas.
##   --tela menu|sala[:jogo[:time[:times]]]|enciclopedia[:raca[:item[:nivel[:jogo]]]] saida.png
##   --folha: ver fotos.gd
var tela: Control
var fundo := ColorRect.new()
var limite_original := 0
const FPS_MENU := 15

func _ready() -> void:
	# Alinha os vértices da interface à grade física mesmo com escala fracionária.
	get_viewport().snap_2d_vertices_to_pixel = true
	limite_original = Engine.max_fps
	Luz.configurar(get_viewport(), Dados.pref.video)
	if DisplayServer.get_name() != "headless":
		DisplayServer.set_icon(load("res://interface/monograma.png").get_image())
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT); mouse_filter = MOUSE_FILTER_IGNORE; fundo.mouse_filter = MOUSE_FILTER_IGNORE; theme = Estilo.tema(); var f := fundo; f.color = Color("#111315"); f.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT); add_child(f); var a := OS.get_cmdline_user_args()
	if a.size() > 2 and a[0] == "--tela":
		for i in range(1, a.size() - 1, 2):
			var p := a[i].split(":"); if p[0] == "partida": await _filma(p, a[i + 1]); continue
			if p[0] == "rede": await _online(p, a[i + 1]); continue
			if p[0] == "salarede":   # salarede:jogo: cria uma sala no servidor, clica nos mapas e nos lados e tira a foto
				Dados.pref.jogo = p[1]; await Rede.criar(p[1]); while not Rede.dentro(): await get_tree().process_frame
				abrir("sala"); await get_tree().create_timer(1).timeout; await _mapas_sala(a[i + 1]); Rede.sair(); continue
			if p[0] == "mouse": await _mouse(p, a[i + 1]); continue
			abrir(p[0]); await get_tree().process_frame
			if p[0] == "sala":   # sala:jogo:time em que entro:"times" (só no Pimp My Peon)
				for j in Dados.JOGOS: if p.size() > 1 and j.id == p[1]: tela._jogo(j)
				if p.size() > 3 and p[3] == "troca": await _troca(p[4], a[i + 1]); continue   # sala:jogo:0:troca:outro jogo, com cliques de verdade
				if p.size() > 3 and p[3] == "tamanhos":
					tela.config.show()
					await get_tree().create_timer(.4).timeout
					await _clica(_letra(tela.mapas, "Unificado"))
					await _clica(_letra(tela.lado, "3"))
					tela.config.hide(); await _clica(_letra(tela.acoes, "Criar time")); tela.config.show(); await get_tree().create_timer(.3).timeout
					print("Tamanho geral: ", Dados.sala.pimpa.equipes)
					await _clica(tela.lado.find_children("*", "Label", true, false).filter(func(l): return l.text == "−")[0])
					await _clica(tela.lado.find_children("*", "Label", true, false).filter(func(l): return l.text == "Com bots")[0])
					print("Ajustes: ", Dados.sala.pimpa.equipes, " sem bots: ", Dados.sala.pimpa.semBots)
				if p.size() > 3 and p[3] == "mapas": await _mapas_sala(a[i + 1]); continue   # sala:jogo:0:mapas, clica em cada mapa e em cada lado
				if p.size() > 4 and p[3] == "raca":
					Dados.pref.raca = p[4]
					if p.size() > 5: Dados.sala.classe = p[5]
					if p.size() > 6: Dados.sala.dif = int(p[6])
					if p.size() > 7 and p[7] == "unificado":
						Dados.sala.pimpa.merge({"times": true, "unificado": true, "equipes": [4, 4], "mapa": "x1"}, true)
					tela._tudo()
				elif p.size() > 3 and p[3] != "tamanhos": Dados.sala.pimpa.times = true; Dados.sala.pimpa.equipes = [3, 2, 2]
				if p.size() > 2: tela._entrar(int(p[2]))
				if "raca" in p: tela._comecar()
				if "config" in p: tela.config.show()
			elif p.size() > 1: tela.abrir(p[1], p[2] if p.size() > 2 else "", p[4] if p.size() > 4 else "base")
			if p[0] != "sala" and p.size() > 3 and p[3]: tela._mostrar(tela.item, int(p[3]))
			await get_tree().create_timer(2.2).timeout; get_viewport().get_texture().get_image().save_png(a[i + 1])
		get_tree().quit(); return
	Rede.comecou.connect(_comecou); Rede.erro.connect(_saiu); abrir("menu")

func _mapas_sala(foto: String) -> void:
	tela.config.show()
	await get_tree().create_timer(.5).timeout
	var q: Dictionary = Dados.sala[Dados.pref.jogo]; var r := []
	for m in Dados.BASES if Dados.pref.jogo == "pimpa" else Dados.MAPAS: await _clica(_letra(tela.mapas, m[1])); r.append("%s=%s(%d)" % [m[1], q.mapa == m[0], q.n if q.has("n") else q.elfos])
	tela.config.hide()
	if Dados.pref.jogo == "elfos":
		tela._comecar(); await get_tree().create_timer(.4).timeout
		for i in [1, 2, 0]: await _clica(_letra(tela.centro, Dados.LADOS[i][1])); r.append("%s=%s" % [Dados.LADOS[i][1], q.meu == i])
	print("troca: ", " ".join(r)); get_viewport().get_texture().get_image().save_png(foto)

func _clica(b: Control) -> void:
	var movimento := InputEventMouseMotion.new()
	movimento.position = get_viewport().get_screen_transform() * b.get_global_rect().get_center()
	movimento.global_position = movimento.position
	Input.parse_input_event(movimento)
	await get_tree().process_frame
	for v in [true, false]: var e := InputEventMouseButton.new(); e.button_index = MOUSE_BUTTON_LEFT; e.pressed = v; e.position = get_viewport().get_screen_transform() * b.get_global_rect().get_center(); e.global_position = e.position; Input.parse_input_event(e); await get_tree().create_timer(.15).timeout

func _letra(n: Node, s: String) -> Control: return n.find_children("*", "Label", true, false).filter(func(l): return l.text == s)[-1]

## Confere o "Alterar jogo": abre a janela, tira a foto, fecha no Esc, abre de novo e escolhe o outro jogo.
func _troca(outro: String, foto: String) -> void:
	tela.config.show()
	await get_tree().create_timer(.8).timeout; await _clica(_letra(tela, "Alterar jogo")); var abriu := is_instance_valid(tela.janela); get_viewport().get_texture().get_image().save_png(foto)
	var k := InputEventKey.new(); k.keycode = KEY_ESCAPE; k.pressed = true; Input.parse_input_event(k); await get_tree().create_timer(.3).timeout; var fechou := not is_instance_valid(tela.janela) and tela is TelaSala
	await _clica(_letra(tela, "Alterar jogo")); var nome := ""
	for j in Dados.JOGOS: if j.id == outro: nome = j.nome
	await _clica(_letra(tela.janela, nome)); await get_tree().create_timer(.3).timeout
	print("troca: abriu %s · Esc fechou %s · trocou %s · janela sumiu %s" % [abriu, fechou, tela.jogo.id == outro, not is_instance_valid(tela.janela)])

func _comecou(m: Dictionary) -> void: net = {"jogo": Rede.sala.jogo, "net": m}; abrir("partida")

## A sala acabou para esta pessoa. Quem está jogando sozinho nem percebe.
func _saiu(q: String) -> void:
	if tela is TelaMenu: return
	if tela is TelaPartida and not tela.online: Dados.sem_rede = q; return
	TelaMenu.recado = q; abrir("menu")

## mouse:jogo — joga com eventos de mouse e teclado de verdade, pelo mesmo caminho dos do Windows, e diz se cada um fez efeito
func _mouse(p: PackedStringArray, saida: String) -> void:
	get_window().set_flag(Window.FLAG_MOUSE_PASSTHROUGH, true)   # o mouse de verdade, passando por cima, estragava o teste
	var antes: Dictionary = Dados.pref.duplicate(); Dados.pref.jogo = p[1]; Dados.pref.raca = "humano"; Dados.pref.nome = "Teste"
	if p[1] == "elfos": net = Dados.partida(); net.semente = 7
	abrir("partida")
	while not tela.pronto: await get_tree().process_frame
	await get_tree().create_timer(1.0).timeout; var t: TelaPartida = tela; var escala := get_viewport().get_screen_transform()
	var ev := func(e: InputEvent): Input.parse_input_event(e); Input.flush_buffered_events()
	var move := func(a: Vector2, seg := false): var e := InputEventMouseMotion.new(); e.position = escala * a; e.global_position = e.position; e.button_mask = MOUSE_BUTTON_MASK_LEFT if seg else 0; ev.call(e); await get_tree().create_timer(.12).timeout
	var bot := func(a: Vector2, b: int, liga: bool): var e := InputEventMouseButton.new(); e.position = escala * a; e.global_position = e.position; e.button_index = b; e.pressed = liga; ev.call(e); await get_tree().create_timer(.06).timeout
	var clica := func(a: Vector2, b := 1): await move.call(a); await bot.call(a, b, true); await bot.call(a, b, false); await get_tree().create_timer(.4).timeout
	var tecla := func(k: Key): var e := InputEventKey.new(); e.keycode = k; e.physical_keycode = k; e.pressed = true; ev.call(e); e = e.duplicate(); e.pressed = false; ev.call(e); await get_tree().create_timer(.4).timeout
	var diz := func(n: String, ok: bool): print("ok    " if ok else "FALHA ", n)
	var meio := t.size * Vector2(.5, .42); var alvo := func(id: String): return t.painel.bts[id].get_global_rect().get_center()
	if p[1] == "elfos":
		diz.call("neblina ao abrir", t.painel.mapa.nevoa != null)
		await clica.call(alvo.call("casa")); await move.call(meio)
		diz.call("escolheu a casa", float(t.mundo.chao.get_shader_parameter("grade")) > .5)
		await clica.call(meio, 2)
		diz.call("cancelou", float(t.mundo.chao.get_shader_parameter("grade")) < .5)
		await tecla.call(KEY_SPACE); await tecla.call(KEY_E); get_viewport().get_texture().get_image().save_png(saida.replace(".png", "_grade.png"))
		for y in [.93, .8, .3]:   # procura um lugar livre perto do Elfo
			for x in [.18, .22, .26, .78, .84, .9]:
				if not t.mundo.obras.any(func(b): return int(b[9]) == 0): await clica.call(t.size * Vector2(x, y))
		await get_tree().create_timer(2.5).timeout; get_viewport().get_texture().get_image().save_png(saida.replace(".png", "_obra.png"))
		diz.call("construiu", t.mundo.obras.any(func(b): return int(b[9]) == 0))
		await tecla.call(KEY_SPACE); diz.call("segue o Elfo", t.seguir >= 0); await clica.call(meio, 2)
		t._soltar()
	elif p[1] == "pimpa":
		t.mundo.vista.z = 34; var m0 := t.mundo.ponto(meio); var minhas := func(): return t.mundo.ordem.filter(func(u): return int(u[13]) == 0 and int(u[7]) != 3)
		var c0: Vector2 = Vector2.ZERO; var us: Array = minhas.call(); for u in us: c0 += Vector2(u[2], u[4]) / us.size()
		await clica.call(t.size * Vector2(.5, .15), 2); await get_tree().create_timer(1.5).timeout; us = minhas.call(); var c1 := Vector2.ZERO; for u in us: c1 += Vector2(u[2], u[4]) / us.size()
		diz.call("botão direito move a tropa (%.1f passos)" % c0.distance_to(c1), c0.distance_to(c1) > 1.0)
		await tecla.call(KEY_SPACE); await move.call(Vector2(200, 130)); await bot.call(Vector2(200, 130), 1, true); for i in 6: await move.call(Vector2(200, 130).lerp(t.size * Vector2(.92, .75), i / 5.0), true)
		get_viewport().get_texture().get_image().save_png(saida.replace(".png", "_caixa.png")); await bot.call(t.size * Vector2(.92, .75), 1, false); await get_tree().create_timer(.4).timeout
		diz.call("arrastar seleciona (%d)" % minhas.call().filter(func(u): return int(u[15]) == 1).size(), minhas.call().any(func(u): return int(u[15]) == 1))
		var a0: String = str(t.painel.bts["arma"].d.nv); t.veloc = 3; await get_tree().create_timer(3.0).timeout; await clica.call(alvo.call("arma")); diz.call("botão do painel compra (nível %s para %s)" % [a0, t.painel.bts["arma"].d.nv], str(t.painel.bts["arma"].d.nv) != a0)
	else:
		var n0: int = t.mundo.obras.filter(func(b): return int(b[9]) == 0).size(); var k: String = "espadachim" if t.painel.bts.has("espadachim") else t.painel.bts.keys().filter(func(q): return t.painel.bts[q] is Comando and t.painel.bts[q].d.get("ok"))[0]
		await clica.call(alvo.call(k)); await move.call(meio); get_viewport().get_texture().get_image().save_png(saida.replace(".png", "_grade.png")); diz.call("botão do painel escolhe %s e mostra a grade" % k, float(t.mundo.chao.get_shader_parameter("grade")) > .5)
		for i in 8:
			await clica.call(meio + Vector2(-260 + i * 60, 130 if i % 2 else -120)); if t.mundo.obras.filter(func(b): return int(b[9]) == 0).size() > n0: break
		diz.call("clique no chão constrói (%d para %d peças)" % [n0, t.mundo.obras.filter(func(b): return int(b[9]) == 0).size()], t.mundo.obras.filter(func(b): return int(b[9]) == 0).size() > n0); await tecla.call(KEY_Q); await move.call(meio); diz.call("tecla Q também escolhe", float(t.mundo.chao.get_shader_parameter("grade")) > .5); await clica.call(meio, 2); diz.call("botão direito cancela", not float(t.mundo.chao.get_shader_parameter("grade")) > .5)
	t.mundo.vista = Vector3((t.mundo.lim.position.x + t.mundo.lim.end.x) / 2, (t.mundo.lim.position.y + t.mundo.lim.end.y) / 2, t.mundo.vista.z); await get_tree().create_timer(.3).timeout; var v0 := t.mundo.vista; await move.call(meio); var chao0 := t.mundo.plano(meio); await bot.call(meio, 3, true)
	for i in 4: var e := InputEventMouseMotion.new(); var a := meio + Vector2(-40, -25) * (i + 1); e.position = escala * a; e.global_position = e.position; e.button_mask = MOUSE_BUTTON_MASK_MIDDLE; ev.call(e); await get_tree().create_timer(.1).timeout
	var erro := t.mundo.plano(meio + Vector2(-160, -100)).distance_to(chao0); await bot.call(meio + Vector2(-160, -100), 3, false); var v1 := t.mundo.vista; await move.call(meio)
	diz.call("botão do meio arrasta o mapa (%.1f passos, folga %.2f)" % [Vector2(v1.x - v0.x, v1.y - v0.y).length(), erro], Vector2(v1.x - v0.x, v1.y - v0.y).length() > 1 and erro < .3); diz.call("soltar para de arrastar", t.mundo.vista.distance_to(v1) < .05)
	await tecla.call(KEY_ESCAPE); diz.call("Esc abre o menu", t.pausado); await clica.call(t.painel.pausa.get_child(0).get_child(1).get_global_rect().get_center()); diz.call("Continuar volta", not t.pausado)
	get_viewport().get_texture().get_image().save_png(saida); Dados.pref = antes; Dados.guardar()

## rede:jogo:segundos:quantas pessoas — cria a sala, espera a gente dar o pronto e começa; rede:=CODIGO:segundos — entra como convidado. Fotos da sala e da partida
func _online(p: PackedStringArray, saida: String) -> void:
	var antes: Dictionary = Dados.pref.duplicate(); var hospeda := not p[1].begins_with("="); Dados.pref.nome = "Ana" if hospeda else "Beto"; Dados.pref.raca = "elfo" if hospeda else "orc"; abrir("menu"); Rede.comecou.connect(_comecou); Rede.erro.connect(func(q): print("ERRO ", q))
	var foto := func(n: String): get_viewport().get_texture().get_image().save_png(saida.replace(".png", n + ".png"))
	if hospeda: Dados.pref.jogo = p[1]; tela._criar()
	else: tela.codigo.text = p[1].substr(1); tela._entrar()
	while not Rede.dentro():
		if tela is TelaSala: await get_tree().create_timer(1.0).timeout; foto.call("_semrede"); print("sem rede: ", Dados.sem_rede); Dados.pref = antes; Dados.guardar(); return
		await get_tree().process_frame
	print("SALA ", Rede.sala.codigo); var gente := int(p[3]) if hospeda else 2
	while Rede.sala.lista.size() < gente: await get_tree().process_frame
	await get_tree().create_timer(1.5).timeout
	if not hospeda: tela._comecar()
	else: while Rede.sala.lista.any(func(g): return not g.pronto): await get_tree().process_frame
	await get_tree().create_timer(1.5).timeout; foto.call("_sala"); if hospeda: tela._comecar()
	while tela is TelaSala and not tela.escolhendo: await get_tree().process_frame
	if tela is TelaSala and Dados.pref.jogo == "elfos": tela._entrar(1); await get_tree().create_timer(1.5).timeout; foto.call("_escolha")   # os dois pedem o Troll
	if tela is TelaSala: tela._comecar()
	while not (tela is TelaPartida and tela.pronto): await get_tree().process_frame
	await get_tree().create_timer(float(p[2])).timeout; foto.call("_jogo"); print("quadros/s ", Engine.get_frames_per_second(), " · na fila ", Rede.fila.size())
	if not tela.online: tela._pediu("sair"); await get_tree().create_timer(1.0).timeout; foto.call("_volta"); print("sozinho: longe=", Rede.eu().longe); Rede.sair(); Dados.pref = antes; Dados.guardar(); return
	if not hospeda: Rede._ws.close(); await get_tree().create_timer(.25).timeout; foto.call("_queda"); print("caiu: ligado=", Rede.ligado); while not (Rede.ligado and tela.pronto): await get_tree().process_frame
	if not hospeda: await get_tree().create_timer(1.0).timeout; print("voltou: fila ", Rede.fila.size(), " hud ", tela.painel.visible)
	if hospeda: tela._pediu("parar")
	await get_tree().create_timer(1.5).timeout; foto.call("_pausa")
	if hospeda: tela._pediu("pausa")
	await get_tree().create_timer(2.0).timeout; print("depois da pausa: parado=", tela.pausado); tela._pediu("sair"); await get_tree().create_timer(1.5).timeout; foto.call("_volta"); print("fim ", Rede.sala.get("jogando")); Rede.sair(); Dados.pref = antes; Dados.guardar()

## partida:jogo:segundos[:vista x,z,d][:chave=valor;…] — tira a foto depois de tantos segundos de jogo
func _filma(p: PackedStringArray, saida: String) -> void:
	var antes: String = Dados.pref.jogo; Dados.pref.jogo = p[1]; var mais := {}
	for q in (p[4].split(";") if p.size() > 4 else PackedStringArray()): var k := q.split("="); mais[k[0]] = int(k[1]) if k[1].is_valid_int() else k[1]
	if mais.has("times_teste"):
		var times := []
		times.resize(int(mais.times_teste)); times.fill(4)
		mais.merge({"unificado": true, "equipes": times, "meu": 0, "n": times.size() * 4, "mapa": "4x4"}, true)
	if tela: tela.queue_free()
	var o := Dados.partida(); o.semente = 7; o.merge(mais, true); tela = TelaPartida.new(); tela.opcoes = o; fundo.visible = false; add_child(tela); Dados.pref.jogo = p[1]
	while not tela.pronto: await get_tree().process_frame
	if mais.has("cmd"): for k in String(mais.cmd).replace("~", ":").split(","): tela._comando(k)   # "~" no lugar dos dois-pontos, que aqui separam os campos
	if mais.has("vai"): var g := String(mais.vai).split(","); await get_tree().create_timer(.5).timeout; tela._pede({"t": "clique", "b": 2, "x": float(g[0]), "z": float(g[1])})
	if mais.has("rapido"): tela.veloc = mais.rapido
	if mais.has("placar"): tela._pediu("placar")
	if p.size() > 3 and p[3]: var v := p[3].split(","); tela.mundo.vista = Vector3(float(v[0]), float(v[1]), float(v[2])); tela.mundo.quer = float(v[2])
	await get_tree().create_timer(float(p[2])).timeout; print("quadros/s ", Engine.get_frames_per_second(), " · desenhos ", RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME), " · pontas ", RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME), " · cpu ms ", snappedf(Performance.get_monitor(Performance.TIME_PROCESS) * 1000, .1))
	if mais.has("testar_placar"):
		var painel = tela.painel
		var lista: ScrollContainer = painel.lista_placar
		var ponto := get_viewport().get_screen_transform() * lista.get_global_rect().get_center()
		var movimento := InputEventMouseMotion.new(); movimento.position = ponto; movimento.global_position = ponto; Input.parse_input_event(movimento)
		await get_tree().process_frame
		for i in 25:
			var roda := InputEventMouseButton.new(); roda.position = ponto; roda.global_position = ponto; roda.button_index = MOUSE_BUTTON_WHEEL_DOWN; roda.pressed = true; Input.parse_input_event(roda)
			var fim_roda := roda.duplicate() as InputEventMouseButton; fim_roda.pressed = false; Input.parse_input_event(fim_roda)
		await get_tree().create_timer(.4).timeout
		print("Rolagem: ", lista.scroll_vertical, " de ", lista.get_v_scroll_bar().max_value - lista.get_v_scroll_bar().page)
		get_viewport().get_texture().get_image().save_png(saida)
		await _clica(_letra(painel.placar, "Fechar"))
		await get_tree().create_timer(.3).timeout
		print("Fechou por clique: ", not painel.placar.visible)
		tela._pediu("placar"); await get_tree().create_timer(.4).timeout
		print("Reabriu: ", painel.placar.visible)
		var tecla := InputEventKey.new(); tecla.keycode = KEY_ESCAPE; tecla.pressed = true; Input.parse_input_event(tecla)
		await get_tree().create_timer(.4).timeout
		print("Fechou com Esc: ", not painel.placar.visible)
	else: get_viewport().get_texture().get_image().save_png(saida)
	Dados.pref.jogo = antes

var net := {}         # a partida online que acabou de começar

func abrir(nome: String) -> void:
	# A partida conserva o ritmo original. Os menus não precisam redesenhar a cada atualização do monitor.
	var limite_menu := mini(limite_original, FPS_MENU) if limite_original > 0 else FPS_MENU
	var fps: int = Dados.pref.video.fps
	if limite_original > 0: fps = mini(fps, limite_original) if fps > 0 else limite_original
	Engine.max_fps = fps if nome == "partida" else limite_menu
	if nome == "menu": Rede.sair()
	if tela: remove_child(tela); tela.queue_free()
	tela = {"menu": TelaMenu, "sala": TelaSala, "enciclopedia": TelaEnciclopedia, "partida": TelaPartida}[nome].new(); if tela is TelaPartida: tela.opcoes = net if net else Dados.partida(); net = {}
	fundo.visible = not tela is TelaPartida
	tela.ir.connect(abrir); add_child(tela)

func _unhandled_input(e: InputEvent) -> void:
	if e.is_action_pressed("ui_cancel") and tela and not tela is TelaMenu and not tela is TelaPartida: abrir("menu")
	elif e is InputEventKey and e.pressed and e.keycode == KEY_F11: DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_WINDOWED if DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN else DisplayServer.WINDOW_MODE_FULLSCREEN)
