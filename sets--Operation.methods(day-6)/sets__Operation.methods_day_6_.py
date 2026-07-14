#sets in Python

s={21,3,223,3029}
print(s)
#unindex
#print(s[0])

s1={1,2,3}
s2={3,4,5}
#union
s3=s1|s2
print(s3)

#interaction
s3=s1&s2
print(s3)

#differnce
s3=s1-s2
print(s3)

#symmatric
s3=s1^s2
print(s3)

#methods

s={10,20,30}
print(s)

#pop 
s.pop()
print(s)

#remove
#s.remove(30)
print()

#discard
s.discard(100)
print(s)

#add
s.add(40)
print(s)

#clear()
s.clear()
print(s)