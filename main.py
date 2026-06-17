import tkinter as tk
from tkinter import ttk, font
import math

# ── Fungsi Keanggotaan Input ─────────────────────────────────────────────────

def mu_penghasilan(x):
    rendah = 1 if x <= 3 else (0 if x >= 7 else (7 - x) / 4)
    tinggi = 0 if x <= 7 else (1 if x >= 15 else (x - 7) / 8)
    sedang = min(
        0 if x <= 3 else (1 if x <= 7 else (x - 3) / 4),
        1 if x <= 7 else (0 if x >= 15 else (15 - x) / 8)
    )
    return {"Rendah": round(rendah, 4), "Sedang": round(sedang, 4), "Tinggi": round(tinggi, 4)}

def mu_lama(x):
    baru  = 1 if x <= 1 else (0 if x >= 3 else (3 - x) / 2)
    lama  = 0 if x <= 3 else (1 if x >= 7 else (x - 3) / 4)
    cukup = min(
        0 if x <= 1 else (1 if x <= 3 else (x - 1) / 2),
        1 if x <= 3 else (0 if x >= 7 else (7 - x) / 4)
    )
    return {"Baru": round(baru, 4), "Cukup": round(cukup, 4), "Lama": round(lama, 4)}

def mu_riwayat(x):
    buruk = 1 if x <= 30 else (0 if x >= 60 else (60 - x) / 30)
    baik  = 0 if x <= 60 else (1 if x >= 85 else (x - 60) / 25)
    cukup = min(
        0 if x <= 30 else (1 if x <= 60 else (x - 30) / 30),
        1 if x <= 60 else (0 if x >= 85 else (85 - x) / 25)
    )
    return {"Buruk": round(buruk, 4), "Cukup": round(cukup, 4), "Baik": round(baik, 4)}

def mu_rasio(x):
    rendah = 1 if x <= 20 else (0 if x >= 40 else (40 - x) / 20)
    tinggi = 0 if x <= 40 else (1 if x >= 60 else (x - 40) / 20)
    sedang = min(
        0 if x <= 20 else (1 if x <= 40 else (x - 20) / 20),
        1 if x <= 40 else (0 if x >= 60 else (60 - x) / 20)
    )
    return {"Rendah": round(rendah, 4), "Sedang": round(sedang, 4), "Tinggi": round(tinggi, 4)}

# ── Output Crisp (Invers Fungsi Monoton) ────────────────────────────────────

def z_crisp(output, alpha):
    if output == "Ditolak":
        return round(40 - alpha * 40, 4)
    elif output == "Dipertimbangkan":
        return round(30 + alpha * 40, 4)
    else:  # Disetujui
        return round(60 + alpha * 40, 4)

# ── Rule Base (16 aturan) ────────────────────────────────────────────────────

RULES = [
    ("Tinggi", "Lama",  "Baik",  "Rendah", "Disetujui"),
    ("Tinggi", "Lama",  "Baik",  "Sedang", "Disetujui"),
    ("Tinggi", "Lama",  "Cukup", "Rendah", "Disetujui"),
    ("Tinggi", "Cukup", "Baik",  "Rendah", "Disetujui"),
    ("Sedang", "Lama",  "Baik",  "Rendah", "Disetujui"),
    ("Sedang", "Cukup", "Baik",  "Rendah", "Dipertimbangkan"),
    ("Sedang", "Cukup", "Cukup", "Sedang", "Dipertimbangkan"),
    ("Tinggi", "Cukup", "Cukup", "Sedang", "Dipertimbangkan"),
    ("Sedang", "Baru",  "Cukup", "Sedang", "Dipertimbangkan"),
    ("Rendah", "Lama",  "Baik",  "Rendah", "Dipertimbangkan"),
    ("Tinggi", "Lama",  "Cukup", "Tinggi", "Dipertimbangkan"),
    ("Rendah", "Baru",  "Buruk", "Tinggi", "Ditolak"),
    ("Rendah", "Baru",  "Cukup", "Tinggi", "Ditolak"),
    ("Rendah", "Cukup", "Buruk", "Sedang", "Ditolak"),
    ("Sedang", "Baru",  "Buruk", "Tinggi", "Ditolak"),
    ("Rendah", "Lama",  "Cukup", "Tinggi", "Ditolak"),
]

# ── Inferensi ────────────────────────────────────────────────────────────────

def inferensi(x1, x2, x3, x4):
    mp = mu_penghasilan(x1)
    ml = mu_lama(x2)
    mr = mu_riwayat(x3)
    md = mu_rasio(x4)

    hasil = []
    num_sum = 0.0
    den_sum = 0.0

    for i, (p, l, r, d, out) in enumerate(RULES):
        alpha = min(mp[p], ml[l], mr[r], md[d])
        if alpha > 0:
            z = z_crisp(out, alpha)
            num_sum += alpha * z
            den_sum += alpha
            hasil.append((i + 1, p, l, r, d, out, round(alpha, 4), z))

    z_star = round(num_sum / den_sum, 4) if den_sum > 0 else 0.0

    if z_star < 45:
        keputusan = "DITOLAK"
    elif z_star < 70:
        keputusan = "DIPERTIMBANGKAN"
    else:
        keputusan = "DISETUJUI"

    return {
        "mu_penghasilan": mp,
        "mu_lama": ml,
        "mu_riwayat": mr,
        "mu_rasio": md,
        "aktif": hasil,
        "num_sum": round(num_sum, 4),
        "den_sum": round(den_sum, 4),
        "z_star": z_star,
        "keputusan": keputusan,
    }

# ── GUI ──────────────────────────────────────────────────────────────────────

class App(tk.Tk):
    C_BG     = "#FAFAF9"
    C_CARD   = "#FFFFFF"
    C_BORDER = "#E5E5E3"
    C_TEXT   = "#1A1A18"
    C_MUTED  = "#6B6B67"
    C_RED    = "#E24B4A"
    C_AMBER  = "#EF9F27"
    C_GREEN  = "#639922"
    C_PURPLE = "#7F77DD"
    C_ACCENT = "#534AB7"

    CHIP_BG = {
        "#378ADD": "#E8F1FC",
        "#1D9E75": "#E6F5EF",
        "#BA7517": "#FDF3E6",
        "#E24B4A": "#FCEAEA",
        "#EF9F27": "#FEF5E6",
        "#639922": "#EEF5E6",
    }

    SLIDERS = [
        ("Penghasilan",  "Juta Rp/bln",  1,  20, 0.5,  8.0),
        ("Lama Bekerja", "Tahun",         0,  15, 0.5,  4.0),
        ("Riwayat Kredit","Skor 0–100",   0, 100, 1,   65.0),
        ("Rasio Hutang", "%",             0,  80, 1,   35.0),
    ]

    def __init__(self):
        super().__init__()
        self.title("Sistem Fuzzy Tsukamoto — Pre-Screening Kredit")
        self.configure(bg=self.C_BG)
        self.resizable(True, True)
        self.minsize(820, 600)

        self.slider_vars = []
        self._build_ui()
        self._hitung()

    # ── Layout ──────────────────────────────────────────────────────────────

    def _build_ui(self):
        root_frame = tk.Frame(self, bg=self.C_BG)
        root_frame.pack(fill="both", expand=True, padx=20, pady=16)

        # Header
        tk.Label(root_frame, text="Sistem Fuzzy Tsukamoto",
                 font=("Helvetica", 18, "bold"), bg=self.C_BG,
                 fg=self.C_TEXT).pack(anchor="w")
        tk.Label(root_frame, text="Pre-Screening Kelayakan Kredit Bank  ·  Metode Tsukamoto  ·  16 Rules",
                 font=("Helvetica", 11), bg=self.C_BG,
                 fg=self.C_MUTED).pack(anchor="w", pady=(2, 14))

        paned = tk.PanedWindow(root_frame, orient="horizontal",
                               bg=self.C_BG, sashwidth=8, sashrelief="flat")
        paned.pack(fill="both", expand=True)

        left  = tk.Frame(paned, bg=self.C_BG)
        right = tk.Frame(paned, bg=self.C_BG)
        paned.add(left,  minsize=320)
        paned.add(right, minsize=400)

        self._build_left(left)
        self._build_right(right)

    def _build_left(self, parent):
        # ── Input sliders ──
        inp_outer, inp = self._card(parent, "Input Calon Debitur")
        inp_outer.pack(fill="x", pady=(0, 10))

        for label, unit, mn, mx, step, default in self.SLIDERS:
            var = tk.DoubleVar(value=default)
            self.slider_vars.append(var)
            self._slider_row(inp, label, unit, mn, mx, step, var)

        # ── Fuzzifikasi ──
        fuzz_outer, fuzz = self._card(parent, "Fuzzifikasi  μ")
        fuzz_outer.pack(fill="x", pady=(0, 10))
        self.mu_frame = fuzz

        # ── Hasil ──
        res_outer, res = self._card(parent, "Skor Kelayakan Z*")
        res_outer.pack(fill="x")
        self.result_frame = res

    def _build_right(self, parent):
        inf_outer, inf = self._card(parent, "Detail Inferensi — Rule Aktif")
        inf_outer.pack(fill="both", expand=True)

        cols = ("R#", "Penghasilan", "Lama Kerja", "Riwayat", "Rasio", "Output", "α", "z crisp", "α×z")
        self.tree = ttk.Treeview(inf, columns=cols, show="headings", height=14)

        widths = [32, 80, 72, 64, 52, 110, 52, 60, 60]
        for c, w in zip(cols, widths):
            self.tree.heading(c, text=c)
            self.tree.column(c, width=w, anchor="center", stretch=False)

        self.tree.tag_configure("setujui", foreground=self.C_GREEN)
        self.tree.tag_configure("tolak",   foreground=self.C_RED)
        self.tree.tag_configure("pertimb", foreground=self.C_AMBER)

        sb = ttk.Scrollbar(inf, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        self.tree.pack(side="left", fill="both", expand=True, pady=4)
        sb.pack(side="right", fill="y", pady=4)

        # Summary row
        self.summary_frame = tk.Frame(inf, bg=self.C_CARD)
        self.summary_frame.pack(fill="x", pady=(6, 0))

    # ── Widget helpers ───────────────────────────────────────────────────────

    def _card(self, parent, title):
        outer = tk.Frame(parent, bg=self.C_BORDER, bd=0)
        inner = tk.Frame(outer, bg=self.C_CARD, padx=14, pady=10)
        inner.pack(fill="both", expand=True, padx=1, pady=1)
        tk.Label(inner, text=title, font=("Helvetica", 12, "bold"),
                 bg=self.C_CARD, fg=self.C_TEXT).pack(anchor="w", pady=(0, 6))
        sep = tk.Frame(inner, bg=self.C_BORDER, height=1)
        sep.pack(fill="x", pady=(0, 8))
        return outer, inner

    def _slider_row(self, parent, label, unit, mn, mx, step, var):
        row = tk.Frame(parent, bg=self.C_CARD)
        row.pack(fill="x", pady=4)

        tk.Label(row, text=label, font=("Helvetica", 11),
                 bg=self.C_CARD, fg=self.C_TEXT, width=14, anchor="w").pack(side="left")

        val_lbl = tk.Label(row, text=f"{var.get():.1f} {unit}",
                           font=("Helvetica", 11, "bold"),
                           bg=self.C_CARD, fg=self.C_PURPLE, width=12, anchor="e")
        val_lbl.pack(side="right")

        def on_change(v, vl=val_lbl, u=unit):
            vl.config(text=f"{float(v):.1f} {u}")
            self._hitung()

        sl = tk.Scale(row, variable=var, from_=mn, to=mx, resolution=step,
                      orient="horizontal", showvalue=False,
                      bg=self.C_CARD, fg=self.C_MUTED,
                      troughcolor="#E5E5E3", activebackground=self.C_PURPLE,
                      highlightthickness=0, bd=0,
                      command=on_change)
        sl.pack(side="left", fill="x", expand=True, padx=8)

    def _mu_badge(self, parent, label, mu_dict, color_map):
        row = tk.Frame(parent, bg=self.C_CARD)
        row.pack(fill="x", pady=2)
        tk.Label(row, text=label, font=("Helvetica", 10),
                 bg=self.C_CARD, fg=self.C_MUTED, width=14, anchor="w").pack(side="left")
        for name, val in mu_dict.items():
            c = color_map.get(name, self.C_MUTED)
            chip_bg = self.CHIP_BG.get(c, "#EEEDFE")
            chip = tk.Frame(row, bg=chip_bg, padx=6, pady=2)
            chip.pack(side="left", padx=3)
            txt = f"{name}: {val:.3f}"
            tk.Label(chip, text=txt, font=("Helvetica", 9, "bold"),
                     bg=chip["bg"], fg=c).pack()

    # ── Hitung & Render ──────────────────────────────────────────────────────

    def _hitung(self):
        x1 = self.slider_vars[0].get()
        x2 = self.slider_vars[1].get()
        x3 = self.slider_vars[2].get()
        x4 = self.slider_vars[3].get()
        r  = inferensi(x1, x2, x3, x4)
        self._render_mu(r)
        self._render_tree(r)
        self._render_result(r)

    def _render_mu(self, r):
        for w in self.mu_frame.winfo_children():
            if isinstance(w, (tk.Frame,)) and w.winfo_class() != "Frame":
                continue
        # clear below separator
        children = self.mu_frame.winfo_children()
        for w in children[2:]:
            w.destroy()

        self._mu_badge(self.mu_frame, "Penghasilan", r["mu_penghasilan"],
                       {"Rendah": "#378ADD", "Sedang": "#1D9E75", "Tinggi": "#BA7517"})
        self._mu_badge(self.mu_frame, "Lama Bekerja", r["mu_lama"],
                       {"Baru": "#378ADD", "Cukup": "#1D9E75", "Lama": "#BA7517"})
        self._mu_badge(self.mu_frame, "Riwayat", r["mu_riwayat"],
                       {"Buruk": "#E24B4A", "Cukup": "#EF9F27", "Baik": "#639922"})
        self._mu_badge(self.mu_frame, "Rasio Hutang", r["mu_rasio"],
                       {"Rendah": "#639922", "Sedang": "#EF9F27", "Tinggi": "#E24B4A"})

    def _render_tree(self, r):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for (rn, p, l, rv, d, out, alpha, z) in r["aktif"]:
            tag = "setujui" if out == "Disetujui" else ("tolak" if out == "Ditolak" else "pertimb")
            az  = round(alpha * z, 4)
            self.tree.insert("", "end",
                             values=(f"R{rn}", p, l, rv, d, out, alpha, z, az),
                             tags=(tag,))

        for w in self.summary_frame.winfo_children():
            w.destroy()

        cards = [
            ("Rule Aktif", f"{len(r['aktif'])} / 16", self.C_TEXT),
            ("Σ(α × z)",   str(r["num_sum"]),          self.C_PURPLE),
            ("Σ(α)",       str(r["den_sum"]),           self.C_PURPLE),
            ("Z* = Σ/Σ",   str(r["z_star"]),           self.C_ACCENT),
        ]
        for lbl, val, clr in cards:
            f = tk.Frame(self.summary_frame, bg="#F4F3FD", padx=10, pady=6)
            f.pack(side="left", expand=True, fill="x", padx=4, pady=4)
            tk.Label(f, text=lbl, font=("Helvetica", 9),
                     bg="#F4F3FD", fg=self.C_MUTED).pack()
            tk.Label(f, text=val, font=("Helvetica", 13, "bold"),
                     bg="#F4F3FD", fg=clr).pack()

    def _render_result(self, r):
        for w in self.result_frame.winfo_children():
            w.destroy()

        z    = r["z_star"]
        kep  = r["keputusan"]
        clr  = self.C_RED if kep == "DITOLAK" else (self.C_AMBER if kep == "DIPERTIMBANGKAN" else self.C_GREEN)
        icon = "✗" if kep == "DITOLAK" else ("⚠" if kep == "DIPERTIMBANGKAN" else "✓")

        tk.Label(self.result_frame, text=f"{icon}  {z:.2f}",
                 font=("Helvetica", 32, "bold"),
                 bg=self.C_CARD, fg=clr).pack(pady=(4, 0))
        tk.Label(self.result_frame, text=kep,
                 font=("Helvetica", 14, "bold"),
                 bg=self.C_CARD, fg=clr).pack()

        # Bar
        bar_outer = tk.Frame(self.result_frame, bg=self.C_BORDER, height=10)
        bar_outer.pack(fill="x", pady=(10, 2))
        bar_outer.pack_propagate(False)
        bar_outer.update_idletasks()
        w_total = bar_outer.winfo_width() or 400
        fill_w  = max(4, int(w_total * z / 100))
        tk.Frame(bar_outer, bg=clr, width=fill_w, height=10).place(x=0, y=0, relheight=1)

        ticks = tk.Frame(self.result_frame, bg=self.C_CARD)
        ticks.pack(fill="x")
        tk.Label(ticks, text="0", font=("Helvetica", 9), bg=self.C_CARD,
                 fg=self.C_MUTED).pack(side="left")
        tk.Label(ticks, text="Tolak < 45", font=("Helvetica", 9), bg=self.C_CARD,
                 fg=self.C_RED).pack(side="left", expand=True)
        tk.Label(ticks, text="45–70 Pertimbangkan", font=("Helvetica", 9), bg=self.C_CARD,
                 fg=self.C_AMBER).pack(side="left", expand=True)
        tk.Label(ticks, text="≥ 70 Setuju", font=("Helvetica", 9), bg=self.C_CARD,
                 fg=self.C_GREEN).pack(side="left", expand=True)
        tk.Label(ticks, text="100", font=("Helvetica", 9), bg=self.C_CARD,
                 fg=self.C_MUTED).pack(side="right")


if __name__ == "__main__":
    app = App()
    app.mainloop()