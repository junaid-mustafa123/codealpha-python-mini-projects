"""
TASK : Stock Portfolio Tracker 
● Goal: Build a simple stock tracker that calculates total 
investment based on manually defined stock 
prices. 
● Simplified Scope: 
○ User inputs stock names and quantity. 
○ Use a hardcoded dictionary to define stock prices (e.g., {"AAPL": 180, "TSLA": 250}). 
○ Display total investment value and optionally save the result in a .txt or .csv file. 
● Key Concepts Used: dictionary, input/output, basic arithmetic, file handling 
(optional). """ 

print("------------------------------")
print("   Stock Portfolio Tracker     ")
print("------------------------------")
stock_prices = {
    "AAPL": 180,
    "TSLA": 250
}  

Stock1 = input("Enter Stock Name (AAPL,TSLA) : ").upper()
quantity1 = int(input("Enter Quantity : "))
Stock2 = input("Enter Stock Name (AAPL,TSLA) : ").upper()
if Stock1 not in stock_prices or Stock2 not in stock_prices:
    print("INVALID INPUT ❌")
    exit()
quantity2 = int(input("Enter Quantity : "))
if quantity1 == 0 or quantity2 == 0:
    print("---------------------------")
    print("INVALID NUMBER : ")
    print("---------------------------")
    exit()

price1 =stock_prices[Stock1]
price2 = stock_prices[Stock2]
total_investment = (price1*quantity1) + (price2*quantity2)
print("--------------------------------------")
print("Total_investment : ",total_investment)
print("----------------------------------------------")


with open("INVESTMENT_RECORD.txt",'w') as f:
    # try:
        f.write("------------------------------------------\n")
        f.write(f"Total investment is : {total_investment}\n")
        f.write("------------------------------------------\n")

  
