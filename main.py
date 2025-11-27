# expense tracker project
expenses = []#list of all expenses in form of dictonary
print("Welcome to Expense Tracker : bhai pese hisab se use kiya kro")
while True:
    print("====MENU====")
    print("1.Add Expense")
    print("2.View All Expenses")
    print("3.View Total Kharcha")
    print("4.Exit")

    choice = int(input("Please Enter Your Choice :"))


# ADD Expenses
    if(choice == 1):
        date = input("kon se din ko pesa udaye : ")
        category = input("Kis type ka kharcha kayila : ")
        discription = input("kucho or batao ekra baare me : ")
        amount = float(input("kitane ka kharcha hua : "))

        expense={
            "date":date,
            "category":category,
            "discription":discription,
            "amount":amount
        }

        expenses.append(expense)
        print("Thik ho Jod det hayi Expense tohar")

#View All Expenses
    elif(choice==2):
        if(len(expenses)==0):
            print("bhai jake kuch lelo kuch")
        else:
            print("------yaha yaha tumne pese use kiye hai------")
            count=1
            for eachKharcha in expenses:
                print(f"Kharcha Number{count} ->{eachKharcha["date"]},{eachKharcha["category"]},{eachKharcha["discription"]},{eachKharcha["amount"]}")
# View total spending
    elif(choice==3):
        total=0
        for eachKharcha in expenses:
            total = total + eachKharcha["amount"]
        print("TOTAL KHARCHA = ",total)


# EXIT
    elif(choice==4):
        print("=====THANKU BHAI YAAD TOH AAYI AAPKO HAMARI=====")
        break
    

    else:
        print("Nashe me hai kya bhai")