from tkinter import *
from tkinter import messagebox
from datetime import datetime


class Customer(Frame):
    def __init__(self,clientsocket):
        super().__init__()
        self.clientsocket = clientsocket 

        self.pack()
        self.master.title("Customer Order")  #  title

        #-----------------------------------------------------------------------------------------------
        #ITEM ID LINE
        self.frame1 = Frame(self)
        self.frame1.pack(padx=5, pady=25)

        self.itemIDLabel = Label(self.frame1, text="ITEM ID: ")
        self.itemIDLabel.pack(padx=5, pady=5, side=LEFT)

        self.itemIDLabelEntry = Entry(self.frame1)
        self.itemIDLabelEntry.pack(padx=5, pady=5, side=LEFT)

        #-----------------------------------------------------------------------------------------------
        #Size Selection Line

        self.frame2 = Frame(self)
        self.frame2.pack(padx=5, pady=5)

        self.ItemSizeLabel = Label(self.frame2, text="Size: ")
        self.ItemSizeLabel.pack(padx=5, pady=5, side=LEFT)

        #Here there are 2 solution first basicly we could have chosen the first latter of the string becasue their value is related with that
        #This way at the end of the bottom we basicly called self.size.get() and get the balue like S M or L
        """
        self.ItemSizes = ["Small (S)", "Medium (M)", "Large (L)"]
        self.size = StringVar()
        self.size.set(self.ItemSizes[0][0]) First String First Letter

        for ItemSize in self.ItemSizes:
            self.ItemSizeSelection = Radiobutton(self.frame2, text=ItemSize, value=ItemSize[0], variable=self.size)
            self.ItemSizeSelection.pack(padx=5, pady=5, side=LEFT)
        """

        #Or basicly we evaluate the string and striping it and taking the Value in the middle of the () and called at the end of the value with
        #item_size = (self.size.get().split()[1])[1] -> Which is basicly doing getin Value for example Small (S) spliting then selecting the 1. index which is (S)
        #Then in the string we have 0-1-2  0 and 2 basicly () so in that case we again select the 1. index which is S and proccesing the value with it when button is pressed

        self.ItemSizes = ["Small (S)", "Medium (M)", "Large (L)"]
        self.size = StringVar()
        self.size.set(self.ItemSizes[0])

        for ItemSize in self.ItemSizes:
            self.ItemSizeSelection = Radiobutton(self.frame2, text=ItemSize, value=ItemSize, variable=self.size)
            self.ItemSizeSelection.pack(padx=5, pady=5, side=LEFT)

        #-----------------------------------------------------------------------------------------------
        #IF we wanted to do with checkbox style 
        """
        self.frame3 = Frame(self)
        self.frame3.pack(padx=5, pady=5)

        self.toppingsLabel = Label(self.frame3, text="Size: ")
        self.toppingsLabel.pack(padx=5, pady=5, side=LEFT)

        self.toppings = [("Small (S)", BooleanVar()), ("Medium (M)", BooleanVar()), ("Large (L)", BooleanVar())]

        for topping in self.toppings:
            self.toppingSelection = Checkbutton(self.frame3, text=topping[0], variable=topping[1])
            self.toppingSelection.pack(padx=5, pady=5, side=LEFT)
        
        
        """
        #-----------------------------------------------------------------------------------------------
        #Add to Cart button Part---------------------------------------------------
        self.frame3 = Frame(self)
        self.frame3.pack(padx=5, pady=5)

        self.Add_Card_Button = Button(self.frame3, text="       Add to Cart     ", command=self.add_cart)
        self.Add_Card_Button.pack(padx=5, pady=5, side=LEFT)

        #-----------------------------------------------------------------------------------------------

        # For showing the items (Listbox)
        self.frame4 = Frame(self)
        self.frame4.pack(padx=5, pady=5)

        self.ItemsLabel = Label(self.frame4, text="Items Added:")
        self.ItemsLabel.pack(pady=5)

        self.ItemsList = Listbox(self.frame4, width=40, height=6)
        self.ItemsList.pack(padx=5, pady=5)

        #-----------------------------------------------------------------------------------------------

        #Discount Part 
        self.frame5 = Frame(self)
        self.frame5.pack(padx=5, pady=25)

        self.DiscountLabel = Label(self.frame5, text="Discount Code: ")
        self.DiscountLabel.pack(padx=5, pady=5, side=LEFT)

        self.DiscountLabelEntry = Entry(self.frame5)
        self.DiscountLabelEntry.pack(padx=5, pady=5, side=LEFT)

        #-----------------------------------------------------------------------------------------------

        #Buttons for close and CheckoutPart

        self.frame6 = Frame(self)
        self.frame6.pack(padx=5, pady=5)

        self.Close_Button = Button(self.frame6, text="       Close     ", command=self.close)
        self.Close_Button.pack(padx=5, pady=5, side=LEFT)

        self.Checkout_Button = Button(self.frame6, text="Checkout & Pay", command=self.checkout)
        self.Checkout_Button.pack(padx=5, pady=5, side=LEFT)

        #-----------------------------------------------------------------------------------------------

    def add_cart(self):
        item_id = self.itemIDLabelEntry.get() 
        item_size = (self.size.get().split()[1])[1]
        if item_id !="":
            item_details = f"{item_id}-{item_size}" 
            self.ItemsList.insert(END,item_details)    #In order to insert to the List Box


    def checkout(self):
        discount = ""
        discount = discount+self.DiscountLabelEntry.get()
        orders =";".join(self.ItemsList.get(0,END))
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        message =f"order;{time};{discount};{orders}".encode()
        self.clientsocket.send(message)
        order_message = self.clientsocket.recv(1024).decode()
        print(order_message)
        order_message = order_message.split(";")
        if order_message[0] =="orderconfirmation":
            messagebox.showinfo("Success","Payment Completed\nTotal is "+order_message[1])
            self.ItemsList.delete(0, END)
            self.DiscountLabelEntry.delete(0, END)
        else:
            messagebox.showinfo("Failure","Payment Failed\n"+order_message[1])
            if order_message[1]=="Cart can not be Empty":
                pass
            elif order_message[1] =="Discount Code Does Not Exist":
                self.DiscountLabelEntry.delete(0, END)
            else:
                self.ItemsList.delete(END)
                
            


    def close(self):
        from Login import LoginScreen
        from socket import socket, AF_INET, SOCK_STREAM
        message ="closeconnection".encode()
        self.clientsocket.send(message)
        confirmed = self.clientsocket.recv(1024).decode()
        
        if confirmed == "closeconnectionsuccess":
            
            self.master.destroy()
            new_client = socket(AF_INET, SOCK_STREAM) #New socket connection for the new socket while server running for other users 
            new_client.connect(("127.0.0.1", 5000))
            servermsg = new_client.recv(1024).decode()
            if servermsg == "connectionsuccess":
                login = LoginScreen(new_client)
                login.mainloop()