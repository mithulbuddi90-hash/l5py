actual_cost = float(input("please enter the Actual Product Price: "))
sale_amount = float(input("please enter the Sale Price: "))

if(sale_amount > actual_cost):
    profit = sale_amount - actual_cost
    print("Total profit =",profit )
else:
    loss = actual_cost - sale_amount
    print("Total loss =",loss )