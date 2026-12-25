# Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.
Sqaure = lambda No : No * No

def main():
    Size=int(input("Enter how many elements :"))

    Data=[]
    print("Enter element : ")
    for i in range(Size):
        No=int(input())
        Data.append(No)

    print("Input Data: ",Data)

    #MData =list(map(Increment,FData))
    Mdata=list(map(Sqaure,Data))

    print("Print data after map :",Mdata)
    
if __name__=="__main__":
    main()