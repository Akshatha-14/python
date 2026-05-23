

def printing_all_elements(n,idx=0):
    if (idx==len(n)):
        return
    print(n[idx])
    printing_all_elements(n,idx+1)




a=['a','b','c','d']
print(printing_all_elements(a))


def fibonaci(n):
    if n==0:
        return 0
    if n==1:
        return 1
    else:
        return fibonaci(n-1)+fibonaci(n-2)
print(fibonaci(10))


f=open("l.py","r")
data=f.read(90)
print(data)
f.close()