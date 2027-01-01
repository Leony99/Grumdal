extends ColorRect
## Edição local até Aplicar. Só o volume tem prévia imediata.
signal fechada
var base: String = Dados.pref.graficos
var video: Dictionary = Dados.pref.video.duplicate()
var volume: int = Dados.pref.volume
var mudo: bool = Dados.pref.mudo
var paginas := Estilo.coluna(13)
var aba := 0
var abas: Array[Button] = []
var escolhas := {}
var estado := Estilo.texto("",19,Estilo.AZUL)
var valor := Estilo.texto("",24,Estilo.AZUL)
var fps := SpinBox.new()
var volume_slider := HSlider.new()
var teste := AudioStreamPlayer.new()
var rolagem: ScrollContainer

func _ready() -> void:
	color = Color(0.015,0.02,0.025,.77)
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	var painel := PanelContainer.new()
	add_child(Estilo.prende(painel,Vector4(.5,.5,.5,.5),Vector4(-487,-397,487,397)))
	painel.add_theme_stylebox_override("panel", Estilo.placa("painel",28))
	var coluna := Estilo.coluna(18)
	painel.add_child(coluna)
	var topo := Estilo.linha()
	coluna.add_child(topo)
	topo.add_child(Estilo.cresce(Estilo.texto("Configurações",34)))
	topo.add_child(Estilo.texto("Esc para fechar",17,Estilo.FRACO))
	var faixa := Estilo.linha(8)
	coluna.add_child(faixa)
	for i in 2:
		var b := Estilo.botao(["Vídeo","Som"][i], _abrir.bind(i),"cinza",22,"sel")
		b.custom_minimum_size.y = 52
		abas.append(b)
		faixa.add_child(Estilo.cresce(b))
	rolagem = Estilo.rolagem(paginas)
	coluna.add_child(Estilo.cresce(rolagem))
	coluna.add_child(Estilo.risco())
	var rodape := Estilo.linha(12)
	coluna.add_child(rodape)
	rodape.add_child(Estilo.botao("Restaurar padrões",_restaurar,"cinza",19))
	rodape.add_child(Estilo.cresce(Control.new()))
	rodape.add_child(Estilo.botao("Cancelar",_cancelar,"cinza",20))
	rodape.add_child(Estilo.botao("Aplicar",_salvar,"verde",21))
	add_child(teste)
	teste.stream = preload("res://sons/ouro.wav")
	teste.volume_db = linear_to_db(.55)
	fps.min_value = 15
	fps.max_value = 360
	fps.step = 1
	fps.custom_minimum_size = Vector2(140,46)
	fps.value_changed.connect(func(v: float):
		if fps.editable:
			video.fps = int(v)
			_atualizar())
	var trilho := Estilo.placa("vaga",4)
	var cheio := Estilo.placa("verde",4)
	volume_slider.add_theme_stylebox_override("slider",trilho)
	for estado_barra in ["grabber_area","grabber_area_highlight"]:
		volume_slider.add_theme_stylebox_override(estado_barra,cheio)
	volume_slider.min_value = 0
	volume_slider.max_value = 100
	volume_slider.step = 1
	volume_slider.custom_minimum_size = Vector2(430,48)
	volume_slider.value_changed.connect(func(v: float):
		volume = int(v)
		mudo = volume == 0
		_atualizar())
	_abrir(0)

func _linha(titulo: String, controle: Control) -> void:
	var h := Estilo.linha(16)
	h.add_child(Estilo.cresce(Estilo.texto(titulo,21)))
	h.add_child(controle)
	paginas.add_child(h)

func _grupo(chave: String, itens: Array, largura := 470) -> HBoxContainer:
	var h := Estilo.linha(6)
	h.custom_minimum_size.x = largura
	escolhas[chave] = []
	for i in itens.size():
		var b := Estilo.botao(itens[i],_mudar.bind(chave,i),"cinza",19,"sel")
		b.custom_minimum_size = Vector2(85,46)
		h.add_child(Estilo.cresce(b))
		escolhas[chave].append(b)
	return h

func _abrir(i: int) -> void:
	aba = i
	for j in abas.size(): abas[j].set_pressed_no_signal(i==j)
	# Estes controles persistem ao alternar de aba.
	for c in [estado,fps,volume_slider,valor]:
		if c.get_parent(): c.get_parent().remove_child(c)
	Estilo.limpar(paginas)
	escolhas.clear()
	rolagem.scroll_vertical = 0
	if i == 0:
		var titulo := Estilo.linha()
		titulo.add_child(Estilo.cresce(Estilo.texto("Predefinição",23)))
		titulo.add_child(estado)
		paginas.add_child(titulo)
		paginas.add_child(_grupo("perfil",Luz.PERFIS))
		paginas.add_child(Estilo.risco())
		var limite := Estilo.linha(10)
		limite.add_child(_grupo("limite",["Sem limite","Limitar"],320))
		limite.add_child(fps)
		_linha("FPS na partida",limite)
		_linha("Suavização de bordas (MSAA)",_grupo("msaa",Luz.MSAA))
		_linha("Resolução das sombras",_grupo("sombras",Luz.SOMBRAS))
		for item in [["ssao","Oclusão ambiente"],["brilho","Brilho"],["ssil","Iluminação indireta nos menus"]]:
			_linha(item[1],_grupo(item[0],["Desligado","Ligado"]))
		paginas.add_child(Estilo.texto("Fora da partida, o limite continua em 15 FPS para economizar GPU.",18,Estilo.FRACO,true))
	else:
		paginas.add_child(Estilo.texto("Volume do jogo",24))
		var h := Estilo.linha(22)
		h.add_child(Estilo.cresce(volume_slider))
		valor.custom_minimum_size.x = 74
		h.add_child(valor)
		paginas.add_child(h)
		paginas.add_child(Estilo.risco())
		_linha("Som",_grupo("som",["Silenciado","Ligado"]))
		var ouvir := Estilo.botao("Testar som",teste.play.bind(0.0),"bot",20)
		_linha("Ouça o efeito de coleta de ouro",ouvir)
		paginas.add_child(Estilo.texto("O volume vale para os três jogos. Use Aplicar para salvar.",18,Estilo.FRACO,true))
	_atualizar()

func _mudar(chave: String, i: int) -> void:
	match chave:
		"perfil":
			base = Luz.PERFIS[i]
			video = Luz.padrao(base)
		"limite": video.fps = maxi(15,int(fps.value)) if i else 0
		"som":
			mudo = i == 0
			if not mudo and volume == 0: volume = 50
		"msaa","sombras": video[chave] = i
		_: video[chave] = i == 1
	_atualizar()

func _atualizar() -> void:
	var indice := Luz.PADROES.find(video)
	estado.text = "Personalizado" if indice == -1 else Luz.PERFIS[indice]
	fps.editable = video.fps > 0
	fps.modulate.a = 1.0 if fps.editable else .45
	if fps.editable: fps.set_value_no_signal(video.fps)
	elif fps.value <= 15: fps.set_value_no_signal(60)
	volume_slider.set_value_no_signal(volume)
	valor.text = "%d%%" % volume
	var atual := {"perfil":indice,"limite":int(fps.editable),"som":int(not mudo and volume>0)}
	for k in escolhas:
		var n := int(atual[k]) if atual.has(k) else int(video[k])
		for j in escolhas[k].size(): escolhas[k][j].set_pressed_no_signal(j==n)
	Dados.aplicar_som(volume,mudo)

func _restaurar() -> void:
	if aba == 0:
		base = "Equilibrado"
		video = Luz.padrao(base)
	else:
		volume = 100
		mudo = false
	_atualizar()

func _salvar() -> void:
	if fps.is_inside_tree() and fps.editable: fps.apply()
	Dados.pref.video = video.duplicate()
	var idx := Luz.PADROES.find(video)
	Dados.pref.graficos = Luz.PERFIS[idx] if idx>=0 else base
	Dados.pref.volume = volume
	Dados.pref.mudo = mudo
	Dados.guardar()
	Luz.configurar(get_viewport(),video)
	fechada.emit()
	queue_free()

func _cancelar() -> void:
	Dados.aplicar_som(Dados.pref.volume,Dados.pref.mudo)
	fechada.emit()
	queue_free()

func _input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel"):
		get_viewport().set_input_as_handled()
		_cancelar()

func _exit_tree() -> void:
	for c in [estado,fps,volume_slider,valor]:
		if not c.get_parent(): c.free()
