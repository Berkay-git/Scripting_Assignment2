from socket import *
import threading
import re

class ClientThread(threading.Thread):
    def __init__(self,clientsocket,clientaddress):
        super().__init__()
        self.clientsocket = clientsocket
        self.clientaddress = clientaddress
        print("Connection Successful from ", self.clientaddress)

    def run(self):
        serverMsg = "connectionsuccess".encode()
        self.clientsocket.send(serverMsg)

        users_file_name ="users.txt"
        dicount_file_name ="discountcodes.txt"
        menu_file_name ="menu.txt"
        orders_file_name ="orders.txt"


        validation_users_file = re.compile(r'^([a-zA-Z0-9]+);([a-zA-Z0-9]+)$')
        validation_for_discount_file = re.compile(r'^$')
        validation_menu_file = re.compile(r'^$')
        validation_orders_file = re.compile(r'^$')

        users = {}

        while 1:
            clientMsg = self.clientsocket.recv(1024).decode()
            Formated_ClientMsg = clientMsg.split(";")

            if Formated_ClientMsg[0] =="login":
                try:
                    users_file = open(users_file_name,"r")
                    for line in users_file:
                        if re.match(validation_users_file,line):
                            username =re.match(validation_users_file,line).group(1)
                            password =re.match(validation_users_file,line).group(2)

                            if username not in users:
                                users[username] = password

                    users_file.close()

                except IOError:
                    print("File could not be opened")
                    exit(1)

                if (Formated_ClientMsg[1] in users) and (users[Formated_ClientMsg[1]] == Formated_ClientMsg[2]):
                    serverMsg = f"loginsuccess;{Formated_ClientMsg[1]}".encode()
                    self.clientsocket.send(serverMsg)

                else:
                    serverMsg = f"loginfail".encode()
                    self.clientsocket.send(serverMsg)

            elif Formated_ClientMsg[0]=="order":  #This is when Checkout&Pay is clicked
                pass

            elif Formated_ClientMsg[0]=="closeconnection": #This is when Close button is clicked
                pass

            elif Formated_ClientMsg[0]=="report1":
                pass

            elif Formated_ClientMsg[0]=="report2":
                pass

            elif Formated_ClientMsg[0]=="report3":
                pass

            elif Formated_ClientMsg[0]=="report4":
                pass

            elif Formated_ClientMsg[0]=="report5":
                pass























            if Formated_ClientMsg[0]=="customerlogin":
                serverMsg = f"customerloginsuccess".encode()
                self.clientsocket.send(serverMsg)

HOST = "127.0.0.1"
PORT = 5000
server = socket(AF_INET, SOCK_STREAM)
server.setsockopt(SOL_SOCKET,SO_REUSEADDR, 1)
server.bind((HOST, PORT))
while True:
    server.listen()
    clientsocket, clientaddress = server.accept()
    clientThread = ClientThread(clientsocket, clientaddress)
    clientThread.start()
