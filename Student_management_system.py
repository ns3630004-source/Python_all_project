import os

print("please first write a file name \n")

file_name=input("enter your file name here \n ")

print("-" *  50)

# file se humne file mein likhna suru kiya hain.

def write():

    with open(file_name + ".txt","w")as f:

        for i in range(1,6):

         name=input("enter your 5 student name \n ")
         
         f.write(name + "\n")

         print("-" *  50)

    print("successfully student name save in a file")

    print("-" *  50)

  

#-------------------------------------------------------------------------------------------------------


# yha se hum data ko read krne ka program banaye hain


def read():

    with open(file_name + ".txt","r")as f:

       print(f.read())

       print("-" *  50)

       print("successfully read a file")


    print("-" *  50)


#-------------------------------------------------------------------------------------------------------


# yha se humne file mein naya name add krna suru kiya hain .


def new_add():

   with open(file_name + ".txt","a")as f:

      number=int(input("enter your number to stop the loop. \n"))

      print("-" * 50)

      for i in range(1,number+1):

        new_name=input("enter your new student name to store in a file \n ")

        f.write(new_name + "\n")

        print("-"*50)


    
   print("successfully new student name save in a file : ")

   

   


#-------------------------------------------------------------------------------------------------------------

# yha se hum student ka name search karenge ki file mein hain ki nhi.



def search_name():

    found=False

    search=input("enter your student name you have search \n")

    with open(file_name + ".txt","r") as f:

        for result in f:

         if search == result.strip() :

            found=True

            break

    if found == True:

       print("student name found in a file : ",search)

    else:

       print("not found any this student name in a file")

    print("-" *  50)

#-------------------------------------------------------------------------------------------------------------

# yha se humne file ko delte krne ke liye program banaya hain.

def delet_file():

   print("your file name is : ",file_name)

   print("-" * 50)

   delet_file_name=input("enter your file name to delete : \n")

   print("-" * 50)

   os.remove(delet_file_name + ".txt")

   print("your file is succesfully deleted \n")
   

#-------------------------------------------------------------------------------------------------------------





# yha se hum function calling suru kiye hain.


while True:

   print("0 for exit \n")  

   print("1 for write a student name in a file \n ") 

   print("2 for read a file \n ") 

   print("3 for add new student name in file: \n ")

   print("4 for search studet name in a file : \n")

   print("5 for delete a file you create a permanently : \n")

   print("-" *  50)

   print("IF your want to exit this program please choose 0 otherwise \nplease choose a 1 number to write a student name into a file then you choose any number \n")
   
   choice=int(input("enter your choice given below \n"))


   match choice:

      case 0:

         if choice == 0:

            print("thanks sir or madam using this project")

            break

         


      case 1:

         write()

         print("-" *  50)

         


      case 2:

         read()

         print("-" *  50)

      


      case 3:

         new_add()

         print("-" *  50)

         


      case 4:

         search_name()

         print("-" *  50)

         


      case 5:

         delet_file()

         print("thakyou sir using this project : ")

         break



      case _ :

         print("Invalid choice please a choose a number given below")
         