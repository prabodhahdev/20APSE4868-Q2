import socket
import threading

HOST = '127.0.0.1'
PORT = 5000

def receive_messages(conn):
    """Runs in a background thread — continuously reads from the client."""
    while True:
        try:
            message = conn.recv(1024).decode('utf-8')
            if not message:
                print("\n[Connection closed by client]")
                break
            print(f"\nClient: {message}")
            print("Server: ", end='', flush=True)   # re-show prompt
        except Exception:
            print("\n[Client disconnected]")
            break

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)
    print(f"Server started on port {PORT}")
    print("Waiting for a client connection...")

    conn, addr = server_socket.accept()
    print(f"Client connected from {addr}\n")

    # Start background thread to receive messages
    thread = threading.Thread(target=receive_messages, args=(conn,), daemon=True)
    thread.start()

    # Main thread handles sending
    while True:
        try:
            message = input("Server: ")
            if message.lower() == 'exit':
                print("Closing server...")
                conn.close()
                break
            conn.send(message.encode('utf-8'))
        except (BrokenPipeError, ConnectionResetError):
            print("[Client disconnected]")
            break
        except KeyboardInterrupt:
            print("\nServer shutting down.")
            break

    server_socket.close()

if __name__ == "__main__":
    start_server()