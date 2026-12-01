# runtime error 
items = ['Orange', 'Banana']
# print(items[4])

# num = int(input("NUmber: "))

# compile time error

# print(item)




# try:
#     num = int(input("NUmber: "))
# except:
#     print("Kindly input a number instead")
# else:
#     print(num)
# finally:
#     print("Yoo i still dey here")
    

try:
    print(item[4])
# except IndexError as i:
#     print(f"Error: {i}")
    
# except NameError as n:
#     print(f"Error: {n}")

except Exception as e:
    print(f"Error: {e}")
    