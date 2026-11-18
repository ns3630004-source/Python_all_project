
print("1 for create a file name \n"

      "2 for add new note in a file\n "

      "3 for read a file \n"

      "0 for exit \n"
)

print("-" * 60)

#--------------------------------------------------------------------------------

# yha pr pehele file ka name likhna important hain.

name=input("enter your file name to save as file name : \n")

#--------------------------------------------------------------------------------

# yha se  file mein note likhna suru hain.

def write():

    

    f=open(name+".txt","w")

    note=input("enter your note to to add in a file : ")

    f.write(note + "\n")

    f.close()

    print("-" * 60)

#--------------------------------------------------------------------------------

# yha se new data jayega file mein.


def addnew():

    f=open(name + ".txt","a")

    note2=input("enter your new note to add in a file : ")

    f.write(note2 + "\n")

    f.close()

    print("-" * 60)

#--------------------------------------------------------------------------------

# yha se file mein jo data ho read hoga 

def read():

    f=open(name+".txt","r")

    print(f.read())

    f.close()

    print("-" * 60)

#--------------------------------------------------------------------------------


while True:

    choice=int(input("enter your choice : \n"))

    match choice:

        case 0:

            if choice == 0 :

                print("thanks for using this project sir / madam ")
                break

#--------------------------------------------------------------------------------

        case 1:

            write()

            print("-" * 60)
#--------------------------------------------------------------------------------

        case 2 :

            addnew()

            print("-" * 60)

#--------------------------------------------------------------------------------

        case 3:

            read()

            print("-" * 60)


        case _ :

            print("invalid choice please choose a valid choice given below: ")

            print("-" * 60)


