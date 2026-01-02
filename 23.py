#  * --> pack unpack operator in python
#  * --> used to unpack the values from the list, tuple, set, dictionary
#  * --> used to pack the values into the list, tuple, set, dictionary

def add(*num): #[10,20,30,40,5,06,0,70,80,90]
    sum = 0
    for a in num:
        sum = sum + a
    print(sum)

add(10,20,30,40,5,0,70,80,90)
