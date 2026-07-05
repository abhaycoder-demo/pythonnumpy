# print("hello \n abhay,how are you ")#
#name="abhay"
#age=22
#print(type(name))
#a=18
#a+=1
#b=8
#print(a+b)print(a+b)
#print(a-b)
#print(a*b) 
#print(a/b)
#remender=a%b
#print(remender)
#print(a)

#a=input("enter your name :")
#print("welcomwe",a)3
#a= int(input("value of a is :"))
#b= int(input("value of b is :"))
#sum = a+b
#print(sum)
#a = int(input("value of a is "))
# = int(input("value of b is "))

#avg = (a + b) / 2
#print(avg)
#age=int(input("enter age"))
#if age>=18:
 #print("you can vote")
 #print("thank you")
#else:
# print("you can not vote")


#color=input("enter color")
#if color=="red":
   # print ("stop")
#elif color=="yellow":
#    print("wait") 
#elif color=="green":
#    print("go")

#username = input("enter usrename ")
#password= input("enter password ")
#if username=="admin" and password=="pass":
#    print("login successfull")
#elif username !="admin":
#    print("wrong username")
#else:
#    print("wrong")

#n= int(input("enter number"))

#if n % 5==0:
#    print("multiple of 5")
#else:
 #   print("not multiple of 5")
 
 
 
                                                    # program of loop and concept of loop 

#i = 1
##while i<=5:        # i ,j,k is a iterator is used in loop as usual as counter
 ##   print(i)
 #   i +=1
    
    
#i=5
#while i>=1:
#        print(i)
#        i-=1




# program of table of any number using while loop 

#n = int(input("enter number"))
#i=1
#while i<=10:
 #  print (n*i)
 #  i+=1
                 
# string ="hellon abhayy "  

# for var in string :
#       print(var)    
                 
#

# for i in range(5):
#    print("abhay msihra")
#                                    program of using for loop 


# word  = "artificial"
# count=0
# for ch in word:
#    if ch== "a" or ch=="i" or ch=="e" or ch=="o" or ch=="u":

#     count +=1
# print("number of vowels",count)
                        #   program of range 
                        
                        
# for i in range(1,10,2):
#    print(i)

#                     program of sum of n natural number using for loop 





# sum = 0 
# for i in range(1,5+1):
#    sum+=i 
#    print (sum)

#                    program of function


# def hello():
#    print ("hello abhay mishra")
#    print ("hello abhay mishra")
   
# hello()


                     #  program of sum of two number using function input
# def sum (a,b):
#    s= a+b
#    return s
# ans = sum(3,4)
# print(ans)


#                          program to calculte factorial using function

# def factorial(n):
#    fact =1
#    for i in range (1,n+1):
#       fact = fact*i
     
#    return fact
   
# # n= int(input("enter number"))
# factorial(5)
# print(factorial(5))




#                                               string in python 
# word1 = "i love "
# word2 = "python"
# # aad of string is called concatenation
# print(word1+word2)     


#                                     operation on string 
# slice opetratiom :to break the string 

# word = "abhay"
# print(word[-4:-2])


#               formating in string 



# a=10
# b=5
# sum=a+b                    normal formating
# word="python"
# print("sum is {}".format(word))



# value based formating
# print("value of varible {}and {} ".format(8,2))


#                                              f string formating

# a= 10 
# b=5
# print (f"sum of {a} and {b} is {a+b}")


#                                            list in python

# marks = [45,67,89,90,23]
# print(marks[3])
# print(len(marks))



#                                             method in list
# l.append(value) : to add value at the end of list

# nums= [1,2,3,4,5]
# nums.append(6)
# print(nums)

# # l.insert(index,value) : to add value at specific index
# nums.insert(2,10)
# print(nums)

# # l.sort() : to sort the list in ascending order
# nums.sort()
# print(nums)

# # l.reverse() : to reverse the list
# nums.reverse()
# print(nums)


#                                             tuple in python
# tuple is immutable
# tup=(1,2,3,4,5)
# print (tup[2])

#                                             method in tuple
# t.index(value) : to find index of value
# tup=(1,2,3,4,5)
# # tup.index(2)
# # print(tup.index(1))


# # t.count(value) : to count occurence of value    
           
# tup.count(2)
# print(tup.count(2))



#                                               dictionary in python
# info = {
#    "name": "abhay",
#    "age": 18,
#    "sgpa": 9.1
# }              

# method of dictionary


# print(info.keys())
# print(info.items())
# print(info.get("age"))
# print(info.update({"age": 22}))



#                                               set in python

# s = {1,2,2,3}
# empty_set = set()  
                                             # a single bracess cules not represmt a set it represents a dictionary
                                             
#                                                  method in set
# s.add(4)   to add element in set
# s.remove(2)    to remove element from set
# s.clear()   to clear the set
# s.pop()    # to remove random element from set
# print((s))

# s1={1,2,3}
# s2={3,4,5}
# print(s1.union(s2))



# print(s1.intersection(s2))



#  oops in pytuhon
# class student:
   
#    def __init__(self,name,cgpa):
#       self.name=name
#       self.cgpa=cgpa
      
      
# stud1 = student("abhay",3.4)
# stud2 = student("kumar",3.2)
# stud3 = student("mishra",3.6)

# print(stud1.cgpa)
# print(stud2.name)
# print(stud3.name)




                                             # pillor  in python
# encapsulation    (it is use wrap the data and function into single unit)
with open("sample.txt","r") as f:
   print(f.read())
























































