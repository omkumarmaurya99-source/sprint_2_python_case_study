# Brain of the project
# Contains Multiplicationtable class
def announce(func): # decorater it improves the readability and automation
    def wrapper(*args, **kwargs): # args(non-keyword argument) allows function to multiply without knowing how many ,its is a tuple
        print("\nGenerating multiplication tables...\n") # kwargs (keyword argumet) allows function to take named arguments,its a dict
        return func(*args, **kwargs) # return function is used to return the result to original function
    return wrapper #this is to return the modified function

class Multiplicationtable: # blueprint # OOP is used by defining a class, creating an object, using a constructor, and calling class methods.
    def __init__(self,start,end,mode): # initializes stores,start and end numbers and file mode
       self.start = start
       self.end = end 
       self.mode = mode # save file 

    @announce
    def multiply(self): # multiply function but runs after the decorator
       format_line = lambda n, i, result: f"{n} x {i} = {result}" # Lambda Function its helps to write code in single multiplication format
       txt_file = open("multiply.txt",self.mode)
       csv_file = open("multiply.csv",self.mode)
       html_file = open("multiply.html",self.mode) # used file handling to save output in txt,csv,html file
       
       if self.mode == "w": #overwrite mode when this is selected its writes header again
            html_file.write("<html><body><pre>\n")
            csv_file.write("Number,Multiplier,Result\n")
    
       for n in range (self.start, self.end +1): # start number se ending number 1 number bada hona chahiye tabhi work karega
          txt_file.write(f"Table of {n}\n")
          html_file.write(f"Table of {n}\n")
          print(f"\n Table of {n}") 
          for i in range(1, 11):
             result = n * i
             line = format_line(n, i, result)
             print(line)
             txt_file.write(line + "\n")
             html_file.write(line + "\n")
             csv_file.write(f"{n},{i},{result}\n")

          txt_file.write("\n")
          html_file.write("\n")
          
       if self.mode == "w":
         html_file.write("</pre></body></html>")

       txt_file.close()
       csv_file.close()
       html_file.close() #closing
 
start = input("Enter Your Number : ")
end = input("Enter Your Number : ")

if not start.isdigit() or not  end.isdigit(): # isdigit is used to verify if u r only using numbers
   print("Please enter a valid number")
elif int(start) > int(end) : # 1st number should be smaller or equal to get the table
     print("Start number should be less than or equal to end number")

else:
    start = int(start)
    end = int(end)
    choice = input("Enter 1 to Overwrite or 2 to Append: ") #for user to append or overwrite the files

    if choice == "1":
        mode = "w"
    elif choice == "2":
        mode = "a"
    else:
        print("Invalid choice")
        exit()  # stop program if invalid

    table = Multiplicationtable(start,end,mode) #create a object from blueprint
    table.multiply() # phone karo fucnction ko ki kaam kare 
    print("\nTables are saved in TXT,HTML AND CSV ")