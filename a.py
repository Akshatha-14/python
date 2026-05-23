def find_word(word):
    with open("l.txt","r")as f:
        data=f.read()
    if word in data:
        return True
    return False
        
print(find_word("kkkk"))




def find_line(word):
    data=True
    l=1
    with open("l.txt","r")as f:
        while data:
            data=f.readline()
            if word in data:
                return l
            l+=1
print(find_line("learning"))






with open("l.txt","r") as f:
    data=f.read()
f=open("l.txt","w")
new=data.replace("python","java")
f.write(new)
f.close()
        





    
f=open("sample.txt","w")
f.write("1,2,3,4,55,66,99,888")
f.close()

with open("sample.txt","r") as f:
    data=f.read()

nums=data.split(",")
print(nums)
a=[]
for i in range(len(nums)):
    if int(nums[i])%2==0:
        a.append(int(nums[i]))
    else:
        i=i+1
print(a)



