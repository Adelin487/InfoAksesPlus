from __future__ import annotations

import queue
import time
from typing import Optional

import numpy as np
import sounddevice as sd
from PySide6.QtCore import QObject, Signal, QThread, Slot

from app.models.rules_models import RulesModel
from app.utils.text_simplifier import TextSimplifier
from app.utils.tts_engine import speak


class STTWorker(QObject):
    partial = Signal(str)
    finished = Signal(str)
    error = Signal(str)

    def __init__(
        self,
        samplerate: int = 16000,
        blocksize: int = 400,          # ~50ms @16kHz
        chunk_ms: int = 800,           # transcribe tiap ~0.8 detik
        max_queue_seconds: float = 10.0,
    ):
        super().__init__()
        self.samplerate = int(samplerate)
        self.blocksize = int(blocksize)
        self.chunk_ms = int(chunk_ms)
        self.max_queue_seconds = float(max_queue_seconds)

        self._stop_requested = False
        self._audio_q: "queue.Queue[np.ndarray]" = queue.Queue()
        self._stream: Optional[sd.InputStream] = None
        self._full_text: str = ""

    @Slot()
    def stop(self):
        self._stop_requested = True

        # 1) Paksa loop run() langsung kebuka (unblock queue.get)
        #    (lebih dulu kirim sentinel supaya exit cepat walau stream belum sempat ditutup)
        try:
            if self._audio_q is not None:
                self._audio_q.put_nowait(None)  # sentinel
        except Exception:
            pass

        # 2) Matikan mic secepatnya supaya “stop” terasa instan
        stream = self._stream
        self._stream = None  # putus reference dulu supaya tidak dipakai lagi

        if stream is not None:
            try:
                stream.stop()
            except Exception:
                pass
            try:
                stream.close()
            except Exception:
                pass


    def _audio_callback(self, indata, frames, _time, status):
        try:
            self._audio_q.put_nowait(indata.copy())
        except queue.Full:
            # buang 1 item lama biar latency tidak makin panjang
            try:
                _ = self._audio_q.get_nowait()
            except queue.Empty:
                pass


    @Slot()
    def run(self):
        try:
            from app.utils.stt_engine import transcribe_audio_chunk

            self._stop_requested = False
            self._full_text = ""

            max_items = max(1, int((self.max_queue_seconds * self.samplerate) / self.blocksize))
            self._audio_q = queue.Queue(maxsize=max_items)

            self._stream = sd.InputStream(
                samplerate=self.samplerate,
                channels=1,
                dtype="float32",
                blocksize=self.blocksize,
                callback=self._audio_callback,
            )
            self._stream.start()

            target_frames = int(self.samplerate * (self.chunk_ms / 1000.0))
            buffer = np.zeros((0,), dtype=np.float32)

            last_emit = 0.0

            while not self._stop_requested:
                try:
                    block = self._audio_q.get(timeout=0.05)
                except queue.Empty:
                    continue

                # Sentinel untuk paksa keluar cepat (dipush saat stop)
                if block is None:
                    break

                if self._stop_requested:
                    break

                block_mono = block[:, 0].astype(np.float32, copy=False)
                buffer = np.concatenate([buffer, block_mono])

                while buffer.size >= target_frames:
                    # kalau stop diminta, jangan proses chunk lagi
                    if self._stop_requested:
                        break

                    chunk = buffer[:target_frames]
                    buffer = buffer[target_frames:]

                    # cek lagi sebelum transcribe (transcribe itu blocking)
                    if self._stop_requested:
                        break

                    text = transcribe_audio_chunk(chunk, samplerate=self.samplerate)
                    if self._stop_requested:
                        break

                    if text:
                        if self._full_text:
                            self._full_text = (self._full_text + " " + text).strip()
                        else:
                            self._full_text = text.strip()

                        now = time.time()
                        if now - last_emit >= 0.15:
                            self.partial.emit(self._full_text)
                            last_emit = now

# Matikan stream dengan aman (kalau belum dimatikan di stop())
            try:
                if self._stream is not None:
                    self._stream.stop()
                    self._stream.close()
            finally:
                self._stream = None

            self.finished.emit(self._full_text.strip())

        except Exception as e:
            self.error.emit(str(e))

        finally:
            # pastikan stream selalu ditutup
            try:
                if self._stream is not None:
                    self._stream.stop()
                    self._stream.close()
            except Exception:
                pass
            self._stream = None




class MainController(QObject):
    def __init__(self, view):
        super().__init__()
        self.view = view

        self._stt_thread: Optional[QThread] = None
        self._stt_worker: Optional[STTWorker] = None

        rules = RulesModel().get_all()
        self.simplifier = TextSimplifier(rules)

        self.view.btnMic.clicked.connect(self.on_mic_clicked)
        self.view.btnSimplify.clicked.connect(self.on_simplify_clicked)
        self.view.btnSpeak.clicked.connect(self.on_speak_clicked)
        self.view.btnClear.clicked.connect(self.on_clear_clicked)

    @Slot()
    def on_mic_clicked(self):
        # Toggle start/stop
        if self._stt_thread is not None and self._stt_thread.isRunning() and self._stt_worker is not None:
            self.view.statusBar().showMessage("⏹️ Menghentikan rekaman...")
            self.view.btnMic.setEnabled(False)
            self._stt_worker.stop()
            return

        self.view.statusBar().showMessage("🎙️ Mendengarkan... (klik lagi untuk stop)")
        self.view.btnMic.setText("⏹️ Stop")

        self._stt_thread = QThread()
        self._stt_worker = STTWorker(
            samplerate=16000,
            blocksize=800,
            chunk_ms=800,
        )
        self._stt_worker.moveToThread(self._stt_thread)

        self._stt_thread.started.connect(self._stt_worker.run)

        self._stt_worker.partial.connect(self._on_stt_partial)
        self._stt_worker.finished.connect(self._on_stt_done)
        self._stt_worker.error.connect(self._on_stt_error)

        self._stt_worker.finished.connect(self._stt_thread.quit)
        self._stt_worker.error.connect(self._stt_thread.quit)
        self._stt_thread.finished.connect(self._cleanup_stt)

        self._stt_thread.start()

    @Slot(str)
    def _on_stt_partial(self, text: str):
        self.view.inputTextEdit.setPlainText(text)

    @Slot(str)
    def _on_stt_done(self, text: str):
        self.view.btnMic.setEnabled(True)
        self.view.btnMic.setText("🎙️ Input Suara")

        if text.strip():
            self.view.inputTextEdit.setPlainText(text)
            self.view.statusBar().showMessage("✅ Selesai mendengarkan")
        else:
            self.view.statusBar().showMessage("⚠️ Tidak ada suara terdeteksi")

    @Slot(str)
    def _on_stt_error(self, msg: str):
        self.view.btnMic.setEnabled(True)
        self.view.btnMic.setText("🎙️ Input Suara")
        self.view.statusBar().showMessage(f"❌ STT error: {msg}")

    @Slot()
    def _cleanup_stt(self):
        if self._stt_worker:
            self._stt_worker.deleteLater()
        if self._stt_thread:
            self._stt_thread.deleteLater()

        self._stt_worker = None
        self._stt_thread = None
        self.view.btnMic.setEnabled(True)
        self.view.btnMic.setText("🎙️ Input Suara")

    @Slot()
    def on_simplify_clicked(self):
        text = self.view.inputTextEdit.toPlainText()
        result = self.simplifier.simplify(text)
        self.view.outputTextEdit.setPlainText(result)

    @Slot()
    def on_speak_clicked(self):
        text = self.view.outputTextEdit.toPlainText()
        speak(text)

    @Slot()
    def on_clear_clicked(self):
        self.view.inputTextEdit.clear()
        self.view.outputTextEdit.clear()
        self.view.statusBar().showMessage("🧹 Teks dibersihkan")
