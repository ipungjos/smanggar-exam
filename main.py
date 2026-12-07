from kivy.app import App
from kivy.metrics import dp
from kivy.utils import platform
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.graphics import Color, RoundedRectangle

DEFAULT_EXAM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSf9mvrGw213Pkg-s2D3PPduKRf1zumYA9Bjta7A9OIsIIDwJg/viewform"


class SmanggarWebView:
    """Native Android WebView overlay shown above the Kivy screen."""
    def __init__(self, activity):
        from jnius import autoclass, PythonJavaClass, java_method

        self.activity = activity
        self.LinearLayout = autoclass("android.widget.LinearLayout")
        self.TextView = autoclass("android.widget.TextView")
        self.Button = autoclass("android.widget.Button")
        self.WebView = autoclass("android.webkit.WebView")
        self.WebViewClient = autoclass("android.webkit.WebViewClient")
        self.Color = autoclass("android.graphics.Color")
        self.View = autoclass("android.view.View")
        self.LayoutParams = autoclass("android.view.ViewGroup$LayoutParams")
        self.LinearLayoutParams = autoclass("android.widget.LinearLayout$LayoutParams")

        class BackListener(PythonJavaClass):
            __javainterfaces__ = ["android.view.View$OnClickListener"]
            __javacontext__ = "app"

            def __init__(listener_self, owner):
                super().__init__()
                listener_self.owner = owner

            @java_method("(Landroid/view/View;)V")
            def onClick(listener_self, view):
                listener_self.owner.go_back()

        self.back_listener = BackListener(self)
        self.container = self.LinearLayout(activity)
        self.container.setOrientation(1)
        self.container.setBackgroundColor(self.Color.WHITE)

        self.header = self.LinearLayout(activity)
        self.header.setOrientation(0)
        self.header.setGravity(16)
        self.header.setBackgroundColor(self.Color.parseColor("#0F766E"))

        self.back_button = self.Button(activity)
        self.back_button.setText("KEMBALI")
        self.back_button.setTextColor(self.Color.WHITE)
        self.back_button.setBackgroundColor(self.Color.parseColor("#115E59"))
        self.back_button.setOnClickListener(self.back_listener)
        density = activity.getResources().getDisplayMetrics().density
        header_height = int(54 * density)
        button_width = int(116 * density)
        self.header.addView(
            self.back_button,
            self.LinearLayoutParams(button_width, header_height)
        )

        self.header_title = self.TextView(activity)
        self.header_title.setText("SMANGGAR EXAM")
        self.header_title.setTextColor(self.Color.WHITE)
        self.header_title.setTextSize(16)
        self.header_title.setGravity(16)
        self.header.addView(
            self.header_title,
            self.LinearLayoutParams(-1, header_height)
        )

        self.webview = self.WebView(activity)
        settings = self.webview.getSettings()
        settings.setJavaScriptEnabled(True)
        settings.setDomStorageEnabled(True)
        settings.setLoadWithOverviewMode(True)
        settings.setUseWideViewPort(True)
        self.webview.setWebViewClient(self.WebViewClient())

        self.container.addView(
            self.header,
            self.LinearLayoutParams(-1, header_height)
        )
        self.container.addView(
            self.webview,
            self.LinearLayoutParams(-1, 0, 1.0)
        )
        self.container.setVisibility(self.View.GONE)
        self.activity.addContentView(
            self.container,
            self.LinearLayoutParams(-1, -1)
        )

    def open(self, url):
        self.webview.loadUrl(url)
        self.container.setVisibility(self.View.VISIBLE)

    def go_back(self):
        if self.webview.canGoBack():
            self.webview.goBack()
        else:
            self.container.setVisibility(self.View.GONE)


class ExamHome(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(
            orientation="vertical",
            padding=[dp(24), dp(34), dp(24), dp(24)],
            spacing=dp(16),
            **kwargs
        )
        with self.canvas.before:
            Color(0.04, 0.10, 0.16, 1)
            self.bg = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(18)])
        self.bind(pos=self._update_bg, size=self._update_bg)

        self.add_widget(Label(
            text="[b]SMANGGAR EXAM[/b]",
            markup=True,
            font_size="28sp",
            color=(0.35, 0.94, 0.78, 1),
            size_hint_y=None,
            height=dp(64)
        ))
        self.add_widget(Label(
            text="Portal Ujian Digital\nSMAN Pesanggaran",
            font_size="17sp",
            halign="center",
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(64)
        ))

        self.add_widget(Label(
            text="TAUTAN UJIAN",
            font_size="12sp",
            bold=True,
            color=(0.70, 0.82, 0.88, 1),
            size_hint_y=None,
            height=dp(24)
        ))
        self.url = TextInput(
            text=DEFAULT_EXAM_URL,
            hint_text="Tempel tautan ujian",
            multiline=False,
            size_hint_y=None,
            height=dp(54),
            font_size="13sp",
            foreground_color=(0.08, 0.12, 0.16, 1),
            background_color=(1, 1, 1, 1),
            padding=[dp(12), dp(16)]
        )
        self.add_widget(self.url)

        open_btn = Button(
            text="BUKA UJIAN",
            size_hint_y=None,
            height=dp(58),
            background_normal="",
            background_color=(0.05, 0.55, 0.48, 1),
            color=(1, 1, 1, 1),
            bold=True,
            font_size="16sp"
        )
        open_btn.bind(on_release=self.open_exam)
        self.add_widget(open_btn)

        self.status = Label(
            text="Pastikan tautan ujian benar sebelum memulai.",
            halign="center",
            valign="middle",
            color=(0.82, 0.89, 0.92, 1)
        )
        self.status.bind(size=lambda *_: setattr(self.status, "text_size", self.status.size))
        self.add_widget(self.status)

        self.add_widget(Label(
            text="V0.2 • WebView dalam aplikasi • Mode kiosk belum aktif",
            font_size="11sp",
            color=(0.62, 0.72, 0.78, 1),
            size_hint_y=None,
            height=dp(34)
        ))
        self.web = None

    def _update_bg(self, *_):
        self.bg.pos = self.pos
        self.bg.size = self.size

    def open_exam(self, *_):
        url = self.url.text.strip()
        if not url.startswith("https://"):
            self.status.text = "Tautan tidak valid. Gunakan alamat HTTPS."
            return
        try:
            if platform == "android":
                if self.web is None:
                    from jnius import autoclass
                    PythonActivity = autoclass("org.kivy.android.PythonActivity")
                    self.web = SmanggarWebView(PythonActivity.mActivity)
                self.web.open(url)
                self.status.text = "Google Forms dibuka di dalam SMANGGAR EXAM."
            else:
                import webbrowser
                webbrowser.open(url)
                self.status.text = "Pratinjau desktop dibuka di browser."
        except Exception as exc:
            self.status.text = "WebView gagal dibuka: " + str(exc)


class SmanggarExamApp(App):
    title = "SMANGGAR EXAM"

    def build(self):
        return ExamHome()


if __name__ == "__main__":
    SmanggarExamApp().run()
