import socket
import threading

HOST = '127.0.0.1'
PORT = 5000

def receive_messages(client_socket):
    """Runs in a background thread — continuously reads from the server."""
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                print("\n[Server closed the connection]")
                break
            print(f"\nServer: {message}")
            print("Client: ", end='', flush=True)   # re-show prompt
        except Exception:
            print("\n[Disconnected from server]")
            break

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((HOST, PORT))
        print("Connected to server\n")
    except ConnectionRefusedError:
        print("Could not connect. Make sure the server is running.")
        return

    # Start background thread to receive messages
    thread = threading.Thread(target=receive_messages, args=(client_socket,), daemon=True)
    thread.start()

    # Main thread handles sending
    while True:
        try:
            message = input("Client: ")
            if message.lower() == 'exit':
                print("Disconnecting...")
                client_socket.close()
                break
            client_socket.send(message.encode('utf-8'))
        except (BrokenPipeError, ConnectionResetError):
            print("[Lost connection to server]")
            break
        except KeyboardInterrupt:
            print("\nClient shutting down.")
            break

    client_socket.close()

if __name__ == "__main__":
    start_client()