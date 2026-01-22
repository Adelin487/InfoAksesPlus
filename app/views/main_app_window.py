from PySide6.QtCore import Qt, QSize, Signal
from PySide6.QtGui import (
    QIcon, QFont, QFontInfo, QTextCursor, QTextCharFormat,
    QPixmap, QPainter, QColor
)
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QFrame, QLabel, QPushButton, QHBoxLayout, QVBoxLayout,
    QStackedWidget, QTextEdit, QCheckBox, QSpacerItem, QSizePolicy,
    QToolButton, QStyle, QMessageBox, QFileDialog, QApplication
)

# Catatan penting:
# - Jangan set font-size di QSS (biar "Font Besar" via setFont() benar-benar ngaruh)

BASE_QSS = """
/* ===== Base ===== */
QMainWindow { background: #0b0f14; }
QWidget { color: #e8e8e8; font-family: "Segoe UI"; }

QFrame#Sidebar {
    border-radius: 18px;
    border: 1px solid rgba(255,255,255,0.06);
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #0f172a, stop:1 #0b1220);
}
QFrame#Topbar {
    border-radius: 18px;
    border: 1px solid rgba(255,255,255,0.06);
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                stop:0 rgba(45,212,191,0.12),
                                stop:1 rgba(167,139,250,0.10));
}
QFrame#Card {
    background: #111827;
    border-radius: 18px;
    border: 1px solid rgba(255,255,255,0.06);
}

QLabel#Title { font-size: 18pt; font-weight: 800; letter-spacing: 0.3px; }
QLabel#Subtle { color: #a9b2c0; }

/* ===== Inputs ===== */
QTextEdit {
    background: #0b0f14;
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 14px;
    padding: 12px;
    selection-background-color: rgba(45,212,191,0.45);
}
QTextEdit:focus {
    border: 1px solid rgba(45,212,191,0.95);
}

/* ===== Sidebar buttons ===== */
QPushButton#NavBtn {
    text-align: left;
    padding: 11px 12px;
    border-radius: 14px;
    background: transparent;
    border: 1px solid transparent;
}
QPushButton#NavBtn:hover {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.06);
}
QPushButton#NavBtn[active="true"] {
    background: rgba(167,139,250,0.16);
    border: 1px solid rgba(167,139,250,0.45);
}

/* ===== Buttons ===== */
QPushButton#Primary {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                stop:0 #2dd4bf, stop:1 #a78bfa);
    border: none;
    color: #071014;
    padding: 10px 16px;
    border-radius: 14px;
    font-weight: 900;
}
QPushButton#Primary:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                stop:0 #14b8a6, stop:1 #8b5cf6);
}
QPushButton#Primary:pressed { background: #14b8a6; }

QPushButton#Success {
    background: #22c55e;
    border: none;
    color: #06110a;
    padding: 10px 16px;
    border-radius: 14px;
    font-weight: 900;
}
QPushButton#Success:hover { background: #16a34a; }

QPushButton#Danger {
    background: #fb7185;
    border: none;
    color: #1b0b0f;
    padding: 10px 16px;
    border-radius: 14px;
    font-weight: 900;
}
QPushButton#Danger:hover { background: #f43f5e; }

QPushButton#Neutral {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.10);
    color: #e8e8e8;
    padding: 10px 16px;
    border-radius: 14px;
    font-weight: 800;
}
QPushButton#Neutral:hover {
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.14);
}

QToolButton#IconBtn {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 14px;
    padding: 8px;
}
QToolButton#IconBtn:hover {
    background: rgba(255,255,255,0.10);
    border: 1px solid rgba(255,255,255,0.16);
}

/* ===== Checkbox ===== */
QCheckBox { spacing: 10px; }
QCheckBox::indicator {
    width: 18px; height: 18px;
    border-radius: 6px;
    border: 1px solid rgba(255,255,255,0.20);
    background: #0b0f14;
}
QCheckBox::indicator:checked {
    background: rgba(45,212,191,0.95);
    border: 1px solid rgba(45,212,191,1.0);
}

/* ===== Sidebar icon visibility fix ===== */
QPushButton#NavBtn {
    qproperty-iconSize: 18px;
}

QPushButton#NavBtn::icon {
    color: #e5e7eb; /* abu terang → kelihatan di tema gelap */
}

QPushButton#NavBtn[active="true"]::icon {
    color: #a78bfa; /* ungu aksen */
}
"""

HIGH_CONTRAST_QSS = """
QMainWindow { background: #000000; }
QWidget { color: #ffffff; }
QFrame#Sidebar, QFrame#Topbar, QFrame#Card {
    background: #0b0b0b;
    border: 1px solid rgba(255,255,255,0.22);
}
QLabel#Subtle { color: #d0d0d0; }
QTextEdit {
    background: #000000;
    border: 1px solid rgba(255,255,255,0.35);
}
"""

LIGHT_QSS = """
QMainWindow { background: #f4f7fb; }
QWidget { color: #101828; font-family: "Segoe UI"; }

QFrame#Sidebar {
    border-radius: 18px;
    border: 1px solid rgba(16,24,40,0.10);
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #ffffff,
                                stop:1 #eef2ff);
}
QFrame#Topbar {
    border-radius: 18px;
    border: 1px solid rgba(16,24,40,0.10);
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                stop:0 rgba(45,212,191,0.18),
                                stop:1 rgba(167,139,250,0.16));
}
QFrame#Card {
    background: #ffffff;
    border-radius: 18px;
    border: 1px solid rgba(16,24,40,0.08);
}

QLabel#Subtle { color: #475467; }

QTextEdit {
    background: #f9fafb;
    color: #101828;
    border: 1px solid rgba(16,24,40,0.14);
}
QTextEdit:focus {
    border: 1px solid rgba(45,212,191,0.75);
}

QPushButton#NavBtn { color: #101828; }
QPushButton#NavBtn:hover {
    background: rgba(16,24,40,0.05);
    border: 1px solid rgba(16,24,40,0.08);
}
QPushButton#NavBtn[active="true"] {
    background: rgba(167,139,250,0.18);
    border: 1px solid rgba(167,139,250,0.45);
}
"""


class MainWindow(QMainWindow):
    nav_changed = Signal(str)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("InfoAkses+")
        self.setMinimumSize(1200, 720)

        # === STATUS FONT BESAR ===
        self._big_font_enabled = False

        # === AMBIL FONT DASAR DARI QApplication (GLOBAL) ===
        app = QApplication.instance()
        self._base_app_font = QFont(app.font()) if app else QFont(self.font())

        # === RESOLVE POINT SIZE ASLI (ANTI -1 / 0) ===
        resolved_ps = QFontInfo(self._base_app_font).pointSize()
        if resolved_ps <= 0:
            resolved_ps = self._base_app_font.pointSize()

        # fallback terakhir (Windows aman)
        if resolved_ps <= 0:
            resolved_ps = 11

        self._base_point_size = resolved_ps

        # === UKURAN FONT BESAR ===
        self._big_point_size = max(16, self._base_point_size + 4)

        # === OCR STATE ===
        self._ocr_image_path = ""

        # ✅ WAJIB: bangun UI saat init (bukan di toggle_big_font)
        self._build_ui()

    # --------- FIX UTAMA: UI dibangun di sini ----------
    def _build_ui(self):
        # status bar WAJIB karena controller kamu pakai self.view.statusBar().showMessage(...)
        self.statusBar().showMessage("Status: Ready")

        central = QWidget()
        self.setCentralWidget(central)

        root = QHBoxLayout(central)
        root.setContentsMargins(14, 14, 14, 14)
        root.setSpacing(14)

        # ===== Sidebar =====
        self.sidebar = QFrame(objectName="Sidebar")
        self.sidebar.setFixedWidth(300)
        side = QVBoxLayout(self.sidebar)
        side.setContentsMargins(16, 16, 16, 16)
        side.setSpacing(12)

        brand = QLabel("InfoAkses+")
        brand.setObjectName("Title")
        side.addWidget(brand)

        tagline = QLabel("Penyederhanaan Informasi Publik")
        tagline.setObjectName("Subtle")
        side.addWidget(tagline)

        side.addSpacing(8)

        self.nav_buttons = {}

        # Koreksi (1): ikon beranda kembali ke Desktop
        self.btn_home = self._nav_button(
            "Beranda",
            self.style().standardIcon(QStyle.SP_DesktopIcon),
            "home"
        )
        self.btn_simplify = self._nav_button("Penyederhanaan", self.style().standardIcon(QStyle.SP_FileDialogDetailedView), "simplify")
        self.btn_stt = self._nav_button("Input Suara (STT)", self.style().standardIcon(QStyle.SP_MediaPlay), "stt")
        self.btn_tts = self._nav_button("Bacakan (TTS)", self.style().standardIcon(QStyle.SP_MediaVolume), "tts")
        self.btn_ocr = self._nav_button("OCR Gambar", self.style().standardIcon(QStyle.SP_FileDialogContentsView), "ocr")
        self.btn_settings = self._nav_button("Pengaturan", self.style().standardIcon(QStyle.SP_FileDialogInfoView), "settings")

        # Fix: make STT/TTS sidebar icons visible
        self._nav_icon_base = {'stt': self.btn_stt.icon(), 'tts': self.btn_tts.icon()}
        self._apply_nav_icon_contrast()

        for b in [self.btn_home, self.btn_simplify, self.btn_stt, self.btn_tts, self.btn_ocr]:
            side.addWidget(b)

        side.addItem(QSpacerItem(20, 20, QSizePolicy.Minimum, QSizePolicy.Expanding))
        side.addWidget(self.btn_settings)

        # ===== Main content =====
        main_col = QVBoxLayout()
        main_col.setSpacing(14)

        # Topbar
        self.topbar = QFrame(objectName="Topbar")
        top = QHBoxLayout(self.topbar)
        top.setContentsMargins(18, 12, 18, 12)
        top.setSpacing(10)

        self.page_title = QLabel("Penyederhanaan")
        self.page_title.setObjectName("Title")
        top.addWidget(self.page_title)

        top.addItem(QSpacerItem(20, 20, QSizePolicy.Expanding, QSizePolicy.Minimum))

        self.lbl_status = QLabel("Status: Ready")
        self.lbl_status.setObjectName("Subtle")
        top.addWidget(self.lbl_status)

        self.btn_help = QToolButton(objectName="IconBtn")
        self.btn_help.setIcon(self.style().standardIcon(QStyle.SP_MessageBoxQuestion))
        self.btn_help.setIconSize(QSize(18, 18))
        self.btn_help.clicked.connect(self._show_help)
        top.addWidget(self.btn_help)

        main_col.addWidget(self.topbar)

        # Pages
        self.pages = QStackedWidget()
        self.pages.addWidget(self._page_home())       # 0
        self.pages.addWidget(self._page_simplify())   # 1  <-- btnMic dibuat di sini
        self.pages.addWidget(self._page_stt())        # 2
        self.pages.addWidget(self._page_tts())        # 3
        self.pages.addWidget(self._page_ocr())        # 4
        self.pages.addWidget(self._page_settings())   # 5

        main_col.addWidget(self.pages, 1)

        root.addWidget(self.sidebar)
        root.addLayout(main_col, 1)

        self._apply_accessibility()

        # default
        self._set_active_nav("simplify")
        self._goto("simplify")

        # Sinkron status bar <-> label topbar
        self.statusBar().messageChanged.connect(self._sync_status)

    # ---------- FIX: toggle_big_font hanya urus font ----------
    def toggle_big_font(self):
        app = QApplication.instance()
        if not app:
            return

        if not self._big_font_enabled:
            font = QFont(self._base_app_font)
            font.setPointSize(self._big_point_size)
            app.setFont(font)
            self._big_font_enabled = True
        else:
            app.setFont(self._base_app_font)
            self._big_font_enabled = False

    def _sync_status(self, msg: str):
        self.lbl_status.setText(msg if msg else "Status: Ready")

    # ---------- Icon contrast helpers (sidebar) ----------
    def _tint_icon(self, icon: QIcon, color_hex: str) -> QIcon:
        if icon.isNull():
            return icon
        out = QIcon()
        color = QColor(color_hex)
        for sz in (16, 18, 20, 24, 28, 32):
            pm = icon.pixmap(sz, sz)
            if pm.isNull():
                continue
            tinted = QPixmap(pm.size())
            tinted.fill(Qt.transparent)
            painter = QPainter(tinted)
            painter.drawPixmap(0, 0, pm)
            painter.setCompositionMode(QPainter.CompositionMode_SourceIn)
            painter.fillRect(tinted.rect(), color)
            painter.end()
            out.addPixmap(tinted)
        return out if not out.isNull() else icon

    def _apply_nav_icon_contrast(self):
        use_light = hasattr(self, 'chkLightTheme') and self.chkLightTheme.isChecked()
        icon_color = '#101828' if use_light else '#e8e8e8'

        if not hasattr(self, '_nav_icon_base'):
            self._nav_icon_base = {}
            for key, btn in getattr(self, 'nav_buttons', {}).items():
                self._nav_icon_base[key] = btn.icon()

        for key in ('stt', 'tts'):
            btn = self.nav_buttons.get(key) if hasattr(self, 'nav_buttons') else None
            if not btn:
                continue
            base_icon = self._nav_icon_base.get(key, btn.icon())
            btn.setIcon(self._tint_icon(base_icon, icon_color))

    # ---------- Helpers ----------
    def _nav_button(self, text: str, icon: QIcon, key: str) -> QPushButton:
        btn = QPushButton(text, objectName="NavBtn")
        btn.setIcon(icon)
        btn.setIconSize(QSize(18, 18))
        btn.setCursor(Qt.PointingHandCursor)
        btn.clicked.connect(lambda: self._goto(key))
        self.nav_buttons[key] = btn
        return btn

    def _card(self, title: str, subtitle: str = "") -> QFrame:
        card = QFrame(objectName="Card")
        lay = QVBoxLayout(card)
        lay.setContentsMargins(18, 18, 18, 18)
        lay.setSpacing(10)

        lbl_t = QLabel(title)
        lbl_t.setStyleSheet("font-size:14pt; font-weight:900;")
        lay.addWidget(lbl_t)

        if subtitle:
            lbl_s = QLabel(subtitle)
            lbl_s.setObjectName("Subtle")
            lbl_s.setWordWrap(True)
            lay.addWidget(lbl_s)

        return card

    # ---------- Pages ----------
    def _page_home(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setSpacing(14)
        layout.setContentsMargins(0, 0, 0, 0)

        card = self._card(
            "Selamat datang 👋",
            "Pilih fitur di sidebar. Kamu bisa menyederhanakan teks, input suara (STT), bacakan (TTS), atau OCR gambar."
        )
        layout.addWidget(card)

        quick = self._card("Akses cepat", "Masuk cepat ke fitur yang paling sering dipakai.")
        q = quick.layout()

        row = QHBoxLayout()
        btn1 = QPushButton("Mulai Penyederhanaan", objectName="Primary")
        btn1.setCursor(Qt.PointingHandCursor)
        btn1.clicked.connect(lambda: self._goto("simplify"))
        row.addWidget(btn1)

        btn2 = QPushButton("Input Suara", objectName="Primary")
        btn2.setCursor(Qt.PointingHandCursor)
        btn2.clicked.connect(lambda: self._goto("stt"))
        row.addWidget(btn2)

        btn3 = QPushButton("OCR Gambar", objectName="Primary")
        btn3.setCursor(Qt.PointingHandCursor)
        btn3.clicked.connect(lambda: self._goto("ocr"))
        row.addWidget(btn3)

        q.addLayout(row)
        layout.addWidget(quick)

        layout.addItem(QSpacerItem(20, 20, QSizePolicy.Minimum, QSizePolicy.Expanding))
        return w

    def _page_simplify(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setSpacing(14)
        layout.setContentsMargins(0, 0, 0, 0)

        header = self._card(
            "Penyederhanaan Teks",
            "Masukkan teks formal lalu klik Sederhanakan. Kamu juga bisa Input Suara (STT) atau Bacakan (TTS)."
        )
        layout.addWidget(header)

        row = QHBoxLayout()
        row.setSpacing(14)

        left = self._card("Teks Asli (Formal)")
        l = left.layout()
        self.inputTextEdit = QTextEdit()   # wajib: dipakai controller
        self.inputTextEdit.setPlaceholderText("Tempel teks formal di sini…")
        l.addWidget(self.inputTextEdit)
        row.addWidget(left, 1)

        right = self._card("Hasil Penyederhanaan")
        r = right.layout()
        self.outputTextEdit = QTextEdit()  # wajib: dipakai controller
        self.outputTextEdit.setPlaceholderText("Hasil akan muncul di sini…")
        r.addWidget(self.outputTextEdit)
        row.addWidget(right, 1)

        layout.addLayout(row, 1)

        actions = QHBoxLayout()
        actions.setSpacing(10)

        self.btnMic = QPushButton("Input Suara", objectName="Primary")      # wajib: dipakai controller
        self.btnMic.setIcon(self.style().standardIcon(QStyle.SP_MediaPlay))
        self.btnMic.setIconSize(QSize(18, 18))

        self.btnSpeak = QPushButton("Bacakan", objectName="Primary")        # wajib: dipakai controller
        self.btnSpeak.setIcon(self.style().standardIcon(QStyle.SP_MediaVolume))
        self.btnSpeak.setIconSize(QSize(18, 18))

        self.btnSimplify = QPushButton("Sederhanakan", objectName="Success")  # wajib: dipakai controller
        self.btnClear = QPushButton("Bersihkan", objectName="Danger")         # wajib: dipakai controller

        for b in [self.btnMic, self.btnSpeak, self.btnSimplify, self.btnClear]:
            b.setCursor(Qt.PointingHandCursor)

        actions.addWidget(self.btnMic)
        actions.addWidget(self.btnSpeak)
        actions.addItem(QSpacerItem(20, 20, QSizePolicy.Expanding, QSizePolicy.Minimum))
        actions.addWidget(self.btnSimplify)
        actions.addWidget(self.btnClear)

        layout.addLayout(actions)
        return w

    def _page_stt(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setSpacing(14)
        layout.setContentsMargins(0, 0, 0, 0)

        card = self._card(
            "Input Suara (STT)",
            "STT (Speech-to-Text) mengubah suara menjadi teks. Tekan Mulai untuk mendengarkan, lalu tekan lagi untuk berhenti."
        )
        c = card.layout()

        self.stt_live = QTextEdit()
        self.stt_live.setPlaceholderText("Teks hasil STT akan tampil di sini…")
        c.addWidget(self.stt_live)

        row = QHBoxLayout()

        self.btnSTTToggle = QPushButton("Mulai / Stop", objectName="Success")
        self.btnSTTToggle.setCursor(Qt.PointingHandCursor)
        self.btnSTTToggle.setIcon(self.style().standardIcon(QStyle.SP_MediaPlay))
        self.btnSTTToggle.setIconSize(QSize(18, 18))
        self.btnSTTToggle.clicked.connect(self._proxy_click_mic)

        self.btnSTTToInput = QPushButton("Kirim ke Teks Asli", objectName="Primary")
        self.btnSTTToInput.setCursor(Qt.PointingHandCursor)
        self.btnSTTToInput.clicked.connect(self._send_stt_to_input)

        row.addWidget(self.btnSTTToggle)
        row.addItem(QSpacerItem(20, 20, QSizePolicy.Expanding, QSizePolicy.Minimum))
        row.addWidget(self.btnSTTToInput)

        c.addLayout(row)
        layout.addWidget(card, 1)
        return w

    def _page_tts(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setSpacing(14)
        layout.setContentsMargins(0, 0, 0, 0)

        card = self._card(
            "Bacakan (TTS)",
            "TTS (Text-to-Speech) membacakan teks dengan suara. Tombol Putar menggunakan hasil penyederhanaan."
        )
        c = card.layout()

        self.tts_preview = QTextEdit()
        self.tts_preview.setPlaceholderText("Teks untuk dibacakan (otomatis mengambil dari Hasil Penyederhanaan)…")
        c.addWidget(self.tts_preview)

        row = QHBoxLayout()

        self.btnTTSPlay = QPushButton("Putar", objectName="Success")
        self.btnTTSPlay.setCursor(Qt.PointingHandCursor)
        self.btnTTSPlay.setIcon(self.style().standardIcon(QStyle.SP_MediaVolume))
        self.btnTTSPlay.setIconSize(QSize(18, 18))
        self.btnTTSPlay.clicked.connect(self._proxy_click_speak)

        self.btnTTSStop = QPushButton("Stop", objectName="Danger")
        self.btnTTSStop.setEnabled(False)
        self.btnTTSStop.setToolTip("Stop TTS belum tersedia (engine speak belum mendukung stop).")

        row.addWidget(self.btnTTSPlay)
        row.addWidget(self.btnTTSStop)
        row.addItem(QSpacerItem(20, 20, QSizePolicy.Expanding, QSizePolicy.Minimum))

        c.addLayout(row)

        layout.addWidget(card, 1)
        return w

    def _page_ocr(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setSpacing(14)
        layout.setContentsMargins(0, 0, 0, 0)

        card = self._card(
            "OCR Gambar",
            "OCR mengambil teks dari gambar (foto dokumen/screenshot/scan). Pada tahap ini: pilih gambar sudah bisa, OCR-nya menyusul."
        )
        c = card.layout()

        self.ocr_result = QTextEdit()
        self.ocr_result.setPlaceholderText("Hasil OCR akan muncul di sini…")
        c.addWidget(self.ocr_result)

        row = QHBoxLayout()

        self.btnPickImage = QPushButton("Pilih Gambar", objectName="Primary")
        self.btnPickImage.setCursor(Qt.PointingHandCursor)
        self.btnPickImage.setIcon(self.style().standardIcon(QStyle.SP_DialogOpenButton))
        self.btnPickImage.setIconSize(QSize(18, 18))
        self.btnPickImage.clicked.connect(self._pick_image)

        self.btnRunOCR = QPushButton("Jalankan OCR", objectName="Success")
        self.btnRunOCR.setEnabled(False)
        self.btnRunOCR.setToolTip("OCR engine belum dipasang pada tahap ini.")

        self.btnOCRToInput = QPushButton("Kirim ke Teks Asli", objectName="Primary")
        self.btnOCRToInput.setEnabled(False)
        self.btnOCRToInput.setToolTip("Aktif setelah OCR menghasilkan teks.")
        self.btnOCRToInput.clicked.connect(self._send_ocr_to_input)

        row.addWidget(self.btnPickImage)
        row.addWidget(self.btnRunOCR)
        row.addItem(QSpacerItem(20, 20, QSizePolicy.Expanding, QSizePolicy.Minimum))
        row.addWidget(self.btnOCRToInput)

        c.addLayout(row)
        layout.addWidget(card, 1)
        return w

    def _page_settings(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setSpacing(14)
        layout.setContentsMargins(0, 0, 0, 0)

        card = self._card(
            "Pengaturan",
            "Kontras Tinggi membuat teks lebih tajam. Font Besar memperbesar tulisan agar lebih mudah dibaca."
        )
        c = card.layout()

        self.chkHighContrast = QCheckBox("Kontras Tinggi")
        self.chkLargeFont = QCheckBox("Font Besar")
        self.chkLightTheme = QCheckBox("Tema Terang")

        self.chkHighContrast.stateChanged.connect(self._apply_accessibility)
        self.chkLargeFont.stateChanged.connect(self._apply_accessibility)
        self.chkLightTheme.stateChanged.connect(self._apply_accessibility)

        c.addWidget(self.chkHighContrast)
        c.addWidget(self.chkLargeFont)
        c.addWidget(self.chkLightTheme)

        layout.addWidget(card)
        layout.addItem(QSpacerItem(20, 20, QSizePolicy.Minimum, QSizePolicy.Expanding))
        return w

    # ---------- Logic helpers (proxy ke controller) ----------
    def _proxy_click_mic(self):
        if hasattr(self, "btnMic") and self.btnMic:
            self.btnMic.click()

    def _send_stt_to_input(self):
        text = self.stt_live.toPlainText().strip()
        if not text:
            self.statusBar().showMessage("⚠️ Tidak ada teks STT untuk dikirim")
            return
        self.inputTextEdit.setPlainText(text)
        self.statusBar().showMessage("✅ Teks STT dikirim ke Teks Asli")
        self._goto("simplify")

    def _proxy_click_speak(self):
        out = self.outputTextEdit.toPlainText().strip()
        self.tts_preview.setPlainText(out)
        if not out:
            self.statusBar().showMessage("⚠️ Tidak ada teks hasil untuk dibacakan")
            return
        self.btnSpeak.click()

    def _pick_image(self):
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Pilih Gambar",
            "",
            "Images (*.png *.jpg *.jpeg *.bmp *.webp);;All Files (*)"
        )
        if not path:
            return
        self._ocr_image_path = path
        self.statusBar().showMessage(f"🖼️ Dipilih: {path}")
        QMessageBox.information(self, "OCR", "Gambar sudah dipilih.\nOCR-nya akan diaktifkan pada tahap berikutnya.")

    def _send_ocr_to_input(self):
        text = self.ocr_result.toPlainText().strip()
        if not text:
            self.statusBar().showMessage("⚠️ Tidak ada teks OCR untuk dikirim")
            return
        self.inputTextEdit.setPlainText(text)
        self.statusBar().showMessage("✅ Teks OCR dikirim ke Teks Asli")
        self._goto("simplify")

    # ---------- Accessibility ----------
    def _apply_accessibility(self, *_):
        use_light = hasattr(self, "chkLightTheme") and self.chkLightTheme.isChecked()
        base = LIGHT_QSS if use_light else BASE_QSS

        if hasattr(self, "chkHighContrast") and self.chkHighContrast.isChecked():
            qss = base + HIGH_CONTRAST_QSS
        else:
            qss = base
        self.setStyleSheet(qss)

        try:
            self._apply_nav_icon_contrast()
        except Exception:
            pass

        big = hasattr(self, "chkLargeFont") and self.chkLargeFont.isChecked()
        target_size = self._big_point_size if big else self._base_point_size

        app = QApplication.instance()
        base_font = QFont(self._base_app_font)
        base_font.setPointSize(target_size)

        if app:
            app.setFont(base_font)
        else:
            self.setFont(base_font)

        for w in (
            getattr(self, "inputTextEdit", None),
            getattr(self, "outputTextEdit", None),
            getattr(self, "stt_live", None),
            getattr(self, "tts_preview", None),
            getattr(self, "ocr_result", None),
        ):
            if w is not None:
                self._apply_textedit_font(w, base_font)

        self._big_font_enabled = big

    # ---------- Navigation ----------
    def _set_active_nav(self, key: str):
        for k, btn in self.nav_buttons.items():
            btn.setProperty("active", k == key)
            btn.style().unpolish(btn)
            btn.style().polish(btn)

        self._apply_nav_icon_contrast()

    def _goto(self, key: str):
        mapping = {"home": 0, "simplify": 1, "stt": 2, "tts": 3, "ocr": 4, "settings": 5}
        idx = mapping.get(key, 0)
        self.pages.setCurrentIndex(idx)

        titles = {
            "home": "Beranda",
            "simplify": "Penyederhanaan",
            "stt": "Input Suara (STT)",
            "tts": "Bacakan (TTS)",
            "ocr": "OCR Gambar",
            "settings": "Pengaturan",
        }
        self.page_title.setText(titles.get(key, "Beranda"))
        self._set_active_nav(key)
        self._apply_nav_icon_contrast()
        self.nav_changed.emit(key)

    def _show_help(self):
        QMessageBox.information(
            self,
            "Bantuan",
            "• STT (Speech-to-Text): suara -> teks\n"
            "• TTS (Text-to-Speech): teks -> suara\n"
            "• OCR: gambar -> teks (akan diaktifkan tahap berikutnya)\n"
            "• Kontras Tinggi: warna lebih tegas\n"
            "• Font Besar: memperbesar tulisan"
        )

    def _apply_textedit_font(self, te: QTextEdit, font: QFont) -> None:
        te.setFont(font)
        try:
            te.document().setDefaultFont(font)
        except Exception:
            pass

        try:
            cursor = te.textCursor()
            pos = cursor.position()

            cursor.select(QTextCursor.Document)
            fmt = QTextCharFormat()
            fmt.setFont(font)
            cursor.mergeCharFormat(fmt)

            cursor.clearSelection()
            cursor.setPosition(pos)
            te.setTextCursor(cursor)
        except Exception:
            pass
