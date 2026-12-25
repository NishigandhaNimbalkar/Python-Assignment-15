# Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.from functools import reduce
from functools import reduce

Multiplication = lambda A , B : A * B

def main():
    Size=int(input("Enter How many elements :"))
    Data=[]
    
    print("Enter Elements : ")
    for i in range(Size):
        No=int(input())
        Data.append(No)

    print("Input Data :",Data)

    Rdata=reduce(Multiplication,Data)
    print("Data After reduce that is Multiplication of list :",Rdata)

if __name__=="__main__":
    main()