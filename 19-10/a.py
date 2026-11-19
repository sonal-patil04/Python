
# def my_func(n1, n2):
    
#     # print("Divisior: ", n1/n2)            #Output:float
#     print("Divisior: ", n1//n2)             
#     print("Remainder: ", n1%n2)

# my_func(n1=90, n2=20)


# WAF which accept the number and display the table of that number


def my_table(n):

    for i in range(1, 11):
        print( n * i)

n = int(input("Enter a number: "))
my_table(n)