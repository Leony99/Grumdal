using System;
using System.IO;
using System.Threading.Tasks;
using System.Windows.Forms;
using System.Drawing;
using System.Linq;
class Teste {
    static string raiz=Environment.GetEnvironmentVariable("GRUMDAL_TESTE_RAIZ");
    static string P(string n) { return Path.Combine(raiz,n); }
    static void Ok(bool cond,string s) {
        if (!cond) throw new Exception(s);
        File.AppendAllText(P("resultado.txt"),"ok "+s+"\n");
    }
    static void Foto(Launcher t,string nome) {
        using(var b=new Bitmap(t.Width,t.Height)) { t.DrawToBitmap(b,new Rectangle(0,0,t.Width,t.Height)); b.Save(P(nome+".png")); }
    }
    static async Task Rodar(Launcher t) {
        await t.Conferir(); await Task.Delay(200);
        Ok(t.Principal.Text=="Instalar" && !t.Remover.Enabled && t.nova!=null,"Primeira abertura");
        Foto(t,"instalar");
        string pai=P("Meus jogos – João");
        Directory.CreateDirectory(pai); File.WriteAllText(Path.Combine(pai,"foto.txt"),"pessoal");
        var d=Instalacao.Destino(pai);
        // O Windows pode expandir o caminho curto (8.3) da pasta temporária.
        string paiReal=Directory.GetParent(d).FullName;
        Ok(Path.GetFileName(d)=="Grumdal" && !Directory.Exists(d) &&
           File.ReadAllText(Path.Combine(paiReal,"foto.txt"))=="pessoal" &&
           Directory.GetParent(paiReal).Name==Path.GetFileName(raiz),"Subpasta segura");
        await t.Baixar(d); await Task.Delay(150);
        Instalacao.Localizar();
        Ok(Instalacao.Pasta==d && Instalacao.Instalada()!=null && t.Principal.Text=="Jogar" && t.Remover.Enabled,"Instalou e registrou");
        Foto(t,"jogar");
        var v=t.nova;
        t.nova=new Versao { arquivos=v.arquivos, versao="99.0.0", notas="Nova versão" }; t.Mostrar();
        Ok(t.Principal.Text=="Atualizar" && t.Remover.Enabled,"Ofereceu atualização");
        Foto(t,"atualizar"); t.nova=v;
        string versao=Path.Combine(d,"dados","versao.json");
        File.WriteAllText(P("proxima"),"");
        await t.Baixar(d);
        Ok(Instalacao.Instalada().versao=="99.0.0","Atualizou");
        var boa=File.ReadAllText(versao);
        File.WriteAllText(P("ruim"),"");
        bool recusou=false;
        try { await t.Baixar(d); } catch(IOException) { recusou=true; }
        Ok(recusou && File.ReadAllText(versao)==boa && Instalacao.Instalada()!=null,"Arquivo corrompido recusado");
        File.Delete(P("ruim"));
        t.Mostrar();
        var cache=P(@"Godot\app_userdata\Grumdal\shader_cache\teste");
        Directory.CreateDirectory(cache); File.WriteAllText(Path.Combine(cache,"cache.txt"),"dados");
        File.WriteAllText(P(@"Godot\app_userdata\Grumdal\preferencias.json"),"{}");
        await t.Retirar();
        Ok(!Directory.Exists(d) && !Directory.Exists(P(@"Godot\app_userdata\Grumdal")) &&
            File.Exists(Path.Combine(pai,"foto.txt")) && File.Exists(Application.ExecutablePath) &&
            t.Principal.Text=="Instalar" && !t.Remover.Enabled,"Removeu jogo e perfil, preservou launcher e arquivo pessoal");
        await t.Baixar(d);
        File.WriteAllText(Path.Combine(d,"pessoal.txt"),"teste");
        await t.Retirar();
        Ok(File.Exists(Path.Combine(d,"pessoal.txt")) && !File.Exists(Path.Combine(d,"Grumdal.exe")),"Reinstalação e preservação de arquivo desconhecido");
    }
    [STAThread] static void Main() {
        Application.EnableVisualStyles();
        var t=new Launcher();
        t.Shown+=async (s,e)=>{
            try { await Rodar(t); }
            catch(Exception ex) { File.AppendAllText(P("resultado.txt"),ex.ToString()); Environment.ExitCode=1; }
            finally { t.ocupado=false; t.Close(); }
        };
        Application.Run(t);
    }
}
