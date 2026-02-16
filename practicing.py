


# with open("hai",'a') as file:
#     file.write("i am aslah")

# with open("hai", 'r') as file:
#     print(file.read())

# open("hello" ,"a").write("hai how are you ")

# print(open("hello","r").read())

# n = 1

# while n<10:
#     print(n)
#     n+=1

# import threading 
# import time 

# def squre(num):
#     print(f"Squre: {num*num}")
#     time.sleep(22)
#     print("squre seep complete")

# def cube(num):
#     print(f"Cube: {num*num*num}")
#     time.sleep(10)
#     print("cube seep complete")

# t1 = threading.Thread(target=squre,args=(1111,))
# t2 = threading.Thread(target=cube,args=(2222,))

# t1.start()
# t2.start()


try:
    print(200/0)
except:
    print("can't deveide by zero")
else:
    print("there is no problem in the code")
finally:
    print("everything is finished")