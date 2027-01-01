class_name TelaSala
extends Control
## A sala: aqui se escolhe o jogo, a raça e os times, e se vê quem está em cada lugar. "Começar" abre a partida.
## Ligada ao servidor (Rede.sala), quem criou mexe nas opções e os outros dão o pronto; sem internet, tudo fica neste computador.
signal ir(tela: String)
const MAX := 16
const PRONTOS := ["pimpa", "castelo", "elfos"]   # jogos que já abrem a partida
var S: Dictionary = Dados.sala
var palco: Palco
var lado := Estilo.coluna(10)      # as opções da partida e os lugares
var rol: ScrollContainer
var titulo_grupo := Estilo.texto("Times", 30)   # "Grupo" no Troll and Elves, que não tem times na sala
var conta := Estilo.texto("", 21, Estilo.FRACO)
var aviso := Estilo.texto("", 18, Estilo.FRACO, true)
var centro := PanelContainer.new() # raça e classe, ou o lado (Elfo ou Troll)
var quadro := Estilo.coluna(10)
var mapas := Estilo.coluna(10)
var bonus := PanelContainer.new()   # o que a raça ganha nesse jogo
var janela: ColorRect
var comeca: Button
var jogo: Dictionary
var ultima := ""
var rede := false         # ligada ao servidor
var recado := ""
var resumo := Estilo.coluna(14)
var acoes := Estilo.linha()
var times := GridContainer.new()
var cab := Estilo.linha(16)
var config := ColorRect.new()
var jogadores := PanelContainer.new()
var painel_sala := PanelContainer.new()
var escolhendo := false
var prazo := 0
var online_selecao := false

func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	var fundo := Estilo.foto(load("res://interface/fundo.webp"), true)
	fundo.modulate = Color(.18,.18,.18)
	add_child(Estilo.prende(fundo, Vector4(0,0,1,1), Vector4.ZERO))
	rede = Rede.dentro()
	if rede: _copia(); Rede.mudou.connect(_chegou); Rede.recado.connect(func(t: String): recado = t; _tudo()); Rede.manda({"t": "longe", "v": false})
	_topo(); _jogadores(); _quadro()
	for j in Dados.JOGOS: if j.id == Dados.pref.jogo: _jogo(j)

## O retrato da sala que veio do servidor vai para o mesmo lugar em que a sala deste computador fica.
func _copia() -> void:
	var m := Rede.sala; var eu := Rede.eu(); Dados.pref.jogo = m.jogo; S.dif = int(m.dif); S.bots = bool(m.get("bots", true)); var q: Dictionary = S[m.jogo]
	match m.jogo:
		"pimpa":
			q.n = int(m.n); q.mapa = m.mapa; q.unificado = m.get("unificado", false); q.times = m.equipes != null; q.meu = 0
			q.padrao = int(m.get("padrao", 2)); q.semBots = m.get("semBots", []).map(func(v): return int(v))
			if q.times: q.equipes = m.equipes.map(func(v): return int(v)); q.meu = int(eu.time) if eu.time != null else 0
		"castelo": q.n = int(m.n); q.meu = int(eu.lado)
		"elfos": q.mapa = m.mapa; q.elfos = int(m.elfos); q.trolls = int(m.trolls); q.vel = int(m.get("vel", 1)); q.meu = ["elfo", "troll", "sorte"].find(eu.lado)
	if eu.get("raca"): Dados.pref.raca = eu.raca
	if eu.get("classe"): S.classe = eu.classe

func _chegou() -> void:
	if not Rede.dentro() or not is_inside_tree(): return
	var h := JSON.stringify([Rede.sala, Rede.ligado]); if h == ultima: return
	ultima = h; recado = ""; _copia()
	if jogo.id != Dados.pref.jogo: rol.scroll_vertical = 0; for j in Dados.JOGOS: if j.id == Dados.pref.jogo: jogo = j
	if not Rede.dono():
		config.hide()
		if is_instance_valid(janela): janela.queue_free()
	if escolhendo and not online_selecao and Rede.sala.lista.size() > 1: escolhendo = false
	if Rede.sala.get("escolha", 0) > 0:
		online_selecao = true
		escolhendo = true
		prazo = Time.get_ticks_msec() + int(Rede.sala.escolha)
	elif online_selecao:
		online_selecao = false
		escolhendo = false
		if not Rede.sala.jogando: recado = "Seleção interrompida. Confira a sala antes de começar."
	_tudo()

## Muda uma opção: online, pede ao servidor, que devolve a sala nova; sem internet, faz aqui mesmo.
func _muda(m: Dictionary, aqui: Callable) -> void:
	if not rede: aqui.call(); _lado(); return
	m.merge({"t": "cfg"}); Rede.manda(m)

## Só quem criou a sala mexe nas opções; para os outros, elas aparecem apagadas.
func _so_dono(l: Array) -> void:
	if not rede: return
	for b in l:
		if b is Button: b.disabled = not Rede.dono(); b.mouse_default_cursor_shape = CURSOR_POINTING_HAND if Rede.dono() else CURSOR_ARROW; b.modulate.a = 1.0 if Rede.dono() or b.button_pressed else .5
		if b is Button and b.toggle_mode:
			if b.button_pressed: b.add_theme_stylebox_override("disabled", b.get_theme_stylebox("pressed"))
			else: b.remove_theme_stylebox_override("disabled")
		if not b is Button: _so_dono(b.get_children())

func _livre(c: Control) -> Control:
	if rede and not Rede.dono(): _so_dono([c])
	return c

func _topo() -> void:
	add_child(Estilo.prende(cab, Vector4(0,0,1,0),Vector4(36,22,-36,80)))

func _cabecalho() -> void:
	Estilo.limpar(cab)
	if escolhendo:
		cab.add_child(Estilo.cresce(Estilo.texto({"pimpa":"Escolha sua raça e classe","castelo":"Escolha sua raça","elfos":"Escolha seu lado"}[jogo.id],32)))
		cab.add_child(Estilo.texto(jogo.nome,24))
		if not online_selecao or Rede.dono(): cab.add_child(_botao("Voltar à sala", _cancelar))
		return
	cab.add_child(_botao("Voltar",func(): ir.emit("menu")))
	var nome := "Sala neste computador"
	if rede:
		for g in Rede.sala.lista:
			if g.dono: nome = "Sala de " + str(g.nome)
	cab.add_child(Estilo.texto(nome,30))
	if rede:
		cab.add_child(Estilo.texto(Rede.sala.codigo,24,Estilo.AZUL))
		cab.add_child(_botao("Copiar código",func(): DisplayServer.clipboard_set(Rede.sala.codigo); aviso.text = "Código copiado!"; aviso.show()))
	cab.add_child(Estilo.cresce(Control.new()))
	if not rede or Rede.dono(): cab.add_child(_botao("Configurar sala",config.show))

func _quadro() -> void:
	add_child(Estilo.prende(painel_sala,Vector4(0,0,0,1),Vector4(36,104,552,-32)))
	painel_sala.add_child(Estilo.rolagem(resumo))
	add_child(Estilo.prende(centro,Vector4(0,0,0,1),Vector4(36,104,746,-32)))
	add_child(Estilo.prende(bonus,Vector4(0,0,1,1),Vector4(766,104,-36,-181)))
	config.color = Color(0,0,0,.76)
	config.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	add_child(config)
	config.hide()
	var p := PanelContainer.new()
	config.add_child(Estilo.prende(p,Vector4(.5,0,.5,1),Vector4(-590,42,590,-42)))
	var corpo := Estilo.coluna(14)
	p.add_child(corpo)
	corpo.add_child(_linha("Configurações da sala",_botao("Concluir",config.hide)))
	var h := Estilo.linha(20)
	corpo.add_child(Estilo.cresce(h))
	var itens := Estilo.coluna(10)
	itens.add_child(quadro)
	itens.add_child(mapas)
	var rola := Estilo.rolagem(itens)
	rola.custom_minimum_size.x = 480
	h.add_child(rola)
	h.add_child(Estilo.cresce(Estilo.rolagem(lado)))

func _resumo() -> void:
	Estilo.limpar(resumo)
	var im := Estilo.foto(load("res://interface/capa_%s.webp" % jogo.id),true)
	im.clip_contents = true
	im.custom_minimum_size.y = 238
	resumo.add_child(im)
	resumo.add_child(Estilo.texto(jogo.nome,36))
	resumo.add_child(Estilo.risco())
	var q: Dictionary = S[jogo.id]
	var modo: String = jogo.frase
	resumo.add_child(Estilo.texto("MODO DE JOGO",17,Estilo.AZUL))
	if jogo.id == "pimpa":
		resumo.add_child(Estilo.texto("Unificado" if q.unificado else "Normal",26))
		modo = "Cada time divide uma base e suas melhorias. Os demais upgrades são individuais." if q.unificado else "Uma base por jogador."
	resumo.add_child(Estilo.texto(modo,20,Estilo.MEL,true,500))
	resumo.add_child(Estilo.risco())
	if jogo.id == "castelo":
		resumo.add_child(Estilo.texto("%d × %d" % [q.n,q.n],32))
	else:
		var h := Estilo.linha(20)
		var mapa := Estilo.foto(load("res://interface/mapa_%s.png" % q.mapa))
		mapa.texture_filter = TEXTURE_FILTER_NEAREST
		mapa.custom_minimum_size = Vector2(178,155)
		h.add_child(mapa)
		var dados := Estilo.coluna()
		dados.alignment = BoxContainer.ALIGNMENT_CENTER
		dados.add_child(Estilo.texto("MAPA",17,Estilo.AZUL))
		dados.add_child(Estilo.texto(_mapa()[1] if jogo.id=="elfos" else ("1 × 1" if q.mapa=="x1" else q.mapa),26,Estilo.TINTA,true))
		dados.add_child(Estilo.texto("%d %s · %d %s" % [q.elfos,"elfo" if q.elfos==1 else "elfos",q.trolls,"troll" if q.trolls==1 else "trolls"] if jogo.id=="elfos" else "%d bases" % _bases(q.mapa),20))
		h.add_child(Estilo.cresce(dados))
		resumo.add_child(h)
	resumo.add_child(Estilo.risco())
	if jogo.id == "elfos": resumo.add_child(_linha("Velocidade", Estilo.texto("%dx" % q.vel, 20, Estilo.AZUL)))
	resumo.add_child(_linha("Computadores",Estilo.texto(["Manso","Normal","Bravo","Mogador"][S.dif] if S.bots else "Desligados",20,Estilo.AZUL)))

func _marcado() -> void:
	Estilo.limpar(quadro)
	var h := Estilo.linha(8)
	quadro.add_child(h)
	h.add_child(Estilo.cresce(Estilo.texto(jogo.nome, 26)))
	if not rede or Rede.dono():
		var b := _botao("Alterar jogo", _escolhe_jogo)
		b.custom_minimum_size.x = 146
		h.add_child(b)
	var im := Estilo.foto(load("res://interface/capa_%s.webp" % jogo.id), true)
	im.custom_minimum_size.y = 192 if jogo.id == "pimpa" else 220
	im.clip_contents = true
	quadro.add_child(im)
	if jogo.id != "pimpa": quadro.add_child(Estilo.texto(jogo.frase,18,Estilo.MEL,true))

## A janela com os três jogos. Fecha ao escolher, no Cancelar, no Esc ou clicando fora.
func _escolhe_jogo() -> void:
	if is_instance_valid(janela): return
	janela = ColorRect.new(); janela.color = Color(0, 0, 0, .5); janela.set_anchors_and_offsets_preset(PRESET_FULL_RECT); add_child(janela); janela.gui_input.connect(func(e: InputEvent): if e is InputEventMouseButton and e.pressed: janela.queue_free())
	var p := PanelContainer.new(); janela.add_child(Estilo.prende(p, Vector4(.5, .5, .5, .5), Vector4(-590, -235, 590, 235))); var c := Estilo.coluna(14); p.add_child(c); var h := Estilo.linha(); c.add_child(h); h.add_child(Estilo.cresce(Estilo.texto("Escolha o jogo", 32))); h.add_child(_botao("Cancelar", func(): janela.queue_free())); var l := Estilo.linha(14); c.add_child(Estilo.cresce(l))
	for j in Dados.JOGOS:
		var b := Estilo.bloco("vaga", "sel"); b.toggle_mode = true; b.set_pressed_no_signal(j.id == jogo.id); b.pressed.connect(func(): janela.queue_free(); _pede_jogo(j)); var d := Estilo.coluna(6); var im := Estilo.foto(load("res://interface/capa_%s.webp" % j.id), true); im.clip_contents = true; b.custom_minimum_size.y = 330; d.add_child(Estilo.cresce(im)); d.add_child(Estilo.texto(j.nome, 27))
		var f := Estilo.texto(j.frase if j.id in PRONTOS else "Ainda está sendo feito.", 18, Estilo.MEL, true); f.custom_minimum_size.y = 50; f.vertical_alignment = VERTICAL_ALIGNMENT_TOP; d.add_child(f); Estilo.dentro(b, d, 14, 4); l.add_child(Estilo.cresce(b))

func _unhandled_key_input(e: InputEvent) -> void:
	if not e.is_action_pressed("ui_cancel"): return
	if is_instance_valid(janela): janela.queue_free()
	elif config.visible: config.hide()
	else: return
	get_viewport().set_input_as_handled()

func _pede_jogo(j: Dictionary) -> void:
	if j.id == jogo.id: return
	if rede: Rede.manda({"t": "jogo", "jogo": j.id})
	else: _jogo(j)

func _bonus() -> void:
	Estilo.limpar(bonus); var c := Estilo.coluna(8); var r := {}; var id: String = ["elfo", "troll", "elfo"][_meu()] if jogo.id == "elfos" else Dados.pref.raca
	for o in Dados.lados(jogo.id): if o.id == id: r = o
	if jogo.id == "elfos" and _meu() == 2: r = {"nome": "Elfo ou Troll", "rosto": "elfo", "bonus": Dados.lados("elfos").map(func(o): return o.bonus[0])}
	var topo := Estilo.linha(12)
	c.add_child(topo)
	if palco.get_parent(): palco.get_parent().remove_child(palco)
	palco.custom_minimum_size = Vector2(202,192)
	palco.size_flags_vertical = SIZE_SHRINK_BEGIN
	topo.add_child(palco)
	var ficha := Estilo.coluna(5)
	topo.add_child(Estilo.cresce(ficha))
	ficha.add_child(Estilo.texto(r.nome if jogo.id == "elfos" else "Bônus de raça · " + r.nome, 21))
	_atributos(ficha,r)
	if jogo.id == "pimpa":
		for k in r.grupos[0].itens:
			if k.id != S.classe: continue
			ficha.add_child(Estilo.texto("Bônus de classe · " + k.nome,21))
			_atributos(ficha,k)
			r = r.duplicate()
			r.bonus = r.bonus + [{"t":"Classe · "+k.nome,"n":k.bonus.n,"x":k.bonus.x,"c":k.bonus.get("c",""),"mod":k.mods[1]}]
	else:
		ficha.add_child(Estilo.texto(Dados.LADOS[_meu()][2] if jogo.id == "elfos" else r.frase, 19, Estilo.MEL, true))
	if jogo.id == "castelo": ficha.add_child(Estilo.texto("O time vota no castelo e nas defesas ao iniciar a partida.",18,Estilo.AZUL,true))
	if jogo.id == "elfos" and _meu()==0:
		r = r.duplicate()
		r.bonus = r.bonus + [Dados.lados("elfos")[1].bonus[1]]
	_detalhes(c,r)
	bonus.add_child(Estilo.rolagem(c))

func _atributos(c: VBoxContainer,r: Dictionary) -> void:
	if r.has("muda"):
		var g := GridContainer.new(); g.columns = 2; g.add_theme_constant_override("h_separation", 6); g.add_theme_constant_override("v_separation", 6); c.add_child(g)
		for m in r.muda:
			var p := PanelContainer.new(); p.add_theme_stylebox_override("panel", Estilo.placa("vaga", 8)); var l := Estilo.linha(4); p.add_child(l); var n := Estilo.texto(m[0], 16); n.clip_text = true; n.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS; l.add_child(Estilo.cresce(n)); l.add_child(Estilo.texto(m[1], 18, Color("#91dfae") if m[2] == 1 else Color("#ff9281"))); g.add_child(Estilo.cresce(p, true, false))

func _detalhes(c: VBoxContainer,r: Dictionary) -> void:
	for b in r.bonus:
		var p := PanelContainer.new(); p.add_theme_stylebox_override("panel", Estilo.placa("vaga", 10)); var l := Estilo.linha(10); p.add_child(l); var im: TextureRect = Estilo.foto(Dados.mini(b.mod)) if b.has("mod") else Painel.icone(b.ic, "#d09010", 44); im.custom_minimum_size = Vector2(66, 60) if b.has("mod") else Vector2(44, 44); im.size_flags_vertical = SIZE_SHRINK_CENTER; l.add_child(im)
		var d := Estilo.coluna(1); l.add_child(Estilo.cresce(d)); d.add_child(Estilo.texto(b.t, 16, Estilo.AZUL)); d.add_child(Estilo.texto(b.n, 20))
		if b.c and jogo.id != "pimpa": d.add_child(Estilo.texto(b.c, 17, Estilo.AZUL, true))
		d.add_child(Estilo.texto(b.x, 18, Estilo.MEL, true))
		if b.c and jogo.id == "pimpa": d.add_child(Estilo.texto(b.c, 15, Estilo.AZUL, true))
		c.add_child(p)

func _jogadores() -> void:
	add_child(Estilo.prende(jogadores,Vector4(0,0,1,1),Vector4(572,104,-36,-172)))
	var c := Estilo.coluna(14)
	jogadores.add_child(c)
	var h := Estilo.linha()
	h.add_child(titulo_grupo)
	h.add_child(Estilo.cresce(conta))
	h.add_child(acoes)
	c.add_child(h)
	times.add_theme_constant_override("h_separation",14)
	times.add_theme_constant_override("v_separation",14)
	rol = Estilo.rolagem(times)
	c.add_child(Estilo.cresce(rol))
	aviso.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	aviso.max_lines_visible = 2
	add_child(Estilo.prende(aviso,Vector4(0,1,1,1),Vector4(572,-172,-36,-118)))
	comeca = Estilo.botao("Começar partida", _comecar, "verde", 29)
	add_child(Estilo.prende(comeca,Vector4(0,1,1,1),Vector4(572,-117,-36,-32)))

func _jogo(j: Dictionary) -> void:
	jogo = j; Dados.pref.jogo = j.id; Dados.guardar(); rol.scroll_vertical = 0; _tudo()

func _tudo() -> void:
	_cabecalho()
	jogadores.visible = not escolhendo
	painel_sala.visible = not escolhendo
	centro.visible = escolhendo
	bonus.visible = escolhendo
	comeca.offset_left = 766 if escolhendo else 572
	aviso.offset_left = comeca.offset_left
	if escolhendo:
		config.hide()
		if not palco: palco = Palco.new()
		_bonus()
		_centro()
		_modelo()
		_confirmacao()
	else:
		_marcado()
		_lado()

## ---- quem está em cada lugar ----
## Um grupo por time: {nome, cor, n (lugares)}. No cada um por si e no Troll and Elves, um grupo só, sem nome.
func _grupos() -> Array:
	var q: Dictionary = S[jogo.id]
	match jogo.id:
		"castelo": return [{"nome": "Time azul", "cor": "#2563eb", "n": q.n}, {"nome": "Time vermelho", "cor": "#d42a1f", "n": q.n}]
		"elfos": return [{"nome": "", "cor": "", "n": q.elfos + q.trolls}]   # o lado se escolhe depois do Começar
	if not q.times: return [{"nome": "", "cor": "", "n": q.n}]
	var l := []
	for i in q.equipes.size(): l.append({"nome": "Time %d" % (i + 1), "cor": Dados.CORES[i], "n": q.equipes[i]})
	return l

func _meu() -> int: return 0 if jogo.id == "pimpa" and not S.pimpa.times else int(S[jogo.id].meu)

func _entrar(i: int) -> void:
	if rede: Rede.manda({"t": "perfil", "time": i} if jogo.id == "pimpa" else {"t": "perfil", "lado": i if jogo.id == "castelo" else Dados.LADOS[i][0]}); return
	S[jogo.id].meu = i; _tudo()

func _modo_unificado(v: bool) -> void:
	_muda({"unificado": v}, func():
		var q: Dictionary = S.pimpa
		q.unificado = v
		if v:
			if not q.times: q.equipes = [2, 2]; q.meu = 0; q.padrao = 2; q.semBots = []
			q.times = true; q.padrao = mini(q.padrao, 4)
			q.equipes = q.equipes.map(func(n): return mini(n, 4))
		elif q.equipes.reduce(func(a, b): return a + b, 0) > MAX:
			q.times = false; q.meu = 0; q.padrao = 2; q.semBots = []; q.equipes = [2, 2]; q.n = _bases(q.mapa)
	)

func _tamanhos(q: Dictionary) -> void:
	var opcoes := []
	var limite := 4 if q.unificado else floori(float(MAX) / q.equipes.size())
	var minimo := 1
	for i in q.equipes.size(): minimo = maxi(minimo, _gente(i).size())
	for v in range(1, limite + 1): opcoes.append([v, str(v)])
	var igual: bool = q.equipes.min() == q.equipes.max()
	var botoes := _escolha(opcoes, q.equipes[0] if igual else 0, func(v):
		_muda({"tamanho": v}, func(): q.padrao = v; q.equipes.fill(v)))
	_livre(botoes)
	for b in botoes.get_children():
		b.custom_minimum_size.x = 44 if limite > 4 else 62
		b.tooltip_text = "Aplicar a todos os times"
		if b.get_index() + 1 < minimo: Estilo.desliga(b); b.tooltip_text = "Já há mais jogadores em um dos times."
	if limite > 5:
		lado.add_child(Estilo.texto("Tamanho dos times", 20))
		lado.add_child(botoes)
	else: lado.add_child(_linha("Tamanho dos times", botoes))

func _bots_time(i: int, completa: bool) -> void:
	_muda({"botTime": i, "completa": completa}, func():
		if completa: S.pimpa.semBots.erase(i)
		else: S.pimpa.semBots.append(i))

func _tirar_time(i: int) -> void:
	_muda({"tira": i}, func():
		var q: Dictionary = S.pimpa
		q.equipes.remove_at(i)
		q.semBots = q.semBots.filter(func(t): return t != i).map(func(t): return t - 1 if t > i else t)
		if q.meu >= i: q.meu = maxi(0, q.meu - 1))

func _lado() -> void:
	Estilo.limpar(acoes); Estilo.limpar(times); Estilo.limpar(mapas); Estilo.limpar(lado); var q: Dictionary = S[jogo.id]; var gs := _grupos(); var total := 0
	for g in gs: total += int(g.n)
	titulo_grupo.text = "Grupo" if jogo.id == "elfos" else "Times"
	conta.text = "%d de %d" % [Rede.sala.lista.size(), total] if rede else "%d lugares" % total
	if jogo.id == "pimpa":
		var modos := _escolha([[false, "Normal"], [true, "Unificado"]], q.unificado, _modo_unificado)
		mapas.add_child(Estilo.texto("Modos", 24))
		mapas.add_child(_livre(modos))
		if rede and Rede.sala.lista.size() > MAX: Estilo.desliga(modos.get_child(0))
		mapas.add_child(Estilo.texto("Base e melhorias em comum. Até 4 por time." if q.unificado else "Uma base por jogador.", 17, Estilo.MEL, true))
		var bases: int = gs.size() if q.unificado else total
		if not rede and bases > _bases(q.mapa): for b in Dados.BASES: if b[2] >= bases: q.mapa = b[0]; break
	mapas.add_child(Estilo.texto("Tamanho dos times" if jogo.id == "castelo" else "Mapa", 24))
	if jogo.id == "pimpa":
		_mapas(Dados.BASES.map(func(b): return [b[0], b[1], "%d bases" % b[2], b[2] >= (gs.size() if q.unificado else total if q.times else Rede.sala.lista.size() if rede else 1)]), q.mapa, 2, func(k): _muda({"mapa": k}, func(): q.mapa = k; q.n = _bases(k)))
		if not q.unificado: lado.add_child(_livre(_escolha([[false, "Cada um por si"], [true, "Times"]], q.times, func(v): _muda({"times": v}, func(): q.times = v))))
		if q.times:
			_tamanhos(q)
			var h := Estilo.linha(8); acoes.add_child(h); var cria := _botao("Criar time", func(): _muda({"cria": true}, func(): q.equipes.append(q.padrao if q.unificado else mini(q.padrao, MAX - total))), "Mais um time na partida"); h.add_child(Estilo.cresce(cria)); h.add_child(Estilo.cresce(_botao("Sortear", _sortear, "Põe cada pessoa num time sorteado")))
			h.visible = not rede or Rede.dono(); if (gs.size() if q.unificado else total) >= MAX: Estilo.desliga(cria)
		else: lado.add_child(_linha("Quantos jogam", _livre(_passo(q.n, maxi(2, Rede.sala.lista.size() if rede else 0), MAX, func(v): _muda({"n": v}, func(): q.n = v)))))
	elif jogo.id == "castelo": mapas.add_child(_livre(_escolha([[1, "1 x 1"], [2, "2 x 2"], [3, "3 x 3"]], q.n, func(v): _muda({"n": v}, func(): q.n = v))))
	else: _mapas(Dados.MAPAS.map(func(m): return [m[0], m[1], "%s, até %d Elfos" % [m[2], m[3]], true]), q.mapa, 2, func(k): _muda({"mapa": k}, func(): q.mapa = k; q.elfos = _mapa()[4]))
	lado.add_child(_linha("Computador completa", _livre(_escolha([[true, "Sim"], [false, "Não"]], S.bots, func(v): _muda({"bots": v}, func(): S.bots = v; S.pimpa.semBots = [])))))
	var forca := _escolha([[0, "Manso"], [1, "Normal"], [2, "Bravo"], [3, "Mogador"]], S.dif, func(v): _muda({"dif": v}, func(): S.dif = v)); for b in forca.get_children(): b.custom_minimum_size.x = 82
	lado.add_child(_linha("Dificuldade", _livre(forca)))
	lado.get_child(-1).visible = S.bots
	lado.add_child(Estilo.risco())
	if jogo.id == "elfos":
		var gente := _gente(0).size()
		lado.add_child(_linha("Elfos", _livre(_passo(q.elfos, maxi(1, gente - q.trolls), _mapa()[3], func(v): _muda({"elfos": v}, func(): q.elfos = v)))))
		lado.add_child(_linha("Trolls", _livre(_passo(q.trolls, clampi(gente - q.elfos, 1, 2), 2, func(v): _muda({"trolls": v}, func(): q.trolls = v)))))
		lado.add_child(_linha("Velocidade", _livre(_escolha([[1, "1x"], [2, "2x"], [4, "4x"]], q.vel, func(v): _muda({"vel": v}, func(): q.vel = v)))))
		lado.add_child(Estilo.texto(["", "Ouro e madeira no ritmo normal.", "Todos ganham o dobro de ouro e madeira, e o Troll começa com 300 de ouro.", "", "Todos ganham 4 vezes mais ouro e madeira, e o Troll começa com 800 de ouro."][q.vel], 17, Estilo.MEL, true))
	times.columns = 2 if jogo.id == "pimpa" and q.times else 1
	_resumo()
	for i in gs.size(): _time(gs, i, total)
	if not rede: comeca.get_meta("letra").text = "Começar partida"
	var vale: bool = S.bots and jogo.id in PRONTOS; aviso.text = "Falta adversário: deixe o computador completar." if jogo.id in PRONTOS else "A partida deste jogo ainda está sendo feita."
	if rede: vale = _estado(vale)
	elif vale and jogo.id == "pimpa" and q.times and not range(gs.size()).any(func(i): return i != q.meu and not q.semBots.has(i)):
		vale = false; aviso.text = "Ative os bots de pelo menos um time adversário."
	elif vale: aviso.text = "Só contra o computador. " + Dados.sem_rede if Dados.sem_rede else ""
	if recado: aviso.text = recado
	if not aviso.text: aviso.text = "A seguir, cada jogador escolhe seu personagem."
	aviso.visible = true; comeca.disabled = not vale; comeca.modulate.a = 1.0 if vale else .55

## Online: o que o botão grande faz e o que falta para começar. Devolve se ele pode ser apertado.
func _estado(vale: bool) -> bool:
	var m := Rede.sala; var eu := Rede.eu(); var letra: Label = comeca.get_meta("letra"); letra.text = "Começar partida" if eu.dono else "Cancelar pronto" if eu.pronto else "Estou pronto"
	if not Rede.ligado: aviso.text = "A conexão caiu. Tentando voltar…"; return false
	if m.jogando: aviso.text = "A partida ainda está rolando. Espere ela acabar."; return false
	if not jogo.id in PRONTOS: return false
	if not eu.dono:
		var d: Array = m.lista.filter(func(g): return g.dono); aviso.text = "Dê o pronto quando escolher tudo." if not eu.pronto else "Esperando %s começar." % (d[0].nome if d else "quem criou a sala"); return true
	if jogo.id == "elfos" and m.lista.size() == 1 and S.bots:
		aviso.text = "Mande o código para os amigos, ou comece contra o computador."
		return true
	if jogo.id == "elfos" and not m.pode and not S.bots:
		aviso.text = "Sem computador, a partida precisa de pelo menos duas pessoas."
		return false
	if not m.pode: aviso.text = "Falta adversário: chame um amigo ou ative bots em outro time."; return false
	var faltam: Array = m.lista.filter(func(g): return not g.pronto or g.longe or not g.on).map(func(g): return g.nome); aviso.text = "Falta o pronto de " + ", ".join(faltam) + "." if faltam else "Mande o código para os amigos, ou comece contra o computador." if m.lista.size() == 1 else ""; return faltam.is_empty()

func _cancelar() -> void:
	if online_selecao: Rede.manda({"t":"cancelar"})
	else:
		escolhendo = false
		_tudo()

func _process(_delta: float) -> void:
	if escolhendo and online_selecao and Rede.dentro(): _confirmacao()

func _confirmacao() -> void:
	var ok: bool = online_selecao and Rede.eu().get("confirmou",false)
	comeca.disabled = ok or (online_selecao and not Rede.ligado)
	comeca.modulate.a = .65 if comeca.disabled else 1.0
	comeca.get_meta("letra").text = "Aguardando os outros jogadores" if ok else {"pimpa":"Confirmar raça e classe","castelo":"Confirmar raça","elfos":"Confirmar lado"}[jogo.id]
	aviso.show()
	aviso.text = "Confirme para começar a partida."
	if online_selecao:
		var n := 0
		for g in Rede.sala.lista:
			if g.confirmou: n += 1
		aviso.text = "%d de %d confirmaram   ·   %d s" % [n,Rede.sala.lista.size(),maxi(0,ceili((prazo-Time.get_ticks_msec())/1000.0))]
		if not Rede.ligado: aviso.text = "Reconectando…"

func _comecar() -> void:
	if escolhendo:
		if online_selecao:
			Rede.manda({"t":"confirmar"})
			return
		if rede and (Rede.sala.lista.size() > 1 or not Rede.dono()):
			escolhendo = false
			_tudo()
			return
		if rede: Rede.manda({"t":"longe","v":true})
		ir.emit("partida")
	elif rede and not Rede.dono(): Rede.manda({"t":"pronto","v":not Rede.eu().pronto})
	elif rede and (Rede.sala.lista.size() > 1 or not Rede.dono()): Rede.manda({"t":"comecar"})
	else:
		escolhendo = true
		_tudo()

## As pessoas de um time, na ordem da sala.
func _gente(i: int) -> Array:
	if not rede: return []
	return Rede.sala.lista.filter(func(g): return jogo.id == "pimpa" and (not S.pimpa.times or g.time == i) or jogo.id == "castelo" and int(g.lado) == i or jogo.id == "elfos")

func _time(gs: Array, i: int, total: int) -> void:
	var g: Dictionary = gs[i]; var q: Dictionary = S[jogo.id]; var eu: bool = jogo.id == "elfos" or i == _meu(); var c := Estilo.coluna(5)
	if g.nome:
		var h := Estilo.linha(10); var cor := ColorRect.new(); cor.color = Color(g.cor); cor.custom_minimum_size = Vector2(12, 34); cor.size_flags_vertical = SIZE_SHRINK_CENTER; h.add_child(cor); h.add_child(Estilo.cresce(Estilo.texto(g.nome, 23)))
		var piso := 1
		if jogo.id == "pimpa":
			if S.bots:
				var fechado: bool = q.semBots.has(i)
				var bot := _botao("Sem bots" if fechado else "Com bots", _bots_time.bind(i, fechado), "Ativar ou desativar os computadores só neste time")
				bot.custom_minimum_size.x = 108; h.add_child(_livre(bot))
			h.add_child(_livre(_passo(g.n, maxi(piso, _gente(i).size()), 4 if q.unificado else g.n + MAX - total, func(v): _muda({"lugares": [i, v]}, func(): q.equipes[i] = v))))
			if gs.size() > 2: var x := _botao("×", _tirar_time.bind(i), "Tirar o " + g.nome); x.custom_minimum_size.x = 48; h.add_child(_livre(x))
		if jogo.id != "castelo": lado.add_child(h)
		else: h.queue_free()
		var titulo := Estilo.linha()
		var faixa := ColorRect.new()
		faixa.custom_minimum_size = Vector2(5,36)
		faixa.color = Color(g.cor)
		titulo.add_child(faixa)
		titulo.add_child(Estilo.cresce(Estilo.texto(g.nome,22)))
		if eu: titulo.add_child(Estilo.texto("Seu time",18,Estilo.AZUL))
		elif _gente(i).size() < g.n: titulo.add_child(_botao("Entrar",_entrar.bind(i)))
		c.add_child(titulo)
	var gente := _gente(i)
	for k in maxi(int(g.n), gente.size()):
		if k < gente.size(): c.add_child(_pessoa(gente[k])); continue
		var meu := eu and k == 0 and not rede
		if meu:
			var p := PanelContainer.new(); p.add_theme_stylebox_override("panel", Estilo.placa("vs", 8)); p.custom_minimum_size.y = 41; var h := Estilo.linha(10); p.add_child(h); var f := _cara(); f.custom_minimum_size = Vector2(30, 27); h.add_child(f); h.add_child(Estilo.cresce(Estilo.texto(Dados.pref.nome if Dados.pref.nome else "Peão", 21))); h.add_child(Estilo.texto("você ", 18, Estilo.FRACO)); c.add_child(p)
		else:
			var b := Estilo.bloco("vaga"); b.custom_minimum_size.y = 39; var h := Estilo.linha(8); h.add_child(Estilo.cresce(Estilo.texto("Computador" if S.bots and not (jogo.id == "pimpa" and q.times and q.semBots.has(i)) else "Lugar livre", 19, Estilo.FRACO))); Estilo.dentro(b, h, 12, 0); c.add_child(b)
			if g.nome and not eu: b.tooltip_text = "Entrar: " + g.nome; b.pressed.connect(_entrar.bind(i))
			else: b.disabled = true; b.add_theme_stylebox_override("disabled", Estilo.placa("vaga")); b.mouse_default_cursor_shape = CURSOR_ARROW
	var cartao := PanelContainer.new()
	cartao.add_theme_stylebox_override("panel",Estilo.placa("cinza",10,.68))
	cartao.add_child(c)
	times.add_child(Estilo.cresce(cartao,true,false))

## O personagem só se escolhe depois do Começar: na sala, todos têm o mesmo desenho.
func _cara() -> Control: return Painel.icone("dupla","#ffffff",24)

func _duvida(tam: int) -> Label:
	var l := Estilo.texto("?", tam, Estilo.FRACO); l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; return l

## Os mapas, com o desenho de cada um: [chave, nome, tamanho, cabe todo mundo].
func _mapas(l: Array, atual: String, colunas: int, acao: Callable) -> void:
	var g := _grade(colunas); var bg := ButtonGroup.new()
	for m in l:
		var b := Estilo.bloco("vaga", "sel"); b.button_group = bg; b.set_pressed_no_signal(m[0] == atual); b.pressed.connect(func(): acao.call(m[0])); b.tooltip_text = "%s: %s" % [m[1], m[2]]; var im := Estilo.foto(load("res://interface/mapa_%s.png" % m[0])); im.texture_filter = TEXTURE_FILTER_NEAREST; b.custom_minimum_size.y = 128 if jogo.id == "pimpa" else 124
		if jogo.id == "pimpa":
			var c := Estilo.coluna(2); c.add_child(Estilo.cresce(im)); var n := Estilo.texto(m[1], 19); n.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; c.add_child(n); Estilo.dentro(b, c, 8, 2)
		else:
			var h := Estilo.linha(8); im.custom_minimum_size.x = 74; h.add_child(im); var t := Estilo.coluna(0); t.alignment = BoxContainer.ALIGNMENT_CENTER; h.add_child(Estilo.cresce(t)); t.add_child(Estilo.texto(m[1], 17, Estilo.TINTA, true)); t.add_child(Estilo.texto(m[2].split(",")[0], 15, Estilo.FRACO)); Estilo.dentro(b, h, 8, 2)
		g.add_child(Estilo.cresce(b, true, false))
	mapas.add_child(_livre(g))
	for i in l.size(): if not l[i][3]: var b: Button = g.get_child(i); b.disabled = true; b.modulate.a = .5; b.tooltip_text = "Não cabem todos neste mapa."

func _bases(k: String) -> int:
	for b in Dados.BASES: if b[0] == k: return b[2]
	return 4

## Uma pessoa da sala online: nome e como ela está.
func _pessoa(g: Dictionary) -> Control:
	var minha: bool = g == Rede.eu(); var p := PanelContainer.new(); p.add_theme_stylebox_override("panel", Estilo.placa("vs" if minha else "vaga", 8)); p.custom_minimum_size.y = 41; var h := Estilo.linha(10); p.add_child(h)
	var f := _cara(); f.custom_minimum_size = Vector2(30, 27); h.add_child(f); var n := Estilo.texto(g.nome, 21); n.clip_text = true; n.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS; h.add_child(Estilo.cresce(n))
	var e := "caiu" if not g.on else "jogando" if g.longe else "criou a sala" if g.dono else "pronto" if g.pronto else "escolhendo"; h.add_child(Estilo.texto(("você · " if minha else "") + e + " ", 17, Color("#91dfae") if e == "pronto" else Estilo.FRACO)); return p

func _sortear() -> void:
	if rede: Rede.manda({"t": "cfg", "mistura": true}); return
	var n: int = S.pimpa.equipes.size(); S.pimpa.meu = (int(S.pimpa.meu) + randi_range(1, n - 1)) % n; _lado()

## ---- peças ----
func _botao(s: String, acao: Callable, dica := "") -> Button:
	var b := Estilo.botao(s, acao, "cinza", 19); b.custom_minimum_size = Vector2(Estilo.fonte().get_string_size(s,0,-1,19).x + 28,40); b.tooltip_text = dica; return b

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

## ---- à esquerda, em cima: raça e classe, ou o lado ----
func _mapa() -> Array:
	for m in Dados.MAPAS: if m[0] == S.elfos.mapa: return m
	return Dados.MAPAS[0]

func _opcao(nome: String, img: Control, selecionado: bool, acao: Callable, altura: int, vertical := false) -> Button:
	var bot := Estilo.bloco("vaga","sel")
	bot.set_pressed_no_signal(selecionado)
	bot.custom_minimum_size.y = altura
	var grupo: BoxContainer = Estilo.coluna(4) if vertical else Estilo.linha(6)
	img.custom_minimum_size.x = maxf(64,img.custom_minimum_size.x)
	grupo.add_child(Estilo.cresce(img,vertical,true))
	var l := Estilo.texto(nome,19)
	if vertical: l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	grupo.add_child(l)
	Estilo.dentro(bot,grupo,9,0)
	bot.pressed.connect(func():
		bot.set_pressed_no_signal(selecionado)
		if not selecionado and not (online_selecao and Rede.eu().get("confirmou",false)): acao.call())
	return bot

func _perfil(d: Dictionary) -> void:
	if rede:
		Rede.manda(d.merged({"t":"perfil"}))
		return
	if d.has("raca"): Dados.pref.raca = d.raca; Dados.guardar()
	if d.has("classe"): S.classe = d.classe
	_tudo()

func _centro() -> void:
	Estilo.limpar(centro)
	var c := Estilo.coluna(14)
	centro.add_child(Estilo.rolagem(c))
	if jogo.id == "elfos":
		c.add_child(Estilo.texto("Escolha seu lado",28))
		for i in 3:
			var o: Array = Dados.LADOS[i]
			var f: Control = Estilo.foto(Dados.mini([o[3],0])) if o[3] else _duvida(48)
			f.custom_minimum_size.x = 144
			var b := _opcao(o[1],f,i==_meu(),_entrar.bind(i),194)
			b.tooltip_text = o[2]
			c.add_child(b)
		if online_selecao:
			var pedem: int = _gente(0).filter(func(g): return g.lado == "troll").size(); var vagas := int(S.elfos.trolls)
			c.add_child(Estilo.texto("Querem ser Troll: %d. %s: %d. Se houver gente demais, o jogo sorteia." % [pedem, "Vaga" if vagas == 1 else "Vagas", vagas], 18, Estilo.MEL, true))
		return
	var castle: bool = jogo.id == "castelo"
	var r := Dados.raca(Dados.pref.raca)
	c.add_child(_titulo("Raça",r.nome))
	var grid := _grade(3)
	c.add_child(grid)
	for o in Dados.racas:
		var foto := Estilo.foto(Dados.mini([Dados.ROSTOS[o.id][0],0]))
		var bot := _opcao(o.nome,foto,r.id==o.id,_perfil.bind({"raca":o.id}),208 if castle else 91,castle)
		grid.add_child(Estilo.cresce(bot))
	if castle: return
	c.add_child(Estilo.risco())
	for o in Dados.lados("pimpa"):
		if o.id != r.id: continue
		var g := _grade(3)
		for k in o.grupos[0].itens:
			if k.id == S.classe: c.add_child(_titulo("Classe",k.nome))
			var bot := _opcao(k.nome,Estilo.foto(Dados.mini(k.mods[1])),S.classe==k.id,_perfil.bind({"classe":k.id}),91)
			bot.tooltip_text = k.texto
			g.add_child(Estilo.cresce(bot))
		c.add_child(g)

func _grade(colunas: int) -> GridContainer:
	var g := GridContainer.new(); g.columns = colunas; g.add_theme_constant_override("h_separation", 6); g.add_theme_constant_override("v_separation", 6); return g

func _titulo(a: String, b: String) -> HBoxContainer:
	var h := Estilo.linha(14); h.add_child(Estilo.texto(a, 27)); var f := Estilo.texto(b, 18, Estilo.FRACO); f.clip_text = true; f.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS; f.tooltip_text = b; f.mouse_filter = MOUSE_FILTER_STOP; f.size_flags_vertical = SIZE_FILL; h.add_child(Estilo.cresce(f, true, false)); return h

func _modelo() -> void:
	var m := "druida" if _meu() == 0 else "brigao"; var vermelho := false
	if jogo.id == "pimpa": m = "pm_%s_%s_2" % [Dados.pref.raca, S.classe]
	elif jogo.id == "castelo": m = Dados.ROSTOS[Dados.pref.raca][0]; vermelho = _meu() == 1
	palco.mostrar("res://blocos/%s.blo" % m, "parado", 0, false, vermelho)
