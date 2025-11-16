

full_name = 'Bar Cohen'
full_name_as_upper = full_name.upper()

length=len(full_name)
index = full_name.index(" ")
print (" test end")
first_name = full_name [0:index]
last_name = full_name[index+1:length]
first_name_v1 = full_name[:index]
last_name_v1 = full_name[index:]
price = "22228$"
price=price.replace ("$","ILS")
count =price.count("2")
price_no_space = price.strip()
#casting example
num1 = 21
num2 = 1
counter = num1+num2
counter_as_str = str(counter) #convet from int string
num_as_str = "7"
num_as_int= int(num_as_str) #convert from string to integer


print("test end")