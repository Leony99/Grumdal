extends Control
## Troca as telas. Com argumentos depois de "--", tira fotos e sai: serve para conferir e para gerar as miniaturas.
##   --tela menu|sala[:jogo[:time[:times]]]|enciclopedia[:raca[:item[:nivel[:jogo]]]] saida.png
##   --folha: ver fotos.gd
var tela: Control
var fundo := ColorRect.new()

func _ready() -> void:
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT); theme = Estilo.tema(); var f := fundo; f.color = Color("#8fd0f0"); f.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT); add_child(f); var a := OS.get_cmdline_user_args()
	if a.size() > 2 and a[0] == "--tela":
		for i in range(1, a.size() - 1, 2):
			var p := a[i].split(":"); if p[0] == "partida": await _filma(p, a[i + 1]); continue
			abrir(p[0]); await get_tree().process_frame
			if p[0] == "sala":   # sala:jogo:time em que entro:"times" (só no Pimp My Peon)
				for j in Dados.JOGOS: if p.size() > 1 and j.id == p[1]: tela._jogo(j)
				if p.size() > 3: Dados.sala.pimpa.times = true; Dados.sala.pimpa.equipes = [3, 2, 2]
				if p.size() > 2: tela._entrar(int(p[2]))
			elif p.size() > 1: tela.abrir(p[1], p[2] if p.size() > 2 else "", p[4] if p.size() > 4 else "base")
			if p[0] != "sala" and p.size() > 3 and p[3]: tela._mostrar(tela.item, int(p[3]))
			await get_tree().create_timer(2.2).timeout; get_viewport().get_texture().get_image().save_png(a[i + 1])
		get_tree().quit(); return
	abrir("menu")

## partida:jogo:segundos[:vista x,z,d][:chave=valor;…] — tira a foto depois de tantos segundos de jogo
func _filma(p: PackedStringArray, saida: String) -> void:
	var antes: String = Dados.pref.jogo; Dados.pref.jogo = p[1]; var mais := {}
	for q in (p[4].split(";") if p.size() > 4 else PackedStringArray()): var k := q.split("="); mais[k[0]] = int(k[1]) if k[1].is_valid_int() else k[1]
	if tela: tela.queue_free()
	var o := Dados.partida(); o.semente = 7; o.merge(mais, true); tela = TelaPartida.new(); tela.opcoes = o; fundo.visible = false; add_child(tela); Dados.pref.jogo = p[1]
	while not tela.pronto: await get_tree().process_frame
	if mais.has("cmd"): for k in String(mais.cmd).split(","): tela._comando(k)
	if mais.has("vai"): var g := String(mais.vai).split(","); await get_tree().create_timer(.5).timeout; tela._pede({"t": "clique", "b": 2, "x": float(g[0]), "z": float(g[1])})
	if mais.has("rapido"): tela.veloc = mais.rapido
	if p.size() > 3 and p[3]: var v := p[3].split(","); tela.mundo.vista = Vector3(float(v[0]), float(v[1]), float(v[2])); tela.mundo.quer = float(v[2])
	await get_tree().create_timer(float(p[2])).timeout; print("quadros/s ", Engine.get_frames_per_second(), " · desenhos ", RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME), " · pontas ", RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME), " · cpu ms ", snappedf(Performance.get_monitor(Performance.TIME_PROCESS) * 1000, .1))
	get_viewport().get_texture().get_image().save_png(saida); Dados.pref.jogo = antes

var volta := "menu"   # para onde a enciclopédia volta: a sala, quando foi aberta de lá

func abrir(nome: String) -> void:
	if tela is TelaEnciclopedia and nome == "menu": nome = volta
	if nome == "enciclopedia": volta = "sala" if tela is TelaSala else "menu"
	if tela: tela.queue_free()
	tela = {"menu": TelaMenu, "sala": TelaSala, "enciclopedia": TelaEnciclopedia, "partida": TelaPartida}[nome].new(); if tela is TelaPartida: tela.opcoes = Dados.partida()
	fundo.visible = not tela is TelaPartida
	tela.ir.connect(abrir); add_child(tela)

func _unhandled_input(e: InputEvent) -> void:
	if e.is_action_pressed("ui_cancel") and tela and not tela is TelaMenu and not tela is TelaPartida: abrir("menu")
	elif e is InputEventKey and e.pressed and e.keycode == KEY_F11: DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_WINDOWED if DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN else DisplayServer.WINDOW_MODE_FULLSCREEN)
