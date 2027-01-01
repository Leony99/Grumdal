using System;
using System.IO;
using System.Drawing;
using System.Windows.Forms;
using System.Threading;
using System.Threading.Tasks;
using System.Net;
using System.Linq;

sealed class Launcher : Form {
    static readonly Color Tinta = Color.FromArgb(247,246,239);
    static readonly Color Papel = Color.FromArgb(26,29,32);
    static readonly Color Azul = Color.FromArgb(255,196,85);
    internal readonly Button Principal = new Botao(true), Remover = new Botao(false);
    readonly Label estado, detalhe;
    readonly TextBox notas;
    readonly ProgressBar barra = new ProgressBar();
    internal Versao minha, nova;
    internal bool ocupado;
    bool pronto, offline;
    static Image Arte(string nome) {
        return Image.FromStream(typeof(Launcher).Assembly.GetManifestResourceStream(nome));
    }
    static Font Fonte(int px) { return new Font("Bahnschrift",px,FontStyle.Bold,GraphicsUnit.Pixel); }
    sealed class Botao : Button {
        readonly Image ativo, cinza;
        bool sobre, apertado;
        public Botao(bool grande) {
            ativo = Arte(grande ? "jogar" : "remover");
            cinza = grande ? Arte("inativo") : ativo;
            Font = Fonte(grande ? 32 : 17); Cursor = Cursors.Hand;
            ForeColor = grande ? Papel : Tinta;
            DoubleBuffered = true;
        }
        protected override void OnMouseEnter(EventArgs e) { base.OnMouseEnter(e); sobre=true; Invalidate(); }
        protected override void OnMouseLeave(EventArgs e) { base.OnMouseLeave(e); sobre=apertado=false; Invalidate(); }
        protected override void OnMouseDown(MouseEventArgs e) { base.OnMouseDown(e); apertado=true; Invalidate(); }
        protected override void OnMouseUp(MouseEventArgs e) { base.OnMouseUp(e); apertado=false; Invalidate(); }
        protected override void OnPaint(PaintEventArgs e) {
            e.Graphics.DrawImageUnscaled(Enabled ? ativo : cinza,0,0);
            if (sobre && Enabled) using (var b = new SolidBrush(Color.FromArgb(32,apertado ? Color.Black : Color.White)))
                e.Graphics.FillRectangle(b,4,4,Width-8,Height-12);
            TextRenderer.DrawText(e.Graphics,Text,Font,new Rectangle(0,apertado ? 2 : 0,Width,Height-6),
                Enabled ? ForeColor : Color.FromArgb(160,166,175),TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
            if (Focused && ShowFocusCues) ControlPaint.DrawFocusRectangle(e.Graphics,new Rectangle(7,5,Width-14,Height-15));
        }
    }
    Label Texto(int x,int y,int w,int h,int tamanho,Color cor) {
        var l = new Label { BackColor=Color.Transparent, Font=Fonte(tamanho), ForeColor=cor,
            TextAlign=ContentAlignment.MiddleLeft, AutoEllipsis=true, UseMnemonic=false };
        l.SetBounds(x,y,w,h); Controls.Add(l); return l;
    }
    public Launcher() {
        Text="Grumdal"; Icon=Icon.ExtractAssociatedIcon(Application.ExecutablePath);
        StartPosition=FormStartPosition.CenterScreen; FormBorderStyle=FormBorderStyle.FixedSingle;
        MaximizeBox=false; AutoScaleMode=AutoScaleMode.None; ClientSize=new Size(900,540);
        DoubleBuffered=true; BackgroundImage=Arte("fundo"); BackgroundImageLayout=ImageLayout.None;
        Texto(62,161,750,36,24,Azul).Text="Histórico de atualizações";
        notas=new TextBox { ReadOnly=true, Multiline=true, ScrollBars=ScrollBars.Vertical, BorderStyle=BorderStyle.None,
            BackColor=Papel, ForeColor=Tinta, Font=Fonte(19), TabStop=false };
        notas.SetBounds(64,203,772,123); Controls.Add(notas);
        estado=Texto(62,385,540,35,22,Tinta); detalhe=Texto(62,449,540,30,17,Color.FromArgb(193,199,206));
        barra.SetBounds(64,425,526,16); Controls.Add(barra);
        Principal.SetBounds(625,374,210,78); Remover.SetBounds(625,458,210,40);
        Principal.TabIndex=0; Remover.TabIndex=1; Controls.AddRange(new Control[]{Principal,Remover});
        Remover.Text="Desinstalar"; Principal.Text="Instalar"; Principal.Enabled=Remover.Enabled=false;
        estado.Text="Procurando atualização…";
        Principal.Click += async (s,e) => await Acao();
        Remover.Click += async (s,e) => await Confirmar();
        FormClosing += (s,e) => { if (ocupado && e.CloseReason == CloseReason.UserClosing) e.Cancel=true; };
    }
    void Bloquear(bool valor) { ocupado=valor; Principal.Enabled=Remover.Enabled=!valor; }
    internal async Task Conferir() {
        try {
            Instalacao.Localizar();
            minha=await Task.Run(() => Instalacao.Instalada());
        } catch (Exception ex) { estado.Text="Confira a pasta do jogo"; detalhe.Text=ex.Message; return; }
        if (IsDisposed) return;
        Principal.Text=minha==null ? "Instalar" : "Jogar";
        try { nova=await Task.Run(() => Instalacao.Consultar()); }
        catch { offline=true; }
        if (!IsDisposed) Mostrar();
    }
    internal void Mostrar() {
        Bloquear(false);
        var v=nova ?? minha;
        notas.Text=v==null ? "Não foi possível consultar as novidades." :
            "Versão " + v.versao + "\r\n\r\n" + (v.notas ?? "").Replace("\r","").Replace("\n","\r\n");
        notas.Select(0,0);
        pronto=minha!=null && (nova==null || !Instalacao.Mudou(minha,nova));
        Remover.Enabled=Instalacao.Pasta!=null;
        Principal.Text=pronto ? "Jogar" : minha==null ? "Instalar" : "Atualizar";
        estado.Text=pronto ? "Pronto para jogar" : minha!=null ? "Atualização disponível" :
            Instalacao.Pasta==null ? "Pronto para instalar" : "Concluir a instalação";
        barra.Value=pronto ? 100 : 0;
        detalhe.Text=pronto ? "Versão " + minha.versao : minha!=null ? minha.versao + " → " + nova.versao :
            "Escolha onde instalar o Grumdal.";
        if (offline) detalhe.Text=pronto ? "Sem conexão. Você pode jogar a versão instalada." : "Sem conexão. Clique em Instalar para tentar de novo.";
        Principal.Focus();
    }
    string Escolher() {
        using (var d=new Form { Text="Instalar Grumdal", FormBorderStyle=FormBorderStyle.FixedDialog,
            ClientSize=new Size(620,190), StartPosition=FormStartPosition.CenterParent, MaximizeBox=false, MinimizeBox=false,
            BackColor=Papel, Font=Fonte(16), ForeColor=Tinta, ShowInTaskbar=false }) {
            var titulo=new Label { Text="Onde você quer instalar o jogo?", AutoSize=true, Location=new Point(20,18) };
            var campo=new TextBox { Text=Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),"Grumdal") };
            campo.SetBounds(22,48,452,32);
            var procurar=new Button { Text="Procurar…", BackColor=Color.FromArgb(50,54,61), ForeColor=Tinta }; procurar.SetBounds(482,45,114,32);
            var final=new Label { AutoEllipsis=true, UseMnemonic=false, Font=Fonte(14) }; final.SetBounds(20,84,575,43);
            var cancelar=new Button { Text="Cancelar", BackColor=Color.FromArgb(50,54,61), ForeColor=Tinta, DialogResult=DialogResult.Cancel }; cancelar.SetBounds(334,135,125,36);
            var instalar=new Button { Text="Instalar", DialogResult=DialogResult.OK, BackColor=Azul, ForeColor=Papel };
            instalar.SetBounds(470,135,125,36);
            string destino=null;
            EventHandler mudou=(s,e) => {
                try { destino=Instalacao.Destino(campo.Text.Trim()); final.Text="Destino final: " + destino; }
                catch (Exception ex) { destino=null; final.Text=ex.Message; }
                instalar.Enabled=destino!=null;
            };
            campo.TextChanged+=mudou; mudou(null,null);
            procurar.Click+=(s,e) => {
                using (var b=new FolderBrowserDialog { Description="Selecione uma pasta para o Grumdal.", ShowNewFolderButton=true }) {
                    b.SelectedPath=Directory.Exists(campo.Text) ? campo.Text : Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData);
                    if (b.ShowDialog(d)==DialogResult.OK) campo.Text=b.SelectedPath;
                }
            };
            d.Controls.AddRange(new Control[]{titulo,campo,procurar,final,cancelar,instalar});
            d.AcceptButton=instalar; d.CancelButton=cancelar;
            return d.ShowDialog(this)==DialogResult.OK ? destino : null;
        }
    }
    async Task Acao() {
        try {
            if (pronto) { Instalacao.Jogar(); Close(); return; }
            string destino=Instalacao.Pasta ?? Escolher();
            if (destino==null) return;
            await Baixar(destino);
        } catch (Exception ex) { Erro(ex); }
    }
    internal async Task Baixar(string destino) {
        Bloquear(true); barra.Value=0; detalhe.Text="Conferindo os pacotes…";
        estado.Text=minha==null ? "Instalando o Grumdal…" : "Atualizando o Grumdal…";
        nova=await Task.Run(() => Instalacao.Consultar()); offline=false;
        await Task.Run(() => Instalacao.Instalar(nova,destino,(n,t) =>
            BeginInvoke(new Action(() => { barra.Value=n; detalhe.Text=t; }))));
        minha=nova; Mostrar();
    }
    void Erro(Exception ex) {
        if (Instalacao.Pasta!=null && !File.Exists(Path.Combine(Instalacao.Pasta,"Grumdal.exe"))) minha=null;
        Mostrar();
        MessageBox.Show(this,ex.Message,"Grumdal",MessageBoxButtons.OK,MessageBoxIcon.Warning);
    }
    async Task Confirmar() {
        string msg="Desinstalar o Grumdal?\n\nSerão removidos os arquivos do jogo em\n" + Instalacao.Pasta +
            "\n\ne também as preferências, a última sala e os caches do Grumdal neste computador.\n\nO launcher será mantido para reinstalar.";
        if (MessageBox.Show(this,msg,"Desinstalar Grumdal",MessageBoxButtons.YesNo,
                MessageBoxIcon.Warning,MessageBoxDefaultButton.Button2)!=DialogResult.Yes) return;
        try { await Retirar(); } catch (Exception ex) { Erro(ex); }
    }
    internal async Task Retirar() {
        Bloquear(true); estado.Text="Desinstalando…"; detalhe.Text="";
        bool limpa=await Task.Run(() => Instalacao.Desinstalar());
        minha=null; Mostrar(); estado.Text="Grumdal desinstalado";
        if (!limpa) detalhe.Text="A pasta foi mantida porque contém outros arquivos.";
    }
    [STAThread] static void Main() {
        Application.EnableVisualStyles(); Application.SetCompatibleTextRenderingDefault(false);
        ServicePointManager.SecurityProtocol=SecurityProtocolType.Tls12;
        bool primeiro;
        using (var trava=new Mutex(true,@"Local\GrumdalLauncher_v1",out primeiro)) {
            if (!primeiro) { MessageBox.Show("O launcher já está aberto.","Grumdal"); return; }
            var tela=new Launcher(); tela.Shown+=async (s,e) => await tela.Conferir(); Application.Run(tela);
        }
    }
}
