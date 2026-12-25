#Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.
from functools import reduce
Addition = lambda A , B : A + B

def main():
    Size=int(input("Enter How many elements :"))
    Data=[]
    
    print("Enter Elements : ")
    for i in range(Size):
        No=int(input())
        Data.append(No)

    print("Input Data :",Data)

    Rdata=reduce(Addition,Data)
    print("Data After reduce that is Addition :",Rdata)

if __name__=="__main__":
    main()