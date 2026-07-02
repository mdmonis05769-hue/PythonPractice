import socket
import platform
import getpass

print("=" * 40)
print("SERVER INFORMATION")
print("=" * 40)

print("Hostname:", socket.gethostname())
print("Current User:", getpass.getuser())
print("Operating System:", platform.system())
print("OS Version:", platform.release())
