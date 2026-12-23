#From a list of strings, use filter()to select strings longer than 3 characters, then use map() to convert
#them to uppercase.
def fun():
    list1=["gayatri ","trupti", "ram","maithili","raj","eshita","ab","abc"]
    print(f"list: {list1}")
    print(f"--"*20)
    gr_3=lambda n : len(n)>3
    #filter
    gr=list(filter(gr_3,list1))
    print(f"string longer than 3 : {gr}")
    #map
    upper_case=lambda n : n.upper()
    upper1=list(map(upper_case,gr))
    print(f"upper case string which is longer than 3 : {upper1}")
fun()