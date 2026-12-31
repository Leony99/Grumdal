extends Control
## Abre antes do jogo: pergunta ao servidor qual é a versão nova, baixa só os pacotes que mudaram, confere cada um e libera o Jogar.
## Pasta do jogador: Grumdal.exe, Grumdal.pck (este programa) e dados/ (versao.json, endereco.txt e os pacotes do jogo).
var pasta := ""
var minha := {"versao": "", "arquivos": []}
var nova := {}
var endereco := ""
var estado := Estilo.texto("Procurando atualização...", 22)
var detalhe := Estilo.texto("", 17, Estilo.FRACO)
var notas := Estilo.texto("", 20, Estilo.TINTA, true, 500)
var barra := ProgressBar.new()
var jogar: Button
var de_novo: Button
var web := HTTPRequest.new()
var baixados := 0
var total := 0
var atual := 0
var baixando := false

func _ready() -> void:
	theme = Estilo.tema(); pasta = OS.get_executable_path().get_base_dir().path_join("dados"); var a := OS.get_cmdline_user_args()
	for i in a.size() - 1:
		if a[i] == "--dados": pasta = a[i + 1]
	web.download_chunk_size = 1 << 20   # o padrão (64 KB por quadro) prende o download em uns 4 MB/s
	add_child(web); _tela(); minha = _ler(pasta.path_join("versao.json"), minha); _mostrar_notas(minha)
	if FileAccess.file_exists(pasta.path_join("endereco.txt")): endereco = FileAccess.get_file_as_string(pasta.path_join("endereco.txt")).strip_edges().trim_suffix("/")
	await procurar()
	if a.has("--teste"):   # para conferir sem ninguém clicando
		await get_tree().create_timer(.4).timeout; print("ESTADO ", estado.text, " | ", detalhe.text, " | jogar ", not jogar.disabled); get_viewport().get_texture().get_image().save_png(a[a.find("--teste") + 1]); get_tree().quit()

func _tela() -> void:
	var f := Estilo.foto(load("res://interface/fundo.webp"), true); f.set_anchors_and_offsets_preset(PRESET_FULL_RECT); add_child(f)
	var t := Estilo.foto(load("res://interface/letreiro.png")); t.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT; add_child(Estilo.prende(t, Vector4.ZERO, Vector4(34, 22, 600, 126)))
	var p := PanelContainer.new(); add_child(Estilo.prende(p, Vector4(0, 0, 1, 1), Vector4(36, 144, -36, -156))); var pc := Estilo.coluna(8); p.add_child(pc); pc.add_child(Estilo.texto("O que mudou", 24, Estilo.AZUL)); notas.vertical_alignment = VERTICAL_ALIGNMENT_TOP; pc.add_child(Estilo.cresce(Estilo.rolagem(notas)))
	var q := PanelContainer.new(); add_child(Estilo.prende(q, Vector4(0, 1, 1, 1), Vector4(36, -144, -36, -24))); var h := Estilo.linha(18); q.add_child(h); var e := Estilo.coluna(6); e.alignment = BoxContainer.ALIGNMENT_CENTER; h.add_child(Estilo.cresce(e)); e.add_child(estado)
	barra.custom_minimum_size.y = 16; barra.show_percentage = false
	for k in [["background", Color("#d8c8a4")], ["fill", Color("#5cb83c")]]: var s := StyleBoxFlat.new(); s.bg_color = k[1]; barra.add_theme_stylebox_override(k[0], s)
	detalhe.clip_text = true; detalhe.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS; e.add_child(barra); e.add_child(detalhe)
	de_novo = Estilo.botao("Tentar de novo", procurar, "bot", 21); de_novo.visible = false; de_novo.size_flags_vertical = SIZE_SHRINK_CENTER; h.add_child(de_novo)
	jogar = Estilo.botao("Jogar", _jogar, "verde", 34); jogar.custom_minimum_size = Vector2(210, 80); jogar.size_flags_vertical = SIZE_SHRINK_CENTER; jogar.disabled = true; h.add_child(jogar)

func _ler(p: String, senao: Dictionary) -> Dictionary:
	if not FileAccess.file_exists(p): return senao
	var d = JSON.parse_string(FileAccess.get_file_as_string(p)); return d if d is Dictionary and _valida(d) else senao

## A lista vem da internet: só vale nome simples de pacote, com tamanho e soma no formato certo.
static func _valida(d: Dictionary) -> bool:
	if not d.get("versao") is String or not d.get("arquivos") is Array: return false
	var n := RegEx.create_from_string("^[a-z0-9_-]{1,40}\\.pck$"); var s := RegEx.create_from_string("^[0-9a-f]{64}$")
	for a in d.arquivos:
		if not a is Dictionary or not a.get("nome") is String or not a.get("sha256") is String or not (a.get("tam") is float or a.get("tam") is int): return false
		if not n.search(a.nome) or not s.search(a.sha256) or a.tam < 1 or a.tam > 2.0e9: return false
	return true

func _mostrar_notas(d: Dictionary) -> void: notas.text = str(d.get("notas", "")) if d.get("notas", "") else "Nada por aqui ainda."

func _completo(d: Dictionary) -> bool:
	if d.arquivos.is_empty(): return false
	for a in d.arquivos:
		var f := FileAccess.open(pasta.path_join(a.nome), FileAccess.READ)
		if f == null or f.get_length() != int(a.tam): return false
	return true

func _fim(t: String, d := "", tentar := false) -> void:
	estado.text = t; detalhe.text = d; baixando = false; de_novo.visible = tentar; jogar.disabled = not _completo(minha); barra.value = 0 if jogar.disabled else 100

func _segura(u: String) -> bool: return u.begins_with("https://") or u.begins_with("http://127.0.0.1:") or u.begins_with("http://localhost:")

func procurar() -> void:
	de_novo.visible = false; jogar.disabled = true; estado.text = "Procurando atualização..."; detalhe.text = ""; var v: String = ("Versão " + str(minha.versao)) if minha.versao else "O jogo ainda não foi baixado."
	if endereco == "": _fim("Pronto para jogar" if _completo(minha) else "Faltam arquivos do jogo", v + ". O endereço das atualizações ainda não foi definido."); return
	if not _segura(endereco): _fim("Endereço de atualização recusado", "Ele precisa começar com https."); return
	web.download_file = ""; web.timeout = 12; web.body_size_limit = 1 << 20; web.request(endereco + "/versao.json"); var r: Array = await web.request_completed
	if r[0] != HTTPRequest.RESULT_SUCCESS or r[1] != 200: _fim("Não consegui falar com o servidor", v + (". Dá para jogar assim mesmo." if _completo(minha) else ""), true); return
	var d = JSON.parse_string((r[3] as PackedByteArray).get_string_from_utf8())
	if not d is Dictionary or not _valida(d): _fim("A resposta do servidor veio errada", v, true); return
	nova = d; _mostrar_notas(nova); await _baixar()

func _baixar() -> void:
	DirAccess.make_dir_recursive_absolute(pasta); var tenho := {}; var falta: Array = []; total = 0; baixados = 0
	for a in minha.arquivos: tenho[a.nome] = a.sha256
	for a in nova.arquivos:
		var p: String = pasta.path_join(a.nome); var f := FileAccess.open(p, FileAccess.READ); var igual: bool = f != null and f.get_length() == int(a.tam) and tenho.get(a.nome, "") == a.sha256; f = null
		if not igual: falta.append(a); total += int(a.tam)
	for i in falta.size():
		var a: Dictionary = falta[i]; var p: String = pasta.path_join(a.nome); atual = int(a.tam); baixando = true
		if FileAccess.file_exists(p + ".parte") and FileAccess.get_sha256(p + ".parte") == a.sha256: baixados += atual; continue   # veio inteiro da outra vez
		estado.text = "Baixando a versão %s (%d de %d)" % [nova.versao, i + 1, falta.size()]
		web.timeout = 0; web.body_size_limit = int(a.tam) + 1; web.download_file = p + ".parte"; web.request(endereco + "/" + a.nome); var r: Array = await web.request_completed; web.download_file = ""
		if r[0] != HTTPRequest.RESULT_SUCCESS or r[1] != 200: _apaga(p + ".parte"); _fim("O download parou no meio", "O que já baixou fica guardado.", true); return
		if FileAccess.get_sha256(p + ".parte") != a.sha256: _apaga(p + ".parte"); _fim("Um arquivo chegou com defeito", "Nada foi trocado. Tente de novo.", true); return
		baixados += atual
	# só troca quando tudo chegou inteiro
	estado.text = "Instalando..."
	for a in falta:
		var p: String = pasta.path_join(a.nome); _apaga(p)
		if DirAccess.rename_absolute(p + ".parte", p) != OK: _fim("Não consegui trocar os arquivos", "Feche o jogo e tente de novo.", true); return
	var f := FileAccess.open(pasta.path_join("versao.json"), FileAccess.WRITE); f.store_string(JSON.stringify(nova)); f = null; minha = nova
	_fim("Atualizado" if falta.size() else "Você já tem a versão mais nova", "Versão " + minha.versao)

func _apaga(p: String) -> void:
	if FileAccess.file_exists(p): DirAccess.remove_absolute(p)

func _process(_d: float) -> void:
	if baixando and total > 0:
		var n := baixados + web.get_downloaded_bytes(); barra.value = 100.0 * n / total; detalhe.text = "%.0f de %.0f MB" % [n / 1.0e6, total / 1.0e6]

func _jogar() -> void:
	var id := OS.create_process(OS.get_executable_path(), ["--main-pack", pasta.path_join("base.pck")])
	if id < 0: _fim("O jogo não abriu", "Tente de novo.", false); return
	get_tree().quit()
