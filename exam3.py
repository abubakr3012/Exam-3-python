# from abc import ABC,abstractmethod
# ### **Вопрос 1 – Классы и объекты**

# **RU:** Объясните, что такое класс и объект в Python. Приведите пример.
# **EN:** Explain what a class and an object are in Python. Give an example.
# **TJ:** Шарҳ диҳед, ки класс ва объект дар Python чистанд. Мисол биёред.

# #1 Class и чертеж ва объект и чизе ки ай руи хаму чертеж сохта шидагияй
# # мисол мо я чертежи хонара мекашем и метонем ай руйи хами чертеж чан хонае ки даркорай бсозем


# ### **Вопрос 2 – Атрибуты и методы**

# **RU:** Чем отличаются атрибуты класса и атрибуты экземпляра? Что такое методы и для чего они нужны?
# **EN:** What is the difference between class attributes and instance attributes? What are methods and why are they used?
# **TJ:** Атрибутҳои класс ва атрибутҳои объект чӣ фарқ доранд? Методҳо чистанд ва барои чӣ истифода мешаванд?

# атрибут классо атрибутоера меган ки барои хамаи класс кор мекнан ва хамаи методу атрибуто да у доступ доран
# атрибут объекто атрибутоеан ки тока да друни хаму метод кор мекнаву тока хаму метод истифодаш бурда метона
# метод гуфта ягон намуд возможноста меган ки хаму класс када метона. мисол гап задан, пилус, минус кадан

# ### **Вопрос 3 – Инкапсуляция**

# **RU:** Что такое инкапсуляция в Python и как реализовать защищённые или приватные атрибуты?
# **EN:** What is encapsulation in Python and how to implement protected or private attributes?
# **TJ:** Инкапсуляция дар Python чист ва чӣ гуна атрибутҳои махфӣ ё ҳифзшударо эҷод кардан мумкин аст?

# Инкапсулация я принсипи ООП ай ки барои скрыть кадани информацияхои даруни класс ва защита ай доступи берунахай

# ### **Вопрос 4 – Наследование**

# **RU:** Что такое наследование? Приведите пример, как создать дочерний класс от родительского.
# **EN:** What is inheritance? Give an example of creating a child class from a parent class.
# **TJ:** Наследгирӣ чист? Мисол биёред, ки чӣ гуна синфи фарзанд аз синфи падар эҷод мешавад.

# наследство яке ай принсипои ООП ай ки барои я кода чанд бор нанавистан истифода мешава

# ### **Вопрос 5 – Полиморфизм**

# **RU:** Объясните, что такое полиморфизм и приведите пример метода, который переопределяется в дочерних классах.
# **EN:** Explain what polymorphism is and give an example of a method overridden in child classes.
# **TJ:** Полиморфизм чист ва мисоли методеро диҳед, ки дар синфҳои фарзандӣ бознавсозӣ мешавад.


# полиморфизм и яке ай принсипои ООП ай ки да дурунш методе дора ки да я класс дига кор мекна да дига класс дига кора неки номошон якхелахай


# ##TASKS



# ## **Задача 1 – BankAccount / Счёт в банке / Ҳисоби бонкӣ**

# **RU:** Создайте класс `BankAccount` с атрибутами `owner` (строка) и `balance` (по умолчанию 0).
# Методы: `deposit(amount)` – пополнение, `withdraw(amount)` – снятие (если хватает средств, иначе `"Недостаточно средств"`), `__str__()` – вывод баланса.
# **Задача:** Создать счёт `"Alice"` с балансом 1000, внести 500, снять 2000 и вывести итоговый баланс.
# *Объяснение:* Проверяет создание класса, методы и контроль баланса.

# **EN:** Create a class `BankAccount` with attributes `owner` (string) and `balance` (default 0).
# Methods: `deposit(amount)`, `withdraw(amount)` (check if enough balance, otherwise print `"Insufficient funds"`), `__str__()`.
# **Task:** Create account `"Alice"` with 1000, deposit 500, withdraw 2000, print final balance.
# *Explanation:* Tests class creation, methods, and balance control.

# **TJ:** Синфи `BankAccount` бо хусусиятҳои `owner` (стринг) ва `balance` (бо арзиши 0) эҷод кунед.
# Методҳо: `deposit(amount)`, `withdraw(amount)` (агар маблағ кофӣ бошад, набошад `"Недостаточно средств"`), `__str__()`.
# **Вазифа:** Ҳисоби `"Alice"` бо 1000 эҷод кунед, 500 гузоред, 2000 бароред, натиҷаро чоп кунед.
# *Шарҳ:* Маҳорати эҷоди класс, метод ва идоракунии маблағро месанҷад.



# class BankAccount:
#     def __init__(self,owner:str,balance:int) -> None:
#         self.owner=owner
#         self.balance=balance
    
#     def deposit(self,a):
#         self.balance+=a
#     def withdraw(self,a):
#         if a<self.balance and a>0:
#             self.balance-=a
#         else:
#             print('Not meney')
#     def __str__(self) -> str:
#         return f'name {self.owner} balance {self.balance}'
# a=BankAccount('Alice',1000)
# a.deposit(500)
# print(a)
# a.withdraw(2000)
# print(a)


# ## **Задача 2 – Student / Студент / Синф Student**

# **RU:** Класс `Student` с атрибутами `name` и `score`.
# Метод `is_passed()` возвращает True, если балл >= 60.
# *Объяснение:* Проверка методов, условий и логики возврата True/False.

# **EN:** Class `Student` with attributes `name` and `score`.
# Method `is_passed()` returns True if score >= 60.
# *Explanation:* Tests method logic and conditional return of True/False.

# **TJ:** Синфи `Student` бо хусусиятҳои `name` ва `score`.
# Метод `is_passed()` True бармегардонад, агар хол >= 60 бошад.
# *Шарҳ:* Маҳорати метод ва шартҳои баргардонидани True/False-ро месанҷад.


# class Student:
#     def __init__(self,name,score) -> None:
#         self.name=name
#         self.score=score
    
#     def is_passes(self):
#         if self.score>=60:
#             return True
#         else:
#             return False

# std1=Student('name',200)
# print(std1.is_passes())


# ## **Задача 3 – User / Пользователь / Истифодабаранда**

# **RU:** Атрибуты: `login`, защищённый `__password`.
# Методы: `check_password(p)` → True/False, `change_password(old, new)`.
# *Объяснение:* Проверка инкапсуляции и методов для проверки и изменения пароля.

# **EN:** Attributes: `login`, protected `__password`.
# Methods: `check_password(p)` → True/False, `change_password(old, new)`.
# *Explanation:* Tests encapsulation and password handling methods.

# **TJ:** Хусусиятҳо: `login`, махфӣ `__password`.
# Методҳо: `check_password(p)` → True/False, `change_password(old, new)`.
# *Шарҳ:* Маҳорати инкапсуляция ва идоракунии паролро месанҷад.


# class User:
#     def __init__(self,login,password) -> None:
#         self._login=login
#         self.__password=password
    
#     def check_pass(self,p):
#         return p==self.__password
    
#     def change_password(self,new):
#         self.__password=new
#         return f'login {self._login} password {self.__password}'
# user1=User('Abubakr','1234')
# print(user1.check_pass('1234'))
# print(user1.change_password('3456'))




# ## **Задача 4 – Product / Товар / Маҳсулот**

# **RU:** Атрибуты: `name`, `price`, `quantity`.
# Метод `total_price()` → общая стоимость.
# *Объяснение:* Проверка расчёта на основе атрибутов.

# **EN:** Attributes: `name`, `price`, `quantity`.
# Method `total_price()` → total cost.
# *Explanation:* Tests calculation using attributes.

# **TJ:** Хусусиятҳо: `name`, `price`, `quantity`.
# Метод `total_price()` → арзиши умумӣ.
# *Шарҳ:* Маҳорати ҳисобкунии умумӣ бо истифода аз атрибутҳоро месанҷад.


# class Product:
#     def __init__(self,name,price,quantity) -> None:
#         self.name=name
#         self.price=price
#         self.quantity=quantity
    
#     def total_price(self):
#         return f'name {self.name}\nprice {self.price}\nquantity {self.quantity}\ntotal price {self.price*self.quantity}'

# prd=Product('Milk',10,5)
# print(prd.total_price())


# ## **Задача 5 – Rectangle / Прямоугольник / Мукаммал**

# **RU:** Атрибуты: `length`, `width`.
# Методы: `area()` – площадь, `perimeter()` – периметр.
# *Объяснение:* Проверка методов вычисления площади и периметра.

# **EN:** Attributes: `length`, `width`.
# Methods: `area()` – area, `perimeter()` – perimeter.
# *Explanation:* Tests area and perimeter calculations.

# **TJ:** Хусусиятҳо: `length`, `width`.
# Методҳо: `area()` – масоҳат, `perimeter()` – периметр.
# *Шарҳ:* Маҳорати ҳисоб кардани масоҳат ва периметрро месанҷад.


# class Rectangle:
#     def __init__(self,a,b) -> None:
#         self.a=a
#         self.b=b
    
#     def area(self):
#         return self.a*self.b
    
#     def perimeter(self):
#         return 2*(self.a+self.b)
    
# sh=Rectangle(5,8)
# print(sh.area())
# print(sh.perimeter())





# ## **Задача 6 – Car / Машина / Машина**

# **RU:** Атрибуты: `brand`, `year`.
# Метод `info()` → вывод данных.
# *Объяснение:* Проверка атрибутов и метода для вывода информации.

# **EN:** Attributes: `brand`, `year`.
# Method `info()` → print data.
# *Explanation:* Tests object attributes and information output method.

# **TJ:** Хусусиятҳо: `brand`, `year`.
# Метод `info()` → маълумотро чоп мекунад.
# *Шарҳ:* Маҳорати атрибутҳо ва чоп кардани маълумотро месанҷад.


# class Car:
#     def __init__(self,brand,year) -> None:
#         self.brand=brand
#         self.year=year
    
#     def info(self):
#         return f'Brand {self.brand}\nYear {self.year}'

# car1=Car('MERS W140',1996)
# print(car1.info())


# ## **Задача 7 – Car & Bike / Машина и Велосипед / Машина ва Велосипед**

# **RU:** Классы: `Car`, `Bike`.
# Метод `move()` → вывод того, как они двигаются.
# *Объяснение:* Проверка полиморфизма и переопределения методов.

# **EN:** Classes: `Car`, `Bike`.
# Method `move()` → print how they move.
# *Explanation:* Tests polymorphism and method overriding.

# **TJ:** Синфҳо: `Car`, `Bike`.
# Метод `move()` → намоиш медиҳад, ки чӣ гуна ҳаракат мекунанд.
# *Шарҳ:* Маҳорати полиморфизм ва бознавсозии методҳоро месанҷад.


# class Car:
#     def move(self):
#         return 'I can move with petrol'

# class Bike:
#     def move(self):
#         return 'I can move with foot'

# car=Car()
# bike=Bike()

# print(car.move())
# print(bike.move())


# ## **Задача 8 – Shape / Фигура / Шакл**

# **RU:** Класс `Shape`. Дочерние: `Rectangle`, `Circle`.
# Метод `area()`.
# *Объяснение:* Проверка наследования и вычисления площади для разных фигур.

# **EN:** Class `Shape`. Children: `Rectangle`, `Circle`.
# Method `area()`.
# *Explanation:* Tests inheritance and area calculation for different shapes.

# **TJ:** Синфи `Shape`. Фарзандон: `Rectangle`, `Circle`.
# Метод `area()`.
# *Шарҳ:* Маҳорати меросгирӣ ва ҳисобкунии масоҳатро месанҷад.


# class Shape:
#     def area(self):
#         pass
# class Rectangle(Shape):
#     def __init__(self,a,b) -> None:
#         self.a=a
#         self.b=b
    
#     def area(self):
#         return self.a*self.b

# class Circle(Shape):
#     def __init__(self,radius) -> None:
#         self.radius=radius

#     def area(self):
#         return 3.14*(self.radius**2)

# sh1=Rectangle(5,8)
# sh2=Circle(5)
# print(sh1.area())
# print(sh2.area())



# ## **Задача 9 – Transport / Транспорт / Нақлиёт**

# **RU:** Класс `Transport`. Дочерние: `Plane`, `Train`.
# Метод `speed()`.
# *Объяснение:* Проверка наследования и реализации методов в дочерних классах.

# **EN:** Class `Transport`. Children: `Plane`, `Train`.
# Method `speed()`.
# *Explanation:* Tests inheritance and child class method implementation.

# **TJ:** Синфи `Transport`. Фарзандон: `Plane`, `Train`.
# Метод `speed()`.
# *Шарҳ:* Маҳорати меросгирӣ ва иҷрои методҳоро месанҷад.


# class Transport(ABC):
#     @abstractmethod
#     def speed(self):
#         pass

# class Plane(Transport):
#     def __init__(self,a) -> None:
#         self.a=a

#     def speed(self):
#         print(f'Planes speed is {self.a}')

# class Train(Transport):
#     def __init__(self,a) -> None:
#         self.a=a

#     def speed(self):
#         print(f'Trains speed is {self.a}')

# pl=Plane(1000)
# tr=Train(500)
# pl.speed()
# tr.speed()



# ## **Задача 10 – Book / Книга / Китоб**

# **RU:** Атрибуты: `title`, `author`.
# Создать объект и вывести данные.
# *Объяснение:* Проверка создания объекта и доступа к атрибутам.

# **EN:** Attributes: `title`, `author`.
# Create an object and print data.
# *Explanation:* Tests object creation and attribute access.

# **TJ:** Хусусиятҳо: `title`, `author`.
# Объект эҷод кунед ва маълумотро чоп кунед.
# *Шарҳ:* Маҳорати эҷоди объект ва дастрасӣ ба атрибутҳоро месанҷад.


# class Book:
#     def __init__(self,title,author) -> None:
#         self.title=title
#         self.author=author
    
#     def info(self):
#         return f"Book's title {self.title}\nBook's author {self.author}\n"

# book1=Book('Shohnoma','Abdulqosim Firdavsi')
# book2=Book('Guliston','Sadii Sherozi')

# print(book1.info())
# print(book2.info())
