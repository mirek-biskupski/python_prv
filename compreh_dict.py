#---------------------------------------------------------------------------------------
# Name:        module1
# Purpose:
#
# Author:      Mirek
#
# Created:     28.11.2026
# Copyright:   (c) Mirek 2026
# Licence:     <your licence>
# Use: new_dict ={key:value for (key, value) in zip(list1, list2)}
#---------------------------------------------------------------------------------------

def main():

# dictionary comprehension
    # Using range() function and no input list
    usingrange = {x:x*2 for x in range(12)}
    print("Using range(): ",usingrange)

    # Lists
    months = ["Jan", "Feb", "Mar", "Apr", "May", "June", "July", "Aug", "Sept", "Oct", "Nov", "Dec"]
    number = [1,2,3,4,5,6,7,8,9,10,11,12]

    # Using one input list
    numdict = {x:x**2 for x in number}
    print("Using one input list to create dict: ", numdict)

    # Using two input lists
    months_dict = {key:value for (key, value) in zip(number, months)}
    print("Using two lists: ", months_dict)



    week_days=['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    day_numbers=[1,2,3,4,5,6,7]

    dic_weekdays={key:value for (key, value) in zip(day_numbers, week_days)}
    print(dic_weekdays)
# dictionary comprehension



if __name__ == '__main__':
    main()
