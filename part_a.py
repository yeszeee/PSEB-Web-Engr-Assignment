#A.1

def greet ():
    print("Aslam o Alaikum! Welcome to Python Class.")  
greet() 

#A.2

def print_line():
    print("_" * 30)
    
print_line()
print("Report")
print_line()

#A.3

def greet_student(name):
    print(f"Wellcome, {name}")
    
greet_student("Ali")
greet_student("Ahmed")

#A.4

def show_info(name, city):
    print(f"{name} lives in city {city}.")
    
show_info("Ali", "Lahore")
    
#A.5

def table_of(n):
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")
        
table_of(7)


