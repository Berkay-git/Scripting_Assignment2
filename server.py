from socket import *
import threading
import re

users_lock = threading.RLock()
menu_lock = threading.RLock()
discount_lock = threading.RLock()
orders_lock = threading.RLock()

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

        while 1:
            clientMsg = self.clientsocket.recv(1024).decode()
            Formated_ClientMsg = clientMsg.split(";")

            if Formated_ClientMsg[0] =="login":

                with users_lock:
                    users = self.reading_user_file(users_file_name,validation_users_file)              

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
                discount =[]

                with menu_lock:
                    items = self.reading_menu_file(menu_file_name,validation_menu_file)

                with discount_lock:
                    discount = self.reading_discount_file(dicount_file_name,validation_for_discount_file)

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

                            order_text = f"\n{Formated_ClientMsg[1]};N;{total_price};{";".join(Formated_ClientMsg[3:])}"
                            with orders_lock:
                                self.writing_order_file(orders_file_name,order_text)

                            
                            servermessage = f"orderconfirmation;{total_price}".encode()
                            self.clientsocket.send(servermessage)
                        else:
                            discount.remove(Formated_ClientMsg[2])
                            self.writing_discount_file(dicount_file_name,discount)     
                            discounted_price = float(total_price)-((float(total_price)/float(10)))

                            order_text = f"\n{Formated_ClientMsg[1]};Y;{discounted_price};{";".join(Formated_ClientMsg[3:])}"
                            with orders_lock:
                                self.writing_order_file(orders_file_name,order_text)

                            servermessage = f"orderconfirmation;{discounted_price}".encode()
                            self.clientsocket.send(servermessage)
     
            elif Formated_ClientMsg[0]=="closeconnection": #This is when Close button is clicked
                servermessage = f"closeconnectionsuccess".encode()
                self.clientsocket.send(servermessage)
                self.clientsocket.close()
                break
                
            elif Formated_ClientMsg[0]=="report1":

                item_sold = {}

                with menu_lock:
                    items = self.reading_menu_file(menu_file_name,validation_menu_file)

                with orders_lock:
                    orders = self.reading_orders_file(orders_file_name,validation_orders_file)

                for order_information in orders.values():
                    items_couples_with_sizes =  order_information["ordered_items"].split(";")
                    for items_with_sizes in items_couples_with_sizes:
                        item_id = items_with_sizes.split("-")[0] # tHEN I AM again formating with coming data like 102-M i am spliting with respect to - and get the first part of the string which is id
                        if item_id not in item_sold:
                            item_sold[item_id] = 1
                        else:
                            item_sold[item_id] +=1

                Top_Selling = max(item_sold.values())
                values =[]
                for key,value in item_sold.items():
                    if value == Top_Selling:
                       item_name = items[key]["name"]
                       values.append(item_name)
                serverMsg = f"report1;{";".join(values)}".encode()
                self.clientsocket.send(serverMsg)

            elif Formated_ClientMsg[0]=="report2":

                item_sold = {}
                values = []

                with menu_lock:
                    items = self.reading_menu_file(menu_file_name,validation_menu_file)

                with orders_lock:
                    orders = self.reading_orders_file(orders_file_name,validation_orders_file)

                
                for order_information in orders.values():
                    items_couples_with_sizes =  order_information["ordered_items"].split(";")
                    for items_with_sizes in items_couples_with_sizes:
                        item_id = items_with_sizes.split("-")[0] # tHEN I AM again formating with coming data like 102-M i am spliting with respect to - and get the first part of the string which is id
                        item_size =items_with_sizes.split("-")[1]
                        if item_id not in item_sold:
                            item_sold[item_id] = {"L": 0, "M": 0, "S": 0}
                        item_sold[item_id][item_size] += 1

                for key,val in item_sold.items():
                    max_amount =max(val.values())
                    for size,amount in val.items():
                        if amount == max_amount:
                            item_name = items[key]["name"]
                            values.append(f"{item_name}-{size}")
                            break

                
                serverMsg = f"report2;{";".join(values)}".encode()
                self.clientsocket.send(serverMsg)

            elif Formated_ClientMsg[0]=="report3":
                coffee_Revenue = 0.0
                dessert_Revenue = 0.0
                

                with menu_lock:
                    items = self.reading_menu_file(menu_file_name,validation_menu_file)

                with orders_lock:
                    orders = self.reading_orders_file(orders_file_name,validation_orders_file)

                for order_information in orders.values():
                    items_couples_with_sizes =  order_information["ordered_items"].split(";")
                    isdiscount =  order_information["dis_applied"]

                    for items_with_sizes in items_couples_with_sizes:
                        item_id = items_with_sizes.split("-")[0] # tHEN I AM again formating with coming data like 102-M i am spliting with respect to - and get the first part of the string which is id
                        item_size =items_with_sizes.split("-")[1]

                        if isdiscount =="N":
                            
                            if items[item_id]["category"] == "Coffee":
                                coffee_Revenue += float(items[item_id][item_size])
                            else:
                                dessert_Revenue += float(items[item_id][item_size])

                        else:
                            if items[item_id]["category"] == "Coffee":
                                coffee_Revenue += float(items[item_id][item_size]) - ((float(items[item_id][item_size]))/10)
                            else:
                                dessert_Revenue += float(items[item_id][item_size]) - ((float(items[item_id][item_size]))/10)

                if coffee_Revenue>dessert_Revenue:
                    result = f"Coffee Catagory has highest total revenue with {coffee_Revenue}"

                elif coffee_Revenue<dessert_Revenue:
                    result = f"Dessert Catagory has highest total revenue {dessert_Revenue}"

                else:
                    result = f"Coffe and Dessert both have same total revenue {coffee_Revenue}"

                serverMsg = f"report3;{result}".encode()
                self.clientsocket.send(serverMsg)

            elif Formated_ClientMsg[0]=="report4":

                discount_count = 0
                total_count = 0
                total_revenue = 0.0

                with orders_lock:
                    orders = self.reading_orders_file(orders_file_name,validation_orders_file)

                for order in orders.values():
                    total_revenue +=float(order["total_price"])
                    if order["dis_applied"] == "Y":
                        discount_count += 1
                        total_count +=1
                    else:
                        total_count +=1

                serverMsg = f"report4;The total revenue:{total_revenue}\nTotal order:{total_count}\n{discount_count} of them discounted".encode()
                self.clientsocket.send(serverMsg)

            elif Formated_ClientMsg[0]=="report5":
                highest_revenue = -1
                with orders_lock:
                    orders = self.reading_orders_file(orders_file_name,validation_orders_file)

                for day,order in orders.items():
                    if float(order["total_price"])> highest_revenue:
                        highest_revenue = float(order["total_price"])
                        that_day = day
                    elif float(order["total_price"])==highest_revenue:
                        if (day>that_day):
                            that_day=day

                serverMsg = f"report5;Highest revenue is {highest_revenue} at {that_day}".encode()
                self.clientsocket.send(serverMsg)

    def reading_user_file(self,users_file_name,validation_users_file):
        users ={}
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
        return users

    def reading_menu_file(self,menu_file_name,validation_menu_file):
        items ={}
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
        return items

    def reading_discount_file(self,dicount_file_name,validation_for_discount_file):
        discount = []
        try:
            dicount_file = open(dicount_file_name,"r")
            for line in dicount_file:
                if re.match(validation_for_discount_file,line):
                    discount.append(re.match(validation_for_discount_file,line).group(1))
            dicount_file.close()

        except IOError:
            print("File could not be opened")
            exit(1)

        return discount

    def reading_orders_file(self,orders_file_name,validation_orders_file):
        orders = {}
        try:
            orders_file = open(orders_file_name,"r")
            for line in orders_file:
                if re.match(validation_orders_file,line):
                    day = re.match(validation_orders_file,line).group(1)
                    dis_applied =re.match(validation_orders_file,line).group(2)
                    total_price =re.match(validation_orders_file,line).group(3)
                    ordered_items =re.match(validation_orders_file,line).group(4)
                    if day not in orders:
                        orders[day] = {"dis_applied":dis_applied,"total_price":total_price,"ordered_items":ordered_items}

            orders_file.close()
        except IOError:
            print("File could not be opened")
            exit(1)
        return orders

    def writing_discount_file(self,dicount_file_name,discount):
        
        try:
            dicount_file = open(dicount_file_name,"w")
            dicount_file.write("\n".join(discount))
            dicount_file.close()  

        except IOError:
            print("File could not be opened")
            exit(1)

    def writing_order_file(self,orders_file_name,order_text):
        try:
            orders_file = open(orders_file_name,"a")
            orders_file.write(order_text)
            orders_file.close()

        except IOError:
            print("File could not be opened")
            exit(1)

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