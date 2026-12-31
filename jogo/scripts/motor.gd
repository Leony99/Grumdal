class_name Motor
extends RefCounted
## Conversa com regras/motor.js, que calcula a partida num processo à parte. Os pedidos vão por uma fila e são lidos fora da tela.
var pid := -1
var _cano: FileAccess
var _erro: FileAccess
var _linha := Thread.new()
var _sinal := Semaphore.new()
var _trava := Mutex.new()
var _vai: Array = []
var _vem: Array = []
var _fim := false
var caiu := ""
var na_fila := 0

## No jogo pronto, o motor vem dentro do pacote e é copiado para a pasta do usuário na primeira vez.
static func _arquivos() -> PackedStringArray:
	if not FileAccess.file_exists("res://motor/versao.txt"):
		var r := ProjectSettings.globalize_path("res://").path_join("../regras/motor.js").simplify_path()
		for n in ["C:/Program Files/nodejs/node.exe"]: if FileAccess.file_exists(n): return [n, r]
		return ["node", r]
	var v := FileAccess.get_file_as_string("res://motor/versao.txt"); var d := "user://motor"; var ok := FileAccess.file_exists(d + "/versao.txt") and FileAccess.get_file_as_string(d + "/versao.txt") == v
	if not ok:
		DirAccess.make_dir_recursive_absolute(d)
		for a in DirAccess.get_files_at("res://motor"):
			if a == "versao.txt" or a.ends_with(".import"): continue
			var f := FileAccess.open(d + "/" + a.trim_suffix(".bin"), FileAccess.WRITE)
			if f: f.store_buffer(FileAccess.get_file_as_bytes("res://motor/" + a)); f.close()
		var g := FileAccess.open(d + "/versao.txt", FileAccess.WRITE); g.store_string(v); g.close()
	var u := ProjectSettings.globalize_path(d)
	var node := OS.get_executable_path().get_base_dir().path_join("node") if OS.get_name() == "Linux" else u + "/node.exe"
	return [node, u + "/motor.js"]

func ligar() -> bool:
	var a := _arquivos(); var p := OS.execute_with_pipe(a[0], [a[1]]); if p.is_empty(): caiu = "O motor da partida não abriu."; return false
	pid = p.pid; _cano = p.stdio; _erro = p.stderr; _linha.start(_roda); return true

func pede(m: Dictionary) -> void:
	_trava.lock(); _vai.append(m); _trava.unlock(); na_fila += 1; _sinal.post()

func chegou() -> Array:
	_trava.lock(); var l := _vem; _vem = []; _trava.unlock(); na_fila -= l.size(); return l

func _le(n: int) -> PackedByteArray:
	var b := PackedByteArray(); var parado := 0
	while b.size() < n:
		var q := _cano.get_buffer(n - b.size())
		if q.is_empty():
			parado += 1
			if _fim or parado > 40 and not OS.is_process_running(pid): return PackedByteArray()
			OS.delay_usec(300)
		else: b.append_array(q); parado = 0
	return b

func _roda() -> void:
	while true:
		_sinal.wait(); if _fim: return
		_trava.lock(); var m: Dictionary = _vai.pop_front(); _trava.unlock()
		_cano.store_buffer((JSON.stringify(m) + "\n").to_utf8_buffer()); _cano.flush()
		var t := _le(8); var r = JSON.parse_string(_le(int(t.get_string_from_ascii())).get_string_from_utf8()) if t.size() == 8 else {"t": "erro", "erro": "O motor da partida parou."}
		_trava.lock(); _vem.append(r if r is Dictionary else {"t": "erro", "erro": "Resposta estragada."}); _trava.unlock()

func desligar() -> void:
	if pid < 0: return
	_fim = true; _sinal.post(); OS.kill(pid); _linha.wait_to_finish(); _cano = null; _erro = null; pid = -1
