from flask import Flask, render_template, jsonify
import psutil

app = Flask(__name__)

def get_system_info():
    # CPU %
    cpu_percent = psutil.cpu_percent(interval=0.5)  # plus rapide et fiable

    # CPU fréquence
    cpu_freq = psutil.cpu_freq()
    cpu_freq_current = cpu_freq.current if cpu_freq else 0

    # RAM
    ram = psutil.virtual_memory()
    ram_used = ram.used / (1024**3)  # GB
    ram_total = ram.total / (1024**3)  # GB

    # Stockage
    disk = psutil.disk_usage('C:/')
    storage_used = disk.used / (1024**3)
    storage_total = disk.total / (1024**3)

    # JSON propre
    return {
        "cpu_percent": round(cpu_percent, 1),
        "cpu_freq": round(cpu_freq_current, 1),
        "ram_used": round(ram_used, 2),
        "ram_total": round(ram_total, 2),
        "storage_used": round(storage_used, 2),
        "storage_total": round(storage_total, 2)
    }

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/config")
def config():
    info = get_system_info()
    print("DEBUG: info", info)  # <- Ajoute ce print pour vérifier dans PyCharm
    return jsonify(info)

@app.route("/api/status")
def status():
    return jsonify({"status": "ON"})

if __name__ == "__main__":
    app.run(debug=True)
