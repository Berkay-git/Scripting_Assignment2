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

        self.Report_Types = [("Top-Selling Item","report1"), ("Most Common Size per Item","report2"), ("Most Profitable Category","report3"),("Sales & Discount Summary","report4"),("Highest Revenue Day","report5")]
        self.size = StringVar()
        self.size.set(self.Report_Types[0][1])

        for Report_Type,report in self.Report_Types:
            self.ReportSelection = Radiobutton(self.frame1, text=Report_Type, value=report, variable=self.size)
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
        from Login import LoginScreen
        from socket import socket, AF_INET, SOCK_STREAM
        message ="closeconnection".encode()
        self.clientsocket.send(message)
        confirmed = self.clientsocket.recv(1024).decode()
        
        if confirmed == "closeconnectionsuccess":
            
            self.master.destroy()
            new_client = socket(AF_INET, SOCK_STREAM)  
            new_client.connect(("127.0.0.1", 5000))
            servermsg = new_client.recv(1024).decode()
            if servermsg == "connectionsuccess":
                login = LoginScreen(new_client)
                login.mainloop()

    def generate(self):
        report_type = self.size.get()
        report_title =""
        for title,code in self.Report_Types:
            if code ==report_type:
                report_title = title
                break

        self.clientsocket.send(report_type.encode())
        generated_document = self.clientsocket.recv(1024).decode()
        messagebox.showinfo(report_title,f"{generated_document}")
