forw=[]
visited=["MP","bihar","bengaulur"]

def visit(place):
    visited.append(place)
   
    
def backw():
    forw.append(visited.pop())
    print("Going Back")
    print(visited,end="   ")
    print("Backward",forw)
    
def frontw():
    visited.append(forw.pop(-1))
    print("Going Forward")
    print(visited,end="   ")
    print("Backward",forw)

visit("Gujrat")
visit("Jaipur")
visit("Pune")
visit("Mumbai")

print()
backw()
backw()    
frontw()