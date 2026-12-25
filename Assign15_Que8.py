# Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

DivisibleBy5and3 = lambda No : No % 5==0 and No % 3==0

def main():
    Size = int(input("Enter how many elements :"))
    Data = []

    print("Enter Number :")
    for i in range(Size):
        No1=int(input())
        Data.append(No1)

    print("Input Data :",Data)

    FData=list(filter(DivisibleBy5and3,Data))
    print("list of numbers divisible by both 3 and 5 :",FData)

if __name__=="__main__":
    main()