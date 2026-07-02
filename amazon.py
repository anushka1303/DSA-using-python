list1=['NULL']*8
print(list1)

def update(i,val):
    list1[i]=val
    
def display(i):
    print("Display slot:",list1[i])
    
def find(product):
    if product in list1:
        print(product," Found!")    
    else:
        print(product," not found!")
        
def full():
    if 'NULL' in list1:
        print("Belt is not full")   
    else:
        print("Belt full")
        

update(0,"kurti")
update(1,"pant")
update(2,"shirt")
update(3,"corset")
print(list1)
display(2)
find("kurti")
full()