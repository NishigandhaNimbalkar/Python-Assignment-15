# Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.

OddNumber = lambda No : (No % 2 !=0)

def main():
    Size=int(input("Enter how many elements: "))
    Data=[]

    print("Enter elements :")
    for i in range(Size):
        No=int(input())
        Data.append(No)

    print("Input Data : ",Data)

    FData=list(filter(OddNumber,Data))
    print("Filter Data : ",FData)

if __name__=="__main__":
    main()