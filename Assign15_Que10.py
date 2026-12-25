# Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

EvenNumber = lambda No :(No % 2==0)

def main():
    Size=int(input("Enter how many elements : "))
    Data=[]


    print("Enter Elemnets : ")
    for i in range(Size):
        No=int(input())
        Data.append(No)

    print("Input data :",Data)

    FData=list(filter(EvenNumber,Data))
    print("List of Even numbers :",FData)

    FData1=len(list(filter(EvenNumber,Data)))
    print("count of even numbers :",FData1)

if __name__=="__main__":
    main()