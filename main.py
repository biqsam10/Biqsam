import urllib.request, json
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle

def get_prices():
    url = "https://query1.finance.yahoo.com/v8/finance/chart/EURUSD%3DX?interval=1m&range=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    data = json.loads(urllib.request.urlopen(req, timeout=10).read())
    closes = data["chart"]["result"][0]["indicators"]["quote"][0]["close"]
    return [p for p in closes if p]

def rsi(prices, period=14):
    gains, losses = [], []
    for i in range(1, len(prices)):
        d = prices[i] - prices[i-1]
        gains.append(max(d, 0))
        losses.append(max(-d, 0))
    avg_gain = sum(gains[-period:]) / period
    avg_loss = sum(losses[-period:]) / period
    if avg_loss == 0:
        return 100.0
    return 100 - (100 / (1 + avg_gain / avg_loss))

class BiqSam(App):
    def build(self):
        self.title = "Biq Sam"
        layout = BoxLayout(orientation="vertical", padding=30, spacing=20)
        with layout.canvas.before:
            Color(0.02, 0.08, 0.25, 1)
            self.bg = Rectangle(size=layout.size, pos=layout.pos)
        layout.bind(size=self.update_bg, pos=self.update_bg)
        self.label = Label(text="BIQ SAM\n\nEUR/USD", font_size=32, halign="center")
        btn = Button(text="CHECK SIGNAL", font_size=24, size_hint=(1, 0.25), background_color=(0.1, 0.5, 1, 1))
        btn.bind(on_press=self.check)
        layout.add_widget(self.label)
        layout.add_widget(btn)
        return layout

    def update_bg(self, instance, value):
        self.bg.size = instance.size
        self.bg.pos = instance.pos

    def check(self, instance):
        self.label.text = "BIQ SAM\n\nChecking..."
        try:
            prices = get_prices()
            price = prices[-1]
            r = rsi(prices)
            if r < 30:
                signal = "BUY"
            elif r > 70:
                signal = "SELL"
            else:
                signal = "WAIT"
            self.label.text = f"BIQ SAM\n\n{signal}\n\nPrice: {price:.5f}\nRSI: {r:.1f}"
        except Exception as e:
            self.label.text = f"BIQ SAM\n\nNo price yet\n{e}"

BiqSam().run()
