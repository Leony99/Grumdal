class_name TelaSala
extends Control
## A sala: aqui se escolhe o jogo, a raça e os times, e se vê quem está em cada lugar. "Começar" abre a partida.
## Ligada ao servidor (Rede.sala), quem criou mexe nas opções e os outros dão o pronto; sem internet, tudo fica neste computador.
signal ir(tela: String)
const MAX := 16
const PRONTOS := ["pimpa", "castelo", "elfos"]   # jogos que já abrem a partida
var S: Dictionary = Dados.sala
var palco := Palco.new()
var lado := Estilo.coluna(10)      # as opções da partida e os lugares
var rol: ScrollContainer
var conta := Estilo.texto("", 21, Estilo.FRACO)
var aviso := Estilo.texto("", 18, Estilo.FRACO, true)
var centro := PanelContainer.new() # raça e classe, ou o lado (Elfo ou Troll)
var marcado := PanelContainer.new() # o jogo da sala e o mapa
var quadro := Estilo.coluna(10)
var mapas := Estilo.coluna(10)
var bonus := PanelContainer.new()   # o que a raça ganha nesse jogo
var janela: ColorRect
var comeca: Button
var jogo: Dictionary
var ultima := ""
var rede := false         # ligada ao servidor
var recado := ""

func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	add_child(Estilo.prende(Estilo.foto(load("res://interface/fundo.webp"), true), Vector4(0,0,1,1), Vector4.ZERO))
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
		"elfos": q.mapa = m.mapa; q.elfos = int(m.elfos); q.trolls = int(m.trolls); q.meu = ["elfo", "troll", "sorte"].find(eu.lado)
	if eu.get("raca"): Dados.pref.raca = eu.raca
	if eu.get("classe"): S.classe = eu.classe

func _chegou() -> void:
	if not Rede.dentro() or not is_inside_tree(): return
	var h := JSON.stringify([Rede.sala, Rede.ligado]); if h == ultima: return
	ultima = h; recado = ""; _copia()
	if jogo.id != Dados.pref.jogo: rol.scroll_vertical = 0; for j in Dados.JOGOS: if j.id == Dados.pref.jogo: jogo = j
	if not Rede.dono() and is_instance_valid(janela): janela.queue_free()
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
	var h := Estilo.linha(14); add_child(Estilo.prende(h, Vector4(0, 0, 1, 0), Vector4(24, 20, -488, 88))); h.add_child(Estilo.botao("Voltar", func(): ir.emit("menu"))); h.add_child(Estilo.texto("  Sala " + Rede.sala.codigo if rede else "  Sala neste computador", 44, Estilo.CLARO)); var cp := Estilo.botao("Copiar código", Callable(), "cinza", 21); h.add_child(cp); cp.visible = rede
	cp.pressed.connect(func(): DisplayServer.clipboard_set(Rede.sala.codigo); cp.get_meta("letra").text = "Copiado!"; await get_tree().create_timer(1.5).timeout; if is_instance_valid(cp): cp.get_meta("letra").text = "Copiar código")

func _quadro() -> void:
	var e := Estilo.coluna(12)
	add_child(Estilo.prende(e, Vector4(0,0,0,1), Vector4(24,104,580,-24)))
	e.add_child(centro)
	e.add_child(Estilo.cresce(bonus))
	for p in [centro, bonus, marcado]: p.add_theme_stylebox_override("panel", Estilo.placa("painel", 14))
	add_child(Estilo.prende(marcado, Vector4(1,0,1,1), Vector4(-462,104,-24,-24)))
	var direita := Estilo.coluna(12)
	marcado.add_child(direita)
	direita.add_child(quadro)
	direita.add_child(Estilo.risco())
	direita.add_child(mapas)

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
	if e.is_action_pressed("ui_cancel") and is_instance_valid(janela): janela.queue_free(); get_viewport().set_input_as_handled()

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
	palco.custom_minimum_size = Vector2(146,152)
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
			c.add_child(Estilo.texto(k.bonus.n + " · " + k.bonus.x, 17, Estilo.AZUL, true))
	else:
		ficha.add_child(Estilo.texto(Dados.LADOS[_meu()][2] if jogo.id == "elfos" else r.frase, 19, Estilo.MEL, true))
	_detalhes(c,r)
	bonus.add_child(Estilo.rolagem(c))

func _atributos(c: VBoxContainer,r: Dictionary) -> void:
	if r.has("muda"):
		var g := GridContainer.new(); g.columns = 2; g.add_theme_constant_override("h_separation", 6); g.add_theme_constant_override("v_separation", 6); c.add_child(g)
		for m in r.muda:
			var p := PanelContainer.new(); p.add_theme_stylebox_override("panel", Estilo.placa("vaga", 8)); var l := Estilo.linha(4); p.add_child(l); var n := Estilo.texto(m[0], 16); n.clip_text = true; n.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS; l.add_child(Estilo.cresce(n)); l.add_child(Estilo.texto(m[1], 18, Color("#2f7a24") if m[2] == 1 else Color("#a02c1c"))); g.add_child(Estilo.cresce(p, true, false))

func _detalhes(c: VBoxContainer,r: Dictionary) -> void:
	for b in r.bonus:
		var p := PanelContainer.new(); p.add_theme_stylebox_override("panel", Estilo.placa("vaga", 10)); var l := Estilo.linha(10); p.add_child(l); var im: TextureRect = Estilo.foto(Dados.mini(b.mod)) if b.has("mod") else Painel.icone(b.ic, "#d09010", 44); im.custom_minimum_size = Vector2(66, 60) if b.has("mod") else Vector2(44, 44); im.size_flags_vertical = SIZE_SHRINK_CENTER; l.add_child(im)
		var d := Estilo.coluna(1); l.add_child(Estilo.cresce(d)); d.add_child(Estilo.texto(b.t, 15, Estilo.FRACO)); d.add_child(Estilo.texto(b.n, 20))
		if b.c and jogo.id != "pimpa": d.add_child(Estilo.texto(b.c, 17, Estilo.AZUL, true))
		d.add_child(Estilo.texto(b.x, 16, Estilo.MEL, true))
		if b.c and jogo.id == "pimpa": d.add_child(Estilo.texto(b.c, 15, Estilo.AZUL, true))
		c.add_child(p)

func _jogadores() -> void:
	var p := PanelContainer.new(); add_child(Estilo.prende(p, Vector4(0, 0, 1, 1), Vector4(596, 104, -478, -24))); var c := Estilo.coluna(10); p.add_child(c); var h := Estilo.linha(); h.add_child(Estilo.cresce(Estilo.texto("Jogadores", 30))); h.add_child(conta); c.add_child(h); rol = Estilo.rolagem(lado); c.add_child(Estilo.cresce(rol))
	aviso.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	c.add_child(aviso)
	comeca = Estilo.botao("Começar", _comecar, "verde", 32)
	comeca.custom_minimum_size.y = 78
	c.add_child(comeca)

func _jogo(j: Dictionary) -> void:
	jogo = j; Dados.pref.jogo = j.id; Dados.guardar(); rol.scroll_vertical = 0; _tudo()

func _tudo() -> void:
	_marcado(); _bonus(); _centro(); _lado(); _modelo()

## ---- quem está em cada lugar ----
## Um grupo por time: {nome, cor, n (lugares)}. No cada um por si, um grupo só, sem nome.
func _grupos() -> Array:
	var q: Dictionary = S[jogo.id]
	match jogo.id:
		"castelo": return [{"nome": "Time azul", "cor": "#2563eb", "n": q.n}, {"nome": "Time vermelho", "cor": "#d42a1f", "n": q.n}]
		"elfos": return [{"nome": "Elfos", "cor": "#1f9d3a", "n": q.elfos}, {"nome": "Trolls", "cor": "#d8342c", "n": q.trolls}] + ([{"nome": "Tanto faz", "cor": "#8b9a91", "n": 0}] if q.meu == 2 or _gente(2) else [])
	if not q.times: return [{"nome": "", "cor": "", "n": q.n}]
	var l := []
	for i in q.equipes.size(): l.append({"nome": "Time %d" % (i + 1), "cor": Dados.CORES[i], "n": q.equipes[i]})
	return l

func _meu() -> int: return 0 if jogo.id == "pimpa" and not S.pimpa.times else int(S[jogo.id].meu)

func _entrar(i: int) -> void:
	if rede: Rede.manda({"t": "perfil", "time": i} if jogo.id == "pimpa" else {"t": "perfil", "lado": i if jogo.id == "castelo" else Dados.LADOS[i][0]}); return
	S[jogo.id].meu = i; _bonus(); _centro(); _lado(); _modelo()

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
	Estilo.limpar(mapas); Estilo.limpar(lado); var q: Dictionary = S[jogo.id]; var gs := _grupos(); var total := 0
	for g in gs: total += int(g.n)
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
			var h := Estilo.linha(8); lado.add_child(h); var cria := _botao("Criar time", func(): _muda({"cria": true}, func(): q.equipes.append(q.padrao if q.unificado else mini(q.padrao, MAX - total))), "Mais um time na partida"); h.add_child(Estilo.cresce(cria)); h.add_child(Estilo.cresce(_botao("Sortear", _sortear, "Põe cada pessoa num time sorteado")))
			_livre(h); if (gs.size() if q.unificado else total) >= MAX: Estilo.desliga(cria)
		else: lado.add_child(_linha("Quantos jogam", _livre(_passo(q.n, maxi(2, Rede.sala.lista.size() if rede else 0), MAX, func(v): _muda({"n": v}, func(): q.n = v)))))
	elif jogo.id == "castelo": mapas.add_child(_livre(_escolha([[1, "1 x 1"], [2, "2 x 2"], [3, "3 x 3"]], q.n, func(v): _muda({"n": v}, func(): q.n = v))))
	else: _mapas(Dados.MAPAS.map(func(m): return [m[0], m[1], "%s, até %d Elfos" % [m[2], m[3]], true]), q.mapa, 2, func(k): _muda({"mapa": k}, func(): q.mapa = k; q.elfos = _mapa()[4]))
	lado.add_child(_linha("Computador completa", _livre(_escolha([[true, "Sim"], [false, "Não"]], S.bots, func(v): _muda({"bots": v}, func(): S.bots = v; S.pimpa.semBots = [])))))
	var forca := _escolha([[0, "Manso"], [1, "Normal"], [2, "Bravo"], [3, "Mogador"]], S.dif, func(v): _muda({"dif": v}, func(): S.dif = v)); for b in forca.get_children(): b.custom_minimum_size.x = 82
	lado.add_child(_linha("Dificuldade", _livre(forca)))
	lado.get_child(-1).visible = S.bots
	lado.add_child(Estilo.risco())
	for i in gs.size(): _time(gs, i, total)
	var vale: bool = S.bots and jogo.id in PRONTOS; aviso.text = "Falta adversário: deixe o computador completar." if jogo.id in PRONTOS else "A partida deste jogo ainda está sendo feita."
	if rede: vale = _estado(vale)
	elif vale and jogo.id == "pimpa" and q.times and not range(gs.size()).any(func(i): return i != q.meu and not q.semBots.has(i)):
		vale = false; aviso.text = "Ative os bots de pelo menos um time adversário."
	elif vale: aviso.text = "Só contra o computador. " + Dados.sem_rede if Dados.sem_rede else ""
	if recado: aviso.text = recado
	aviso.visible = aviso.text != ""; comeca.disabled = not vale; comeca.modulate.a = 1.0 if vale else .55

## Online: o que o botão grande faz e o que falta para começar. Devolve se ele pode ser apertado.
func _estado(vale: bool) -> bool:
	var m := Rede.sala; var eu := Rede.eu(); var letra: Label = comeca.get_meta("letra"); letra.text = "Começar" if eu.dono else "Cancelar pronto" if eu.pronto else "Estou pronto"
	if not Rede.ligado: aviso.text = "A conexão caiu. Tentando voltar…"; return false
	if m.jogando: aviso.text = "A partida ainda está rolando. Espere ela acabar."; return false
	if not jogo.id in PRONTOS: return false
	if not eu.dono:
		var d: Array = m.lista.filter(func(g): return g.dono); aviso.text = "Dê o pronto quando escolher tudo." if not eu.pronto else "Esperando %s começar." % (d[0].nome if d else "quem criou a sala"); return true
	if jogo.id == "elfos" and m.lista.size() == 1 and S.bots:
		aviso.text = "Mande o código para os amigos, ou comece contra o computador."
		return true
	if jogo.id == "elfos" and not m.pode and not S.bots:
		aviso.text = "Sem computador, precisa de gente nos dois lados. Também vale escolher Tanto faz."
		return false
	if not m.pode: aviso.text = "Falta adversário: chame um amigo ou ative bots em outro time."; return false
	var faltam: Array = m.lista.filter(func(g): return not g.pronto or g.longe or not g.on).map(func(g): return g.nome); aviso.text = "Falta o pronto de " + ", ".join(faltam) + "." if faltam else "Mande o código para os amigos, ou comece contra o computador." if m.lista.size() == 1 else ""; return faltam.is_empty()

func _comecar() -> void:
	if not rede: ir.emit("partida"); return
	var eu := Rede.eu()
	if not eu.dono: Rede.manda({"t": "pronto", "v": not eu.pronto})
	elif Rede.sala.lista.size() > 1: Rede.manda({"t": "comecar"})
	else: Rede.manda({"t": "longe", "v": true}); ir.emit("partida")   # sozinho na sala: joga aqui mesmo, e a sala continua aberta

## As pessoas de um time, na ordem da sala.
func _gente(i: int) -> Array:
	if not rede: return []
	return Rede.sala.lista.filter(func(g): return jogo.id == "pimpa" and (not S.pimpa.times or g.time == i) or jogo.id == "castelo" and int(g.lado) == i or jogo.id == "elfos" and g.lado == Dados.LADOS[i][0])

func _time(gs: Array, i: int, total: int) -> void:
	var g: Dictionary = gs[i]; var q: Dictionary = S[jogo.id]; var eu := i == _meu(); var c := Estilo.coluna(5)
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
		elif jogo.id == "elfos":
			if i == 0: h.add_child(_livre(_passo(g.n, piso, _mapa()[3], func(v): _muda({"elfos": v}, func(): q.elfos = v))))
			elif i == 1: h.add_child(_livre(_passo(g.n, piso, 2, func(v): _muda({"trolls": v}, func(): q.trolls = v))))
		c.add_child(h)
	var gente := _gente(i)
	var lugares := int(g.n)   # quem está no "Tanto faz" ocupa lugar de Elfo até o sorteio
	if jogo.id == "elfos": lugares = 1 if i == 2 and not rede else lugares - (_gente(2).size() if rede else int(q.meu == 2)) if i == 0 else lugares
	for k in maxi(lugares, gente.size()):
		if k < gente.size(): c.add_child(_pessoa(gente[k], i)); continue
		var meu := eu and k == 0 and not rede
		if meu:
			var p := PanelContainer.new(); p.add_theme_stylebox_override("panel", Estilo.placa("vs", 8)); p.custom_minimum_size.y = 52; var h := Estilo.linha(10); p.add_child(h); var f := _cara(i, Dados.pref.raca); f.custom_minimum_size = Vector2(38, 36); h.add_child(f); h.add_child(Estilo.cresce(Estilo.texto(Dados.pref.nome if Dados.pref.nome else "Peão", 21))); h.add_child(Estilo.texto("você ", 18, Estilo.FRACO)); c.add_child(p)
		else:
			var b := Estilo.bloco("vaga"); b.custom_minimum_size.y = 46; var h := Estilo.linha(8); h.add_child(Estilo.cresce(Estilo.texto("Computador" if S.bots and not (jogo.id == "pimpa" and q.times and q.semBots.has(i)) else "Lugar livre", 19, Estilo.FRACO))); Estilo.dentro(b, h, 12, 0); c.add_child(b)
			if g.nome and not eu: h.add_child(Estilo.texto("Entrar", 18, Estilo.AZUL)); b.tooltip_text = "Entrar: " + g.nome; b.pressed.connect(_entrar.bind(i))
			else: b.disabled = true; b.add_theme_stylebox_override("disabled", Estilo.placa("vaga")); b.mouse_default_cursor_shape = CURSOR_ARROW
	lado.add_child(c)

## O rosto de quem ocupa o lugar; quem deixou para o sorteio não tem rosto ainda.
func _cara(i: int, raca: String) -> Control:
	if jogo.id != "elfos": return Estilo.foto(Dados.rosto(raca))
	if i < 2: return Estilo.foto(Dados.rosto(Dados.LADOS[i][0]))
	return _duvida(27)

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

## Uma pessoa da sala online: rosto da raça, nome e como ela está.
func _pessoa(g: Dictionary, i: int) -> Control:
	var minha: bool = g == Rede.eu(); var p := PanelContainer.new(); p.add_theme_stylebox_override("panel", Estilo.placa("vs" if minha else "vaga", 8)); p.custom_minimum_size.y = 52; var h := Estilo.linha(10); p.add_child(h)
	var f := _cara(i, g.get("raca", "")); f.custom_minimum_size = Vector2(38, 36); h.add_child(f); var n := Estilo.texto(g.nome, 21); n.clip_text = true; n.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS; h.add_child(Estilo.cresce(n))
	var e := "caiu" if not g.on else "jogando" if g.longe else "criou a sala" if g.dono else "pronto" if g.pronto else "escolhendo"; h.add_child(Estilo.texto(("você · " if minha else "") + e + " ", 17, Color("#2f7a24") if e == "pronto" else Estilo.FRACO)); return p

func _sortear() -> void:
	if rede: Rede.manda({"t": "cfg", "mistura": true}); return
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

## ---- à esquerda, em cima: raça e classe, ou o lado ----
func _mapa() -> Array:
	for m in Dados.MAPAS: if m[0] == S.elfos.mapa: return m
	return Dados.MAPAS[0]

func _centro() -> void:
	Estilo.limpar(centro); var c := Estilo.coluna(8); centro.add_child(c); var g := ButtonGroup.new(); var l := _grade({"elfos": 3, "castelo": 5, "pimpa": 9}[jogo.id])
	if jogo.id == "elfos":
		var eu := _meu(); c.add_child(_titulo("Seu lado: " + Dados.LADOS[eu][1], Dados.LADOS[eu][2])); c.add_child(l)
		for i in 3:
			var o: Array = Dados.LADOS[i]; var b := Estilo.bloco("vaga", "sel"); b.button_group = g; b.set_pressed_no_signal(i == eu); b.tooltip_text = o[2]; b.pressed.connect(_entrar.bind(i)); b.custom_minimum_size.y = 128; var h := Estilo.coluna(4)
			var f: Control = Estilo.foto(Dados.mini([o[3], 0])) if o[3] else _duvida(44); h.add_child(Estilo.cresce(f)); var n := Estilo.texto(o[1], 21); n.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; h.add_child(n); Estilo.dentro(b, h, 8, 4); l.add_child(Estilo.cresce(b))
			if i == 1 and rede and eu != 1 and _gente(1).size() >= int(S.elfos.trolls): b.disabled = true; b.modulate.a = .5; b.tooltip_text = "Já tem gente em todos os lugares de Troll."
		return
	var r := Dados.raca(Dados.pref.raca); c.add_child(_titulo("Raça · " + r.nome, r.frase)); c.add_child(l)
	for o in Dados.racas: var b := Estilo.bloco("vaga", "sel"); b.button_group = g; b.custom_minimum_size.y = 62; b.tooltip_text = o.nome; b.set_pressed_no_signal(o.id == r.id); b.pressed.connect(func(): Dados.pref.raca = o.id; Dados.guardar(); Rede.manda({"t": "perfil", "raca": o.id}); _tudo()); Estilo.dentro(b, Estilo.foto(Dados.rosto(o.id)), 8, 4); l.add_child(Estilo.cresce(b))
	if jogo.id != "pimpa": return
	var ks: Array = []; var k := {}
	for o in Dados.lados("pimpa"): if o.id == r.id: ks = o.grupos[0].itens
	for i in ks: if i.id == S.classe: k = i
	c.add_child(_titulo("Classe · " + k.nome, k.texto)); var l2 := _grade(ks.size()); c.add_child(l2); var g2 := ButtonGroup.new()
	for i in ks: var b := Estilo.bloco("vaga", "sel"); b.button_group = g2; b.custom_minimum_size.y = 62; b.tooltip_text = i.nome; b.set_pressed_no_signal(i.id == S.classe); b.pressed.connect(func(): S.classe = i.id; Rede.manda({"t": "perfil", "classe": i.id}); _centro(); _bonus(); _modelo()); Estilo.dentro(b, Estilo.foto(Dados.mini(i.mods[1])), 4, 2); l2.add_child(Estilo.cresce(b))

func _grade(colunas: int) -> GridContainer:
	var g := GridContainer.new(); g.columns = colunas; g.add_theme_constant_override("h_separation", 6); g.add_theme_constant_override("v_separation", 6); return g

func _titulo(a: String, b: String) -> HBoxContainer:
	var h := Estilo.linha(14); h.add_child(Estilo.texto(a, 27)); var f := Estilo.texto(b, 18, Estilo.FRACO); f.clip_text = true; f.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS; f.tooltip_text = b; f.mouse_filter = MOUSE_FILTER_STOP; f.size_flags_vertical = SIZE_FILL; h.add_child(Estilo.cresce(f, true, false)); return h

func _modelo() -> void:
	var m := "ent" if _meu() == 0 else "brigao"; var vermelho := false
	if jogo.id == "pimpa": m = "pm_%s_%s_2" % [Dados.pref.raca, S.classe]
	elif jogo.id == "castelo": m = Dados.ROSTOS[Dados.pref.raca][0]; vermelho = _meu() == 1
	palco.mostrar("res://blocos/%s.blo" % m, "parado", 0, false, vermelho)
