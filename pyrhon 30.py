while True:
    name=input("enter name haea:")
    total=0
    while True:
        price=int(input ("enter amount here:"))
        quantity=int(input("enter quantity here:"))
        total+=price*quantity

        repeat=input("DO YOU WANT MORE ITEM?(yes/no)").lower()
        if repeat=="no":
            break
    print("/n-----BILL-----")
    print("name",name)
    print("amount to be paid",total)
    print("*****HAPPY SHOPPING*****")

    repeat1=input("DO YOU WANT OTHER CUSTOMER?(yes/no)").lower()
    if repeat1=="no":
        break


    












        



