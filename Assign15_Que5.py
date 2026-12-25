# Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.
from functools import reduce

MaximumNum = lambda A , B : A if A > B else B

def main():
    Size=int(input("Enter how many elements:"))
    Data=[]

    print("Enter elements :")
    for i in range(Size):
        No=int(input())
        Data.append(No)

    print("Input data : ",Data)

    RData=reduce(MaximumNum, Data)
    print("Reduce data that is maximum Number :",RData)

    
if __name__=="__main__":
    main()