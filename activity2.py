actual_cost = float (input("Please Enter The Actual Product Price"))
sales_amount = float (input("Please Enter The Sales Amount"))

if (sales_amount > actual_cost):
    amount = sales_amount - actual_cost
    print ("Total Profit = {0}".format(amount))
else:
    print("No Profit!!!")