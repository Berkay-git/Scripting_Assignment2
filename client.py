from socket import *
from Login import *
SERVER = "127.0.0.1"
PORT = 5000

client = socket(AF_INET,SOCK_STREAM)
client.connect((SERVER, PORT))
while True:
    servermsg = client.recv(1024).decode()
    if servermsg =="connectionsuccess":
        print("Connection Success")
        new_client = LoginScreen(client)
        new_client.mainloop()
        break
    else:
        print("Connection Failed")
        break
client.close()