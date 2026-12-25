# Write a lambda function using filter() which accepts a list of strings and returns a list having length greater than 5.

GreaterString = lambda Str1 : len(Str1) > 5

def main():
    Size=int(input("Enter  how many elements :"))

    Data=[]

    print("Enter String : ")
    for i in range(Size):
        Str1=input()
        Data.append(Str1)

    print("Input data : ",Data)

    FData=list(filter(GreaterString,Data))
    print("List of string having length greater than 5 :",FData)

if __name__=="__main__":
    main()

