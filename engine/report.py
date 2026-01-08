import json

def GenerateHTML():
    with open("telemetry.json") as f:
        data = json.load(f)

    rows = "".join(
        f"<tr><td>{e['time']}</td><td>{e['event']}</td><td>{e['data']}</td></tr>"
        for e in data
    )

    html = f"""
    <html>
    <head><title>Defense Simulation Report</title></head>
    <body>
    <h1>Simulation Report</h1>
    <table border="1">
    <tr><th>Time</th><th>Event</th><th>Data</th></tr>
    {rows}
    </table>
    </body>
    </html>
    """

    with open("report.html", "w") as f:
        f.write(html)
