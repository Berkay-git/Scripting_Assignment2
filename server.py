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
        validation_for_discount_file = re.compile(r'^([A-Z0-9]+)$')
        validation_menu_file = re.compile(r'^(\d{3});([a-zA-Z]+);([a-zA-Z]+);(\d+\.\d+);(\d+\.\d+);(\d+\.\d+)$')
        validation_orders_file = re.compile(r'^(\d{4}\-\d{2}\-\d{2} \d{2}:\d{2}:\d{2});([YN]);(\d+\.\d+);([\d{3}\-A-Z\;]+)$')


        users = {}
        items ={}
        discount =[]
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

            elif Formated_ClientMsg[0]=="customerlogin":
                serverMsg = f"customerloginsuccess".encode()
                self.clientsocket.send(serverMsg)

            elif Formated_ClientMsg[0]=="order":  #This is when Checkout&Pay is clicked
                
                validated_order =True
                total_price = 0

                try:
                    menu_file = open(menu_file_name,"r")
                    for line in menu_file:
                        if re.match(validation_menu_file,line):
                            itemid =re.match(validation_menu_file,line).group(1)
                            name =re.match(validation_menu_file,line).group(2)
                            category =re.match(validation_menu_file,line).group(3)
                            small_price = re.match(validation_menu_file,line).group(4)
                            medium_price = re.match(validation_menu_file,line).group(5)
                            large_price = re.match(validation_menu_file,line).group(6)

                            if itemid not in items:
                                items[itemid] = {"name":name,"category":category,"S":small_price,"M":medium_price,"L":large_price}

                    menu_file.close()

                except IOError:
                    print("File could not be opened")
                    exit(1)

                try:
                    dicount_file = open(dicount_file_name,"r")
                    for line in dicount_file:
                        if re.match(validation_for_discount_file,line):
                            discount.append(re.match(validation_for_discount_file,line).group(1))
                    dicount_file.close()

                except IOError:
                    print("File could not be opened")
                    exit(1)

                if Formated_ClientMsg[2] not in discount and Formated_ClientMsg[2] !="":
                    validated_order = False
                    Discount_error = "orderfailure;Discount Code Does Not Exist".encode()
                    self.clientsocket.send(Discount_error)
                    
                if Formated_ClientMsg[3]!="" and validated_order:
                    for item in Formated_ClientMsg[3:]:  #-> This is for orders like item id and size check
                        item= (item.split("-"))
                        item_id = item[0]
                        item_size =item[1]
                            
                        if item_id not in items :
                            validated_order = False
                            ItemID_error = f"orderfailure;Provided item ID ({item_id}) does not exist".encode()
                            self.clientsocket.send(ItemID_error)                            
                            break

                        else:
                            total_price +=float(items[item_id][item_size])
                    
                if  Formated_ClientMsg[3]=="" and validated_order:
                    validated_order = False
                    Empty_error = "orderfailure;Cart can not be Empty".encode()
                    self.clientsocket.send(Empty_error)

                if validated_order:

                    if Formated_ClientMsg[2] =="":
                        servermessage = f"orderconfirmation;{total_price}".encode()
                        self.clientsocket.send(servermessage)
                    else:
                        discount.remove(Formated_ClientMsg[2])
                        dicount_file = open(dicount_file_name,"w")
                        dicount_file.write("\n".join(discount))
                        dicount_file.close()                     
                        discounted_price = float(total_price)-((float(total_price)/float(10)))
                        servermessage = f"orderconfirmation;{discounted_price}".encode()
                        self.clientsocket.send(servermessage)
     
            elif Formated_ClientMsg[0]=="closeconnection": #This is when Close button is clicked
                servermessage = f"closeconnectionsuccess".encode()
                self.clientsocket.send(servermessage)
                self.clientsocket.close()
                break
                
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
