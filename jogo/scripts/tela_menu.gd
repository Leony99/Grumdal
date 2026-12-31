class_name TelaMenu
extends Control
## Menu inicial: dizer o nome, criar sala, entrar com código e abrir a enciclopédia. O jogo é escolhido dentro da sala.
signal ir(tela: String)
var aviso := Estilo.texto("", 20, Estilo.CLARO, true)
var nome := LineEdit.new()
var codigo := LineEdit.new()

func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT); var cen := Cenario.new(); cen.set_anchors_and_offsets_preset(PRESET_FULL_RECT); add_child(cen)
	var g := GradientTexture2D.new(); g.gradient = Gradient.new(); g.gradient.set_color(0, Color("#0c3a6ac0")); g.gradient.set_color(1, Color("#0c3a6a00")); var s := Estilo.foto(g); s.stretch_mode = TextureRect.STRETCH_SCALE; add_child(Estilo.prende(s, Vector4(0, 0, 0, 1), Vector4(0, 0, 660, 0)))
	var t := Estilo.foto(load("res://interface/letreiro.png")); t.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT; add_child(Estilo.prende(t, Vector4.ZERO, Vector4(52, 40, 780, 198)))
	var c := Estilo.coluna(14); add_child(Estilo.prende(c, Vector4.ZERO, Vector4(56, 250, 456, 760)))
	nome.placeholder_text = "Seu nome"; nome.max_length = 14; nome.text = Dados.pref.nome; codigo.placeholder_text = "Código de um amigo"; codigo.max_length = 6
	for l in [nome, codigo]: l.custom_minimum_size.y = 66; l.add_theme_font_size_override("font_size", 24)
	nome.text_submitted.connect(func(_t): _criar()); codigo.text_submitted.connect(func(_t): _entrar()); c.add_child(nome); c.add_child(_alto(Estilo.botao("Criar sala", _criar, "verde", 36), 92))
	var h := Estilo.linha(12); h.add_child(Estilo.cresce(codigo)); h.add_child(_alto(Estilo.botao("Entrar", _entrar), 72)); c.add_child(h); c.add_child(_alto(Estilo.botao("Enciclopédia", func(): ir.emit("enciclopedia"), "bot", 28), 76)); c.add_child(_alto(Estilo.botao("Sair do jogo", func(): get_tree().quit(), "cinza", 23), 64)); c.add_child(aviso)

func _alto(b: Button, h: int) -> Button: b.custom_minimum_size.y = h; return b
func _nome() -> void: Dados.pref.nome = nome.text.strip_edges() if nome.text.strip_edges() else "Peão"; Dados.guardar()
func _criar() -> void: _nome(); ir.emit("sala")
func _entrar() -> void: _nome(); aviso.text = "Entrar na sala de um amigo ainda não funciona nesta versão."
