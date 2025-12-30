from kivy.app import App
from kivy.uix.label import Label
import http_handler
import wf_alert_handler

class demoApp(App):
    def build(self):
        data = http_handler.get_request("https://api.warframestat.us/pc/invasions")
        alerts = wf_alert_handler.split_alerts(data)
        rewards = []
        for alert in alerts:
            rewards.append(wf_alert_handler.get_alert_reward(alert))
        print(rewards)
        return Label(text=data)


if __name__ == '__main__':
    demoApp().run()