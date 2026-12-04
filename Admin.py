from tkinter import *
from tkinter import messagebox

class Admin(Frame):
    def __init__(self,clientsocket):
        super().__init__()
        self.clientsocket = clientsocket 

        self.pack()
        self.master.title("Administrator Panel")  #  title

        #----------------------------------------------------------------
        #Radio Buttons

        self.frame1 = Frame(self)
        self.frame1.pack(padx=5, pady=5, anchor="w") #anchor w is for pushed to the left

        self.ReportLabel = Label(self.frame1, text="Select a Statistical Report:",font=("Arial", 10, "bold"))
        self.ReportLabel.pack(padx=(5,80),pady=10,anchor="w")

        self.Report_Types = ["Top-Selling Item", "Most Common Size per Item", "Most Profitable Category","Sales & Discount Summary","Highest Revenue Day"]
        self.size = StringVar()
        self.size.set(self.Report_Types[0])

        for Report_Type in self.Report_Types:
            self.ReportSelection = Radiobutton(self.frame1, text=Report_Type, value=Report_Type, variable=self.size)
            self.ReportSelection.pack(padx=5, pady=2,anchor="w")

        #----------------------------------------------------------------
        #Buttons

        self.frame2 = Frame(self)
        self.frame2.pack(padx=5, pady=5)

        self.Close_Button = Button(self.frame2, text="       Close     ", command=self.close)
        self.Close_Button.pack(padx=5, pady=(5,10), side=LEFT)

        self.Checkout_Button = Button(self.frame2, text="       Generate     ", command=self.generate)
        self.Checkout_Button.pack(padx=5, pady=(5,10), side=LEFT)



        #----------------------------------------------------------------

    def close(self):
        pass

    def generate(self):
        pass
