# ui.py
import tkinter as tk
from tkinter import ttk, messagebox, font
import main
import re

# --- KONFIGURASI WARNA SYNTAX (Style VS Code Dark) ---
COLOR_BG_CODE = "#1e1e1e"
COLOR_FG_CODE = "#d4d4d4"
SYNTAX_COLORS = {
    'keyword': '#569cd6',   # def, return, if, else
    'string': '#ce9178',    # "text"
    'number': '#b5cea8',    # 123
    'comment': '#6a9955',   # # comment
    'class': '#4ec9b0',     # ClassName
    'function': '#dcdcaa'   # func_name
}

# --- KONFIGURASI WARNA PSEUDOCODE ---
PSEUDO_COLORS = {
    'cmd': '#c586c0',       # SET, CALC
    'flow': '#569cd6',      # FOR, IF
    'var': '#9cdcfe'        # variable
}

class KnapsackApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulasi Brute Force: Knapsack Problem")
        self.root.geometry("1200x800")
        
        # Setup Style Tema (Agar tombol dan frame terlihat modern)
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure("TFrame", background="#f0f0f0")
        self.style.configure("TLabelframe", background="#f0f0f0", font=("Segoe UI", 10, "bold"))
        self.style.configure("TLabelframe.Label", background="#f0f0f0", foreground="#333")
        self.style.configure("TButton", font=("Segoe UI", 9), padding=5)
        self.style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))

        # --- DATA AWAL ---
        self.items = [
            {'name': 'Laptop', 'weight': 4, 'value': 4000},
            {'name': 'Kamera', 'weight': 2, 'value': 2500},
            {'name': 'Emas', 'weight': 1, 'value': 3000},
            {'name': 'Vas', 'weight': 5, 'value': 1500},
            {'name': 'Helm', 'weight': 3, 'value': 1000}
        ]
        self.capacity = 10
        self.total_steps = 2 ** len(self.items)
        
        # State Variables
        self.current_step = 0
        self.best_so_far = {'value': 0, 'weight': 0, 'comb': []}
        self.history_log = [] # Menyimpan log agar bisa di-undo
        self.is_running = False

        self.setup_ui()
        self.load_code_content()
        self.reset_sim()

    def setup_ui(self):
        # PanedWindow Utama (Split Kiri / Kanan)
        self.main_split = tk.PanedWindow(self.root, orient=tk.HORIZONTAL, bg="#ccc", sashwidth=5)
        self.main_split.pack(fill=tk.BOTH, expand=True)

        # --- PANEL KIRI (SIMULASI) ---
        self.left_frame = tk.Frame(self.main_split, bg="#f0f0f0", padx=10, pady=10)
        self.main_split.add(self.left_frame)

        # 1. Info Masalah
        info_frame = ttk.LabelFrame(self.left_frame, text=" Konfigurasi Masalah ")
        info_frame.pack(fill="x", pady=(0, 10))
        
        tk.Label(info_frame, text=f"Kapasitas Tas: {self.capacity} Kg", bg="#f0f0f0", font=("Segoe UI", 11)).pack(side="left", padx=15, pady=5)
        tk.Label(info_frame, text=f"Total Kombinasi: {self.total_steps}", bg="#f0f0f0", font=("Segoe UI", 11)).pack(side="left", padx=15)

        # 2. Tabel Item
        list_frame = ttk.LabelFrame(self.left_frame, text=" Daftar Barang ")
        list_frame.pack(fill="x", pady=(0, 10))
        
        cols = ('Barang', 'Berat', 'Harga')
        self.tree = ttk.Treeview(list_frame, columns=cols, show='headings', height=5)
        self.tree.heading('Barang', text='Barang'); self.tree.column('Barang', width=120)
        self.tree.heading('Berat', text='Berat (Kg)'); self.tree.column('Berat', width=80, anchor='center')
        self.tree.heading('Harga', text='Harga (Rp)'); self.tree.column('Harga', width=100, anchor='e')
        self.tree.pack(fill="x", padx=5, pady=5)
        
        for item in self.items:
            self.tree.insert("", "end", values=(item['name'], item['weight'], f"{item['value']:,}"))

        # 3. Kontrol Tombol
        ctrl_frame = ttk.LabelFrame(self.left_frame, text=" Kontrol Eksekusi ")
        ctrl_frame.pack(fill="x", pady=(0, 10))
        
        btn_frame = tk.Frame(ctrl_frame, bg="#f0f0f0")
        btn_frame.pack(side="left", padx=5, pady=5)

        self.btn_prev = ttk.Button(btn_frame, text="⏪ Previous", command=self.step_prev)
        self.btn_prev.pack(side="left", padx=2)
        
        self.btn_next = ttk.Button(btn_frame, text="Next Step ▶", command=self.step_next)
        self.btn_next.pack(side="left", padx=2)

        self.btn_auto = ttk.Button(btn_frame, text="Auto Run ⏩", command=self.start_auto)
        self.btn_auto.pack(side="left", padx=2)

        self.btn_reset = ttk.Button(btn_frame, text="Reset ↺", command=self.reset_sim)
        self.btn_reset.pack(side="left", padx=15)

        self.progress = ttk.Progressbar(ctrl_frame, mode='determinate')
        self.progress.pack(side="right", fill="x", expand=True, padx=10)

        # 4. Log Output
        log_frame = ttk.LabelFrame(self.left_frame, text=" Log Proses ")
        log_frame.pack(fill="both", expand=True)
        
        self.log_text = tk.Text(log_frame, font=("Consolas", 10), padx=5, pady=5, state='disabled')
        self.log_text.pack(side="left", fill="both", expand=True)
        
        scroll = ttk.Scrollbar(log_frame, command=self.log_text.yview)
        scroll.pack(side="right", fill="y")
        self.log_text.config(yscrollcommand=scroll.set)
        
        # Tags untuk warna log
        self.log_text.tag_config("valid", foreground="#228B22") # Green
        self.log_text.tag_config("invalid", foreground="#DC143C") # Red
        self.log_text.tag_config("best", foreground="#0000CD", background="#E6E6FA", font=("Consolas", 10, "bold"))
        self.log_text.tag_config("header", background="#333", foreground="white", font=("Consolas", 10, "bold"))
        self.log_text.tag_config("summary", background="#d4edda", foreground="#155724", font=("Segoe UI", 11), lmargin1=10, lmargin2=10, rmargin=10)

        # --- PANEL KANAN (CODE & PSEUDO) ---
        self.right_frame = tk.PanedWindow(self.main_split, orient=tk.VERTICAL, bg="#252526", sashwidth=5)
        self.main_split.add(self.right_frame)

        # 1. Source Code Viewer
        code_header = tk.Label(self.right_frame, text="  main.py (Python Source Code)  ", bg="#007acc", fg="white", anchor="w", font=("Segoe UI", 9))
        self.right_frame.add(code_header, height=25)
        
        self.code_text = tk.Text(self.right_frame, font=("Consolas", 10), bg=COLOR_BG_CODE, fg=COLOR_FG_CODE, insertbackground="white")
        self.right_frame.add(self.code_text, height=400)

        # 2. Pseudocode Viewer
        pseudo_header = tk.Label(self.right_frame, text="  Algoritma (Pseudocode)  ", bg="#800080", fg="white", anchor="w", font=("Segoe UI", 9))
        self.right_frame.add(pseudo_header, height=25)

        self.pseudo_text = tk.Text(self.right_frame, font=("Consolas", 12), bg="#1e1e1e", fg="white", insertbackground="white")
        self.right_frame.add(self.pseudo_text)
        
        # Tags untuk Pseudocode Highlight
        self.pseudo_text.tag_config("active", background="#f1c40f", foreground="black") # Kuning (Active)
        self.pseudo_text.tag_config("success", background="#2ecc71", foreground="black") # Hijau
        self.pseudo_text.tag_config("fail", background="#e74c3c", foreground="white") # Merah

    def load_code_content(self):
        # Load Python Code
        try:
            with open("main.py", "r") as f:
                content = f.read()
                self.code_text.insert(tk.END, content)
                self.highlight_syntax(self.code_text, content)
        except:
            self.code_text.insert(tk.END, "# File main.py not found")
        self.code_text.config(state='disabled')

        # Load Pseudocode
        pseudo_lines = [
            "1. SET max_profit = 0, best_comb = []",
            "2. FOR i FROM 0 TO (2^n - 1):",     
            "3.    candidate = create_subset(i)", 
            "4.    CALC current_weight, current_value",
            "5.    IF current_weight <= capacity:",
            "6.        IF current_value > max_profit:",
            "7.            max_profit = current_value",
            "8.            best_comb = candidate",
            "9. RETURN best_comb"
        ]
        for line in pseudo_lines:
            self.pseudo_text.insert(tk.END, line + "\n")
        
        # Highlight Pseudocode Keywords
        self.apply_regex_color(self.pseudo_text, r'\b(SET|FOR|FROM|TO|CALC|IF|RETURN)\b', PSEUDO_COLORS['flow'])
        self.apply_regex_color(self.pseudo_text, r'\b(max_profit|best_comb|candidate)\b', PSEUDO_COLORS['var'])
        self.pseudo_text.config(state='disabled')

    def highlight_syntax(self, widget, content):
        """Simple syntax highlighter for Python"""
        # Keywords
        self.apply_regex_color(widget, r'\b(def|return|if|else|for|in|and|or|not|print|import|from)\b', SYNTAX_COLORS['keyword'])
        # Strings
        self.apply_regex_color(widget, r"'.*?'|\".*?\"", SYNTAX_COLORS['string'])
        # Numbers
        self.apply_regex_color(widget, r'\b\d+\b', SYNTAX_COLORS['number'])
        # Comments
        self.apply_regex_color(widget, r'#.*', SYNTAX_COLORS['comment'])
        # Functions
        self.apply_regex_color(widget, r'\bdef\s+(\w+)', SYNTAX_COLORS['function'])

    def apply_regex_color(self, widget, pattern, color):
        content = widget.get("1.0", tk.END)
        for match in re.finditer(pattern, content):
            start = f"1.0 + {match.start()} chars"
            end = f"1.0 + {match.end()} chars"
            tag_name = f"color_{color}"
            widget.tag_add(tag_name, start, end)
            widget.tag_config(tag_name, foreground=color)

    def highlight_pseudo_line(self, lines, status="active"):
        self.pseudo_text.tag_remove("active", "1.0", tk.END)
        self.pseudo_text.tag_remove("success", "1.0", tk.END)
        self.pseudo_text.tag_remove("fail", "1.0", tk.END)
        
        for line_idx in lines:
            start = f"{line_idx + 1}.0"
            end = f"{line_idx + 1}.end"
            self.pseudo_text.tag_add(status, start, end)

    def write_log(self, text, tags=None):
        self.log_text.config(state='normal')
        self.log_text.insert(tk.END, text, tags)
        self.log_text.see(tk.END)
        self.log_text.config(state='disabled')

    def clear_log(self):
        self.log_text.config(state='normal')
        self.log_text.delete('1.0', tk.END)
        self.log_text.config(state='disabled')

    # --- SIMULATION LOGIC ---

    def reset_sim(self):
        self.is_running = False
        self.current_step = 0
        self.best_so_far = {'value': 0, 'weight': 0, 'comb': []}
        self.clear_log()
        self.write_log("=== MULAI SIMULASI BRUTE FORCE ===\n", "header")
        self.progress['maximum'] = self.total_steps
        self.progress['value'] = 0
        self.highlight_pseudo_line([])
        self.update_buttons()

    def update_buttons(self):
        if self.current_step == 0:
            self.btn_prev.config(state='disabled')
        else:
            self.btn_prev.config(state='normal')
            
        if self.current_step >= self.total_steps:
            self.btn_next.config(state='disabled')
            self.btn_auto.config(state='disabled')
        else:
            self.btn_next.config(state='normal')
            self.btn_auto.config(state='normal')

    def step_next(self):
        if self.current_step >= self.total_steps: return False

        # Ambil Logic dari main.py
        data = main.get_combination_at_step(self.current_step, self.items)
        
        # Format Text Log
        step_num = self.current_step + 1
        comb_str = ", ".join(data['combination']) if data['combination'] else "{Kosong}"
        log_msg = f"#{step_num:02d}: {comb_str:<30} | W:{data['weight']} | V:{data['value']:,}"
        
        is_best = False
        # Logic Check & Pseudocode Highlight
        if data['weight'] > self.capacity:
            log_msg += " -> INVALID (Berat > Kapasitas)\n"
            self.write_log(log_msg, "invalid")
            self.highlight_pseudo_line([4], "fail") # Gagal di IF check weight
        else:
            # Valid Weight
            if data['value'] > self.best_so_far['value']:
                self.best_so_far = {'value': data['value'], 'weight': data['weight'], 'comb': data['combination']}
                log_msg += " -> NEW RECORD! (Disimpan)\n"
                self.write_log(log_msg, "best")
                self.highlight_pseudo_line([5, 6, 7], "success") # Sukses Update
                is_best = True
            else:
                log_msg += " -> Valid (Tapi bukan terbaik)\n"
                self.write_log(log_msg, "valid")
                self.highlight_pseudo_line([5], "fail") # Gagal di IF check value

        self.current_step += 1
        self.progress['value'] = self.current_step
        self.update_buttons()
        
        # Cek Selesai
        if self.current_step >= self.total_steps:
            self.show_summary()
            return False
            
        return True

    def step_prev(self):
        """Mundur satu langkah dengan cara me-rebuild state"""
        if self.current_step > 0:
            target_step = self.current_step - 1
            # Kita reset dan jalan cepat sampai target_step
            self.reset_sim()
            
            # Matikan update GUI sementara biar cepat
            self.is_running = False 
            
            while self.current_step < target_step:
                self.step_next()
            
            # Step terakhir jangan dijalankan dulu, biar user bisa klik 'Next' lagi
            # Atau jalankan step terakhir? Lebih baik state siap di step tersebut
            # Strategi: Reset total, lalu loop step_next() sampai target_step
            # Log akan ter-print ulang.
            
            self.update_buttons()

    def start_auto(self):
        self.is_running = True
        self.btn_next.config(state='disabled')
        self.btn_prev.config(state='disabled')
        self.run_auto_loop()

    def run_auto_loop(self):
        if self.is_running and self.current_step < self.total_steps:
            self.step_next()
            self.root.after(50, self.run_auto_loop) # Speed 50ms

    def show_summary(self):
        best = self.best_so_far
        summary_text = (
            f"\n{'='*60}\n"
            f"                  HASIL AKHIR & ANALISIS\n"
            f"{'='*60}\n\n"
            f"1. TOTAL PERCOBAAN: {self.total_steps} Kombinasi\n"
            f"   (Sesuai rumus 2^n karena ini algoritma Brute Force)\n\n"
            f"2. SOLUSI TERBAIK DITEMUKAN:\n"
            f"   • Barang : {', '.join(best['comb'])}\n"
            f"   • Berat  : {best['weight']} Kg (Kapasitas: {self.capacity} Kg)\n"
            f"   • Harga  : Rp {best['value']:,}\n\n"
            f"3. ALASAN (KENAPA INI JAWABANNYA?):\n"
            f"   Algoritma telah memeriksa SEMUA kemungkinan. Kombinasi di atas\n"
            f"   adalah kombinasi yang memiliki TOTAL HARGA TERTINGGI di antara\n"
            f"   semua kombinasi yang BERATNYA <= {self.capacity} Kg.\n"
            f"   Kombinasi lain mungkin lebih mahal, tapi pasti beratnya berlebih.\n"
        )
        self.write_log(summary_text, "summary")
        self.highlight_pseudo_line([8], "success") # Finish

if __name__ == "__main__":
    root = tk.Tk()
    app = KnapsackApp(root)
    root.mainloop()