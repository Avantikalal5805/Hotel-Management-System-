import mysql.connector as m 
import datetime

con = m.connect(user='root', password='root123', host='localhost', database='12B')
mycursor=con.cursor()

def customerdetails():
    name=input("Enter name:")
    phoneno = int(input("Enter phone number: "))
    address=input("Enter address:")
    indate=input("Enter check in date(yyyy-mm-dd):")
    outdate=input("Enter check out date(yyyy-mm-dd):")
    sql="insert into cusdata(name,phoneno,address,indate,outdate)values('{}',{},'{}','{}','{}')".format(name,phoneno,address,indate,outdate)
    mycursor.execute(sql)
    con.commit()

def roomtype():
    print("Do you want to see room type available : Enter Y or y for yes :")
    ch=input("enter your choice:")
    if ch=='y' or ch=='Y':
        sql="select * from room"
        mycursor.execute(sql)
        rows=mycursor.fetchall()
        for x in rows:
            print(x)
            
def pricing():
    print ("We have the following rooms for you:-")
    print ("1. type A(NON-A.C.)---->rs 4000 PN\-")
    print ("2. type B(A.C.)---->rs 6000 PN\-")
    print ("3. type C(Honeymoon Suite)---->rs 12000 PN\-")
    print ("4. type D(suite)---->rs 9000 PN\-")
    print ("5. type E(hostel type)---> rs 1000 PN\-")
    x=int(input("Enter Your Choice Please-> "))
    n=int(input("For How Many Nights Did You Stay: "))
    if(x==1):
        print ("You have opted room type A")
        s=4000*n
    elif (x==2):
        print ("You have opted room type B")
        s=6000*n
    elif (x==3):
        print ("You have opted room type C")
        s=12000*n
    elif (x==4):
        print ("You have opted room type D")
        s=9000*n
    elif (x==5):
        print("You have opted room type E")
    else:
        print ("please choose a room")
    print ("your room rent is =",s,"\n")
    
def restaurantmenuview():
    print("Do you want to see menu available : Enter 1 for yes :")
    ch=int(input("enter your choice:"))
    if ch==1:
       sql="select * from resto"
       mycursor.execute(sql)
       rows=mycursor.fetchall()
       for x in rows:
           print(x)
           
def orderitem(): 
    print("Do you want to see menu available : Enter 1 for yes :")
    ch=int(input("enter your choice:"))
    if ch==1:
        sql="select * from resto"
        mycursor.execute(sql)
        rows=mycursor.fetchall()
        for x in rows:
            print(x)
    print("do you want to purchase from above list:enter your choice:")
    total = 0
    while True:
        print("Enter 1-9 to order and enter 0 to stop ordering!")
        d=int(input("enter your choice:"))
        if(d==1):
            print("you have ordered Pasta")
            a=int(input("enter quantity: "))
            s=350*a
            print("your amount for Pasta is :",s,"\n")
            total+=s
        elif (d==2):
            print("you have ordered tea")
            a=int(input("enter quantity: "))
            s=30*a
            print("your amount for Tea is :",s,"\n")
            total+=s
        elif(d==3):
            print("you have ordered Coffee")
            a=int(input("enter quantity"))
            s=40*a
            print("your amount for Coffee is :",s,"\n")
            total+=s
        elif(d==4):
            print("you have ordered Cheese Pizza")
            a=int(input("enter quantity"))
            s=450*a
            print("your amount fopr Cheese Pizza is :",s,"\n")
            total+=s
        elif(d==5):
            print("you have ordered Cheese Sandwich")
            a=int(input("enter quantity"))
            s=200*a
            print("your amount for Cheese Sandwich is :",s,"\n")
            total+=s
        elif(d==6):
            print("you have ordered Veg Biriyani")
            a=int(input("enter quantity"))
            s=400*a
            print("your amount for Veg Biriyani is :",s,"\n")
            total+=s
        elif(d==7):
            print("you have ordered French Fries")
            a=int(input("enter quantity"))
            s=100*a
            print("your amount for French Fries is :",s,"\n")
            total+=s
        elif(d==8):
            print("you have ordered Paneer Shahi")
            a=int(input("enter quantity"))
            s=300*a
            print("your amount for Paneer Shahi is :",s,"\n")
            total+=s
        elif(d==9):
            print("you have ordered Naan")
            a=int(input("enter quantity"))
            s=90*a
            print("your amount for Naan is :",s,"\n")
            total+=s
        elif (d==0):
            break
        else:
            print("please enter your choice from the menu")
    print("Your total amount would be: ", total)

def Menuset():
    print("enter 1: To enter customer data")
    print("enter 2 : To view roomtype")
    print("enter 3 : For calculating room bill")
    print("enter 4 : For viewing restaurent menu")
    print("enter 5 : For restaurent bill")
    print("enter 7 : For exit:")
    
    option=int(input("please select an above option:"))
    if(option==1):
        customerdetails()
        again=input("\n want to run again y/n:")
        if (again.lower()=='y'):
            Menuset()
        else:
            quit()       
    elif(option==2):
        roomtype()
        again=input("\n want to run again y/n:")
        if (again.lower()=='y'):
            Menuset()
        else:
            quit()
    elif(option==3):
        pricing()
        again=input("\n want to run again y/n:")
        if (again.lower()=='y'):
            Menuset()
        else:
            quit() 
    elif(option==4):
        restaurantmenuview()
        again=input("\n want to run again y/n:")
        if (again.lower()=='y'):
            Menuset()
        else:
            quit() 
    elif(option==5):
        orderitem()
        again=input("\n want to run again y/n:")
        if (again.lower()=='y'):
            Menuset()
        else:
            quit() 
    elif(option==7):
        print('Thanks for visiting')
        quit()
    else:
        print("enter correct choice")
Menuset()
