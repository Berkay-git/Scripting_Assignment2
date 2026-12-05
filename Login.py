from tkinter import *
from tkinter import messagebox
from Admin import Admin
from Customer import Customer
class LoginScreen(Frame):

    def __init__(self,clientsocket):
        super().__init__()
        self.clientsocket = clientsocket

        #For the clear vision  we add padx?25 and pady=15 instead of levaing empty
        self.pack(padx=35, pady=15)
        self.master.title("Coffee Shop - Login")

        #Username Line
        self.frame1 = Frame(self)
        self.frame1.pack(padx=5, pady=5)

        self.userNameLabel = Label(self.frame1, text="Username: ")
        self.userNameLabel.pack(padx=5, pady=5, side=LEFT)
        self.userNameEntry = Entry(self.frame1)
        self.userNameEntry.pack(padx=5, pady=5, side=LEFT)

        #Paswordd Line----------------------
        self.frame2 = Frame(self)
        self.frame2.pack(padx=5, pady=5)

        self.passwordLabel = Label(self.frame2, text= "Password: ")
        self.passwordLabel.pack(padx=5, pady=5, side=LEFT)
        self.passwordEntry = Entry(self.frame2, show="*")
        self.passwordEntry.pack(padx=5, pady=5, side=LEFT)


        #Butons----------------------
        self.frame3 = Frame(self)
        self.frame3.pack(padx=5, pady=5)

        self.loginButton = Button(self.frame3, text="    Login    ", command=self.Login_Button)
        self.loginButton.pack(padx=5, pady=5, side=LEFT)

        self.customer = Button(self.frame3, text ="Continue as Customer", command=self.Continue_as_Customer_Button)
        self.customer.pack(padx=5, pady=5, side=LEFT)

    def Login_Button(self):
        username = self.userNameEntry.get()
        password = self.passwordEntry.get()
        information = f"login;{username};{password}".encode() #For the server format
        self.clientsocket.send(information)
        confirmed_information = self.clientsocket.recv(1024).decode()
        confirmed_information = confirmed_information.split(";")
        if confirmed_information[0] =="loginsuccess":
            messagebox.showinfo("Login Successful",f"Login successful, Welcome {confirmed_information[1]}")
            self.master.destroy()
            adm = Admin(self.clientsocket)
            adm.mainloop()
        else:
            messagebox.showinfo("Login Failed", "Login failed, Please try again...")

    def Continue_as_Customer_Button(self):
        Cusinformation = f"customerlogin".encode() #For the server format
        self.clientsocket.send(Cusinformation)
        confirmed_information = self.clientsocket.recv(1024).decode()
        self.master.destroy()
        cus = Customer(self.clientsocket)
        cus.mainloop()