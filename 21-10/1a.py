# def get_max(*num):
#     if len(num)==0:
#         return None
#     max_num=num[0]
#     for n in num:
#         if n>max_num:
#             max_num=n
#         return max_num
# print(get_max(3,12,32,9,21))
# print(get_max('arush','Payal','zarina','Yogesh'))



# Longest lengh string
def longest_str(*str):
    
    max_str=str[0]

    for i in str:
        if len(i)>len(max_str):
            max_str=i
    return max_str
print(longest_str('hi','hello','good morning'))
