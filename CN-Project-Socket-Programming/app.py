from flask import Flask, render_template, request, jsonify
import threading
import socket
import time

app = Flask(__name__)
server_log = []
client_log = []
tcp_conn = None
browser_tcp_client = None
udp_socket = None

# TCP SERVER
def tcp_server():
    global tcp_conn
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("127.0.0.1", 65432))
    s.listen(1)
    server_log.append("TCP Server started on port 65432")
    tcp_conn, addr = s.accept()
    server_log.append(f"TCP Client connected: {addr}")
    while True:
        try:
            data = tcp_conn.recv(1024)
            if not data: break
            msg = data.decode().strip()
            server_log.append(f"TCP Client → {msg}")
            tcp_conn.sendall(data)
            client_log.append(f"TCP Server echoed → {msg}")
        except: break

# UDP SERVER
def udp_server():
    global udp_socket
    udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp_socket.bind(("127.0.0.1", 65433))
    server_log.append("UDP Server started on port 65433")
    while True:
        try:
            data, addr = udp_socket.recvfrom(1024)
            msg = data.decode().strip()
            server_log.append(f"UDP from {addr}: {msg}")
            udp_socket.sendto(data, addr)
            client_log.append(f"UDP echoed → {msg}")
        except:
            break

# FILE SERVER
def file_server():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("127.0.0.1", 65434))
    s.listen(1)
    server_log.append("File Server started on port 65434")
    conn, addr = s.accept()
    server_log.append(f"File client connected: {addr}")
    with open("received_file.txt", "wb") as f:
        while True:
            data = conn.recv(1024)
            if not data: break
            f.write(data)
    server_log.append("File received & saved as received_file.txt")
    conn.close()

# AUTO CONNECT FOR TCP
def auto_tcp_connect():
    global browser_tcp_client
    time.sleep(2)
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    for _ in range(10):
        try:
            s.connect(("127.0.0.1", 65432))
            browser_tcp_client = s
            client_log.append("TCP Connected!")
            return
        except: time.sleep(0.5)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/start", methods=["POST"])
def start():
    global server_log, client_log
    choice = request.json["choice"]
    server_log = [f"Starting {choice.upper()}..."]
    client_log = ["Ready!"]

    if choice == "tcp":
        threading.Thread(target=tcp_server, daemon=True).start()
        threading.Thread(target=auto_tcp_connect, daemon=True).start()
    elif choice == "udp":
        threading.Thread(target=udp_server, daemon=True).start()
        client_log.append("UDP Ready! Type below...")
    elif choice == "file":
        threading.Thread(target=file_server, daemon=True).start()
        client_log.append("Choose file & send!")

    return "ok"

@app.route("/send", methods=["POST"])
def send():
    msg = request.json["msg"].strip()
    type_ = request.json["type"]
    client_log.append(f"You → {msg}")

    if type_ == "tcp" and browser_tcp_client:
        try:
            browser_tcp_client.sendall((msg + "\n").encode())
        except:
            client_log.append("TCP Disconnected!")
    elif type_ == "udp":
        try:
            socket.socket(socket.AF_INET, socket.SOCK_DGRAM).sendto(
                msg.encode(), ("127.0.0.1", 65433))
        except:
            client_log.append("UDP Failed!")

    return "sent"

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get('file')
    if not file or file.filename == '':
        return "no file", 400
    client_log.append(f"Sending: {file.filename}")
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s.connect(("127.0.0.1", 65434))
        while True:
            data = file.stream.read(1024)
            if not data: break
            s.sendall(data)
        s.close()
        client_log.append(f"File sent: {file.filename}")
    except Exception as e:
        client_log.append(f"Failed: {e}")
    return "ok"

@app.route("/logs")
def logs():
    return jsonify({"server": server_log[-50:], "client": client_log[-50:]})

if __name__ == "__main__":
    print("OPEN → http://127.0.0.1:5000 | TCP + UDP + FILE = ALL WORKING!")
    app.run(port=5000, debug=False)