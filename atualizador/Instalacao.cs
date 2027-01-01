using System;
using System.IO;
using System.IO.Compression;
using System.Linq;
using System.Collections.Generic;
using System.Net;
using System.Text;
using System.Text.RegularExpressions;
using System.Security.Cryptography;
using System.Diagnostics;
using System.Web.Script.Serialization;
using Microsoft.Win32;

public class Pacote { public string nome, sha256; public long tam; }
public class Versao { public string versao, notas; public Pacote[] arquivos, site; }

static class Instalacao {
    static string J(params string[] partes) { return Path.Combine(partes); }
    static string Recurso(string nome) {
        using (var f = new StreamReader(typeof(Instalacao).Assembly.GetManifestResourceStream(nome)))
            return f.ReadToEnd().Trim();
    }
    static readonly string Motor = Recurso("godot.sha256").Split(' ')[0];
#if TESTE
    static readonly string Site = Environment.GetEnvironmentVariable("GRUMDAL_TESTE_SITE");
    static readonly string Perfil = Environment.GetEnvironmentVariable("GRUMDAL_TESTE_RAIZ");
    static readonly string Registro = @"Software\GrumdalTestes\" + Path.GetFileName(Perfil);
#else
    static readonly string Site = Recurso("endereco").TrimEnd('/');
    static readonly string Perfil = Environment.GetFolderPath(Environment.SpecialFolder.ApplicationData);
    const string Registro = @"Software\Grumdal";
#endif
    const string Marca = ".grumdal-instalacao";
    public static string Pasta;
    public static string Exe { get { return J(Pasta,"Grumdal.exe"); } }
    static string Dados { get { return J(Pasta,"dados"); } }
    static string Identificador;
    static readonly Regex Nome = new Regex(@"\A[a-z0-9_-]{1,40}\.pck\z");
    static void Exige(bool ok, string erro) { if (!ok) throw new IOException(erro); }
    static void Seguro(string p) {
        for (var d = new DirectoryInfo(p); d != null; d = d.Parent)
            if (d.Exists || File.Exists(d.FullName))
                Exige((File.GetAttributes(d.FullName) & FileAttributes.ReparsePoint) == 0,
                       "Escolha uma pasta local sem links ou junções.");
    }
    static string Soma(string caminho) {
        using (var h = SHA256.Create())
        using (var f = File.OpenRead(caminho))
            return BitConverter.ToString(h.ComputeHash(f)).Replace("-","").ToLowerInvariant();
    }
    static bool Valido(string p, Pacote a) {
        if (!File.Exists(p)) return false;
        Seguro(p);
        return new FileInfo(p).Length == a.tam && Soma(p) == a.sha256;
    }
    static Versao Ler(string texto) {
        var v = new JavaScriptSerializer { MaxJsonLength = 1048576 }.Deserialize<Versao>(texto);
        Exige(v != null && Regex.IsMatch(v.versao ?? "", @"\A\d+\.\d+\.\d+\z") && v.arquivos != null &&
              v.arquivos.Length <= 150 && v.arquivos.Any(a => a.nome == "base.pck") &&
              v.arquivos.Select(a => a.nome).Distinct().Count() == v.arquivos.Length, "Versão inválida.");
        foreach (var a in v.arquivos)
            Exige(Nome.IsMatch(a.nome) && a.tam > 0 && a.tam <= 2000000000 &&
                  Regex.IsMatch(a.sha256, @"\A[a-f0-9]{64}\z"), "Pacote inválido.");
        return v;
    }
    static HttpWebResponse Abrir(string nome) {
        #if !TESTE
        Exige(new Uri(Site).Scheme == Uri.UriSchemeHttps,"Endereço de atualização inválido.");
#endif
        var r = (HttpWebRequest)WebRequest.Create(Site + "/" + nome);
        r.Timeout = 15000; r.ReadWriteTimeout = 30000; r.AllowAutoRedirect = false;
        var resposta = (HttpWebResponse)r.GetResponse();
        if (resposta.StatusCode != HttpStatusCode.OK) { resposta.Dispose(); throw new IOException("Servidor indisponível."); }
        return resposta;
    }
    public static Versao Consultar() {
        using (var r = Abrir("versao.json"))
        using (var s = r.GetResponseStream())
        using (var b = new MemoryStream()) {
            Copiar(s,b,1048576,null);
            return Ler(Encoding.UTF8.GetString(b.ToArray()));
        }
    }
    static void Copiar(Stream s, Stream d, long max, Action<int> progresso) {
        byte[] b = new byte[131072]; int n;
        while ((n = s.Read(b,0,b.Length)) > 0) {
            max -= n; Exige(max >= 0, "Arquivo maior que o esperado.");
            d.Write(b,0,n); if (progresso != null) progresso(n);
        }
    }
    public static string Destino(string caminho) {
        Exige(Path.IsPathRooted(caminho) && !caminho.StartsWith(@"\") && caminho.Length >= 3 &&
              caminho[1] == ':' && caminho[2] == '\\', "Informe um caminho local completo.");
        var d = new DirectoryInfo(caminho);
        if (!d.Name.Equals("Grumdal",StringComparison.OrdinalIgnoreCase) ||
            (d.Exists && d.EnumerateFileSystemInfos().Any())) d = new DirectoryInfo(J(d.FullName,"Grumdal"));
        Seguro(d.FullName);
        Exige(!File.Exists(d.FullName) && (!d.Exists || !d.EnumerateFileSystemInfos().Any()),
              "Já existem arquivos nessa pasta. Escolha outra.");
        Exige(d.FullName.Length < 180,"Escolha um caminho mais curto.");
        foreach (var perfil in new[]{ J(Perfil,"Grumdal"), J(Perfil,"Godot","app_userdata","Grumdal") })
            Exige(!(d.FullName+Path.DirectorySeparatorChar).StartsWith(perfil+Path.DirectorySeparatorChar,StringComparison.OrdinalIgnoreCase),
              "Essa pasta é reservada para as preferências.");
        return d.FullName;
    }
    public static void Localizar() {
        using (var k = Registry.CurrentUser.OpenSubKey(Registro)) {
            if (k == null) return;
            Pasta = k.GetValue("Pasta") as string;
            Identificador = k.GetValue("Id") as string;
        }
        if (Pasta != null && !Directory.Exists(Pasta) && Directory.Exists(Path.GetPathRoot(Pasta))) {
            Pasta = null; Identificador = null;
        }
    }
    static void VerificarPasta() {
        Seguro(Pasta); Seguro(Dados); Seguro(J(Pasta,Marca));
        Exige(!String.IsNullOrWhiteSpace(Identificador) && File.Exists(J(Pasta,Marca)) &&
              File.ReadAllText(J(Pasta,Marca)) == Identificador,
              "Não encontrei a instalação original. Confira se a unidade está conectada.");
    }
    public static Versao Instalada() {
        if (Pasta == null) return null;
        VerificarPasta();
        var f = J(Dados,"versao.json");
        if (!File.Exists(f) || !File.Exists(Exe)) return null;
        Seguro(f); Seguro(Exe);
        var v = Ler(File.ReadAllText(f));
        return Soma(Exe) == Motor && v.arquivos.All(a => Valido(J(Dados,a.nome),a)) ? v : null;
    }
    public static bool Mudou(Versao a, Versao b) {
        return a.versao != b.versao || a.arquivos.Length != b.arquivos.Length ||
            b.arquivos.Any(x => !a.arquivos.Any(y => y.nome == x.nome && y.sha256 == x.sha256));
    }
    public static void Livre() {
        foreach (var p in Process.GetProcessesByName("Grumdal")) using (p) {
            if (p.Id == Process.GetCurrentProcess().Id) continue;
            string x;
            try { x = p.MainModule.FileName; } catch { continue; }
            Exige(!String.Equals(x,Exe,StringComparison.OrdinalIgnoreCase),"Feche o jogo antes de continuar.");
        }
    }
    public static void Instalar(Versao v, string destino, Action<int,string> avisar) {
        if (Pasta == null) {
            Exige(Destino(destino) == destino,"O destino mudou. Escolha outra pasta.");
            Directory.CreateDirectory(destino);
            var id = Guid.NewGuid().ToString("N");
            using (var f = new StreamWriter(new FileStream(J(destino,Marca),FileMode.CreateNew))) f.Write(id);
            using (var k = Registry.CurrentUser.CreateSubKey(Registro)) { k.SetValue("Pasta",destino); k.SetValue("Id",id); }
            Pasta = destino; Identificador = id;
        }
        VerificarPasta(); Livre(); Directory.CreateDirectory(Dados);
        Seguro(Exe);
        bool precisa = !File.Exists(Exe) || Soma(Exe) != Motor;
        var fila = v.arquivos.Where(a => !Valido(J(Dados,a.nome),a)).ToList();
        const string pacote = "Grumdal-launcher.zip";
        if (precisa) {
            var z = v.site.Single(a => a.nome == pacote);
            Exige(z.tam > 0 && z.tam < 250000000,"Tamanho inválido.");
            fila.Insert(0,z);
        }
        long total = fila.Sum(a => a.tam), feito = 0, ultimo = -1;
        Action<int> progresso = n => {
            feito += n;
            if (feito / 250000 == ultimo) return;
            ultimo = feito / 250000;
            avisar((int)(feito * 100 / total), String.Format("{0:0.0} de {1:0.0} MB", feito/1e6,total/1e6));
        };
        foreach (var a in fila) {
            var temp = J(Dados,a.nome+".parte");
            Seguro(temp);
            if (Valido(temp,a)) { progresso((int)a.tam); continue; }
            File.Delete(temp);
            using (var r = Abrir(a.nome))
            using (var s = r.GetResponseStream())
            using (var f = new FileStream(temp,FileMode.CreateNew)) Copiar(s,f,a.tam,progresso);
            Exige(Valido(temp,a),"O download não passou na verificação. Tente novamente.");
        }
        avisar(100,"Conferindo os arquivos…");
        if (precisa) {
            var temp = Exe+".parte";
            Seguro(temp); File.Delete(temp);
            using (var z = ZipFile.OpenRead(J(Dados,pacote+".parte")))
            using (var s = z.GetEntry("Grumdal/Grumdal.exe").Open())
            using (var f = new FileStream(temp,FileMode.CreateNew)) Copiar(s,f,350000000,null);
            Exige(Soma(temp) == Motor,"O executável do jogo não passou na verificação.");
        }
        Livre();
        foreach (var a in fila.Where(q => q.nome != pacote)) Trocar(J(Dados,a.nome));
        if (precisa) { Trocar(Exe); File.Delete(J(Dados,pacote+".parte")); }
        var versao = J(Dados,"versao.json");
        Seguro(versao+".parte"); File.Delete(versao+".parte");
        using (var f = new StreamWriter(new FileStream(versao+".parte",FileMode.CreateNew)))
            f.Write(new JavaScriptSerializer().Serialize(v));
        Trocar(versao);
    }
    static void Trocar(string p) {
        Seguro(p); Seguro(p+".parte");
        if (File.Exists(p)) File.Replace(p+".parte",p,null); else File.Move(p+".parte",p);
    }
    public static void Jogar() {
        VerificarPasta(); Livre();
        Process.Start(new ProcessStartInfo(Exe,"--main-pack \""+J(Dados,"base.pck")+"\"") {
            UseShellExecute=false, WorkingDirectory=Pasta });
    }

    static void Vazia(string p) {
        if (!Directory.Exists(p)) return;
        Seguro(p);
        if (!Directory.EnumerateFileSystemEntries(p).Any()) Directory.Delete(p);
    }
    // Só percorre caches gerados pelo Godot. Nunca segue links, nem apaga a pasta escolhida como pai.
    static void Cache(string p) {
        if (!Directory.Exists(p)) return;
        Seguro(p);
        foreach (string q in Directory.GetFileSystemEntries(p)) {
            Seguro(q);
            if (Directory.Exists(q)) Cache(q); else File.Delete(q);
        }
        Vazia(p);
    }
    static void RemoverArquivos(string p, string padrao) {
        if (!Directory.Exists(p)) return;
        Seguro(p);
        foreach (string f in Directory.GetFiles(p)) {
            if (!Regex.IsMatch(Path.GetFileName(f),@"\A(?:"+padrao+@")\z")) continue;
            Seguro(f); File.Delete(f);
        }
        Vazia(p);
    }
    static void LimparPerfil(string p) {
        if (!Directory.Exists(p)) return;
        Seguro(p);
        foreach (var c in new[]{"shader_cache","objectdb_snapshots","vulkan"}) Cache(J(p,c));
        RemoverArquivos(J(p,"logs"),@"godot[^\\]*\.log");
        RemoverArquivos(J(p,"motor"),@"node\.exe|versao\.txt|(?:motor|racas|equipes|castelo|elfos|pimpa|protocolo|ponte(?:_pimpa|_castelo|_elfos)?)\.js");
        RemoverArquivos(p,@"preferencias\.json|ultima_sala\.json");
    }
    public static bool Desinstalar() {
        VerificarPasta(); Livre();
        LimparPerfil(J(Perfil,"Godot","app_userdata","Grumdal"));
        LimparPerfil(J(Perfil,"Grumdal"));
        RemoverArquivos(Dados,@"(?:(?:base|motor|node|(?:construcoes|unidades)-(?:anao|anjo|demonio|elfo|goblin|humano|mino|morto|orc|troll|te|pm))\.pck|versao\.json)(?:\.parte)?|Grumdal-launcher\.zip\.parte");
        RemoverArquivos(Pasta,@"Grumdal\.exe(?:\.parte)?");
        File.Delete(J(Pasta,Marca));
        Vazia(Pasta);
        bool limpa = !Directory.Exists(Pasta);
        using (var k = Registry.CurrentUser.OpenSubKey(Registro,true)) {
            if (k != null) { k.DeleteValue("Pasta",false); k.DeleteValue("Id",false); }
        }
        using (var k = Registry.CurrentUser.OpenSubKey(Registro))
            if (k != null && k.ValueCount == 0 && k.SubKeyCount == 0) Registry.CurrentUser.DeleteSubKey(Registro,false);
        Pasta = null;
        return limpa;
    }
}
