#Task 1: Change the size of the window to "600x450"
#Task 2: Change th title of window to "Crypto Message"

import customtkinter as ctk      
 #Import the customtkinter module as ctk.

root = ctk.CTk()                  
#Create the main application window using root = ctk.CTk().
root.geometry("600x450")          
#Set the window size to 600x450 using root.geometry().
root.resizable(False, False)      
#Disables window resizing (both horizontally and vertically)
root.title("Crypto Message")     
#Set the window title to "Message Encoder".

root.mainloop()            #Use .mainloop() to keep the window running.