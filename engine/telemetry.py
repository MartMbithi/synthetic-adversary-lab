import json
from datetime import datetime

class Logger:
    def __init__(self, env):
        self.env = env
        self.events = []

    def Log(self, event, data):
        self.events.append({
            "time": datetime.utcnow().isoformat(),
            "env": self.env,
            "event": event,
            "data": data
        })

    def Flush(self):
        with open("telemetry.json", "w") as f:
            json.dump(self.events, f, indent=2)
