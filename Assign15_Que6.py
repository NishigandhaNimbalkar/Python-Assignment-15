# Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.

from functools import reduce

MinimumNum = lambda A , B : B if A > B else A

def main():
    Size=int(input("Enter how many elements:"))
    Data=[]

    print("Enter elements :")
    for i in range(Size):
        No=int(input())
        Data.append(No)

    print("Input data : ",Data)

    RData=reduce(MinimumNum, Data)
    print("Reduce data that is Minimum Number :",RData)

    
if __name__=="__main__":
    main()