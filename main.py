from kivy.app import App
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.utils import platform

DEFAULT_EXAM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSf9mvrGw213Pkg-s2D3PPduKRf1zumYA9Bjta7A9OIsIIDwJg/viewform"

class ExamHome(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=dp(22), spacing=dp(14), **kwargs)
        self.add_widget(Label(text="[b]SMANGGAR EXAM[/b]", markup=True, font_size="28sp", size_hint_y=None, height=dp(60)))
        self.add_widget(Label(text="Portal ujian digital SMAN Pesanggaran", font_size="15sp", size_hint_y=None, height=dp(32)))
        self.url = TextInput(text=DEFAULT_EXAM_URL, hint_text="Tautan ujian", multiline=False, size_hint_y=None, height=dp(54))
        self.add_widget(self.url)
        open_btn = Button(text="BUKA UJIAN", size_hint_y=None, height=dp(58))
        open_btn.bind(on_release=self.open_exam)
        self.add_widget(open_btn)
        self.status = Label(text="Pastikan tautan ujian benar sebelum memulai.", halign="center", valign="middle")
        self.status.bind(size=lambda *_: setattr(self.status, "text_size", self.status.size))
        self.add_widget(self.status)
        self.add_widget(Label(text="Versi prototipe • Penguncian perangkat belum aktif", font_size="12sp", size_hint_y=None, height=dp(38)))

    def open_exam(self, *_):
        url = self.url.text.strip()
        if not (url.startswith("https://") or url.startswith("http://")):
            self.status.text = "Tautan tidak valid. Gunakan alamat yang diawali https://"
            return
        try:
            if platform == "android":
                from jnius import autoclass
                Intent = autoclass("android.content.Intent")
                Uri = autoclass("android.net.Uri")
                PythonActivity = autoclass("org.kivy.android.PythonActivity")
                intent = Intent(Intent.ACTION_VIEW, Uri.parse(url))
                PythonActivity.mActivity.startActivity(intent)
            else:
                import webbrowser
                webbrowser.open(url)
            self.status.text = "Tautan ujian dibuka. Selesaikan ujian pada halaman yang tampil."
        except Exception as exc:
            self.status.text = "Gagal membuka tautan: " + str(exc)

class SmanggarExamApp(App):
    title = "SMANGGAR EXAM"
    def build(self):
        return ExamHome()

if __name__ == "__main__":
    SmanggarExamApp().run()
