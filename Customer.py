from tkinter import *
from tkinter import messagebox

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
        pass

    def close(self):
        pass

    def checkout(self):
        pass
    