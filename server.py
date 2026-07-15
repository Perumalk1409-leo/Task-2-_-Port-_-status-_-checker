import socket

def check_port(host, port):
    try:
        # Create a socket object
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)  # Timeout after 2 seconds

        # Try connecting to the host and port
        result = sock.connect_ex((host, port))

        if result == 0:
            print(f"Port {port} is OPEN on {host}.")
        else:
            print(f"Port {port} is CLOSED on {host}.")

        sock.close()

    except Exception as e:
        print("Error:", e)

# Main program
host = input("Enter the host (IP address or domain): ")
port = int(input("Enter the port number: "))

check_port(host, port)