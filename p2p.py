import socket

#mrežna komunikacija

def start_server(port, on_message):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("0.0.0.0", port))
    s.listen(1)

    conn, addr = s.accept()
    data = conn.recv(4096)
    on_message(data)
    conn.close()

def send_message(ip, port, data):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((ip, port))
    s.sendall(data)
    s.close()
