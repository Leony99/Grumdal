// Grumdal.exe da raiz do projeto: só abre o launcher que está em pronto/Grumdal. Quem compila é o monta.py.
using System; using System.Diagnostics; using System.IO; using System.Windows.Forms;
static class Abre {
    [STAThread] static void Main() {
        string d = Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "pronto", "Grumdal"), x = Path.Combine(d, "Grumdal.exe");
        if (!File.Exists(x)) { MessageBox.Show("O jogo ainda não foi montado.\nRode: python ferramentas/monta.py 0.1.0 \"O que mudou\"", "Grumdal"); return; }
        Process.Start(new ProcessStartInfo(x) { WorkingDirectory = d, UseShellExecute = false });
    }
}
