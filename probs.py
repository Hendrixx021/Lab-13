class Locker:
  def __init__(self, name, pin):
    self.name= str(name)
    self.__pin= int(pin)
    self.__closed= True
    self.__wrong= 0
  def get_wrong(self):
    return self.__wrong
  def is_closed(self):
    return self.__closed
  def __stuck(self):
    if self.__wrong >= 3:
      self.__closed= False
      return True
    return False
  def is_stuck(self):
    return self.__stuck()
  def close(self):
    if self.is_stuck():
      print("Locker stuck.")
    elif self.__closed:
      print("Already closed")
    else:
      self.__closed= True
      print("Closed")
  def set_pin(self, pin):
    if self.is_closed() or self.is_stuck():
      print("Cannot change pin.")
      return self.__pin
    else:
      self.__pin= int(pin)
      print("Pin changed")
      return self.__pin
  def __str__(self):
    return f"Locker {self.name}: {'closed' if self.__closed else 'stuck' if self.__stuck() else 'open'}"
  def open(self, pin):
    if self.is_stuck():
      print("Locker stuck.")
    elif not self.is_closed() and not self.is_stuck():
      print("Already open.")
    elif pin != self.__pin:
      print("Wrong pin.")
      self.__wrong+=1
      if self.is_stuck():
        print("Locker stuck.")
    else:
      self.__closed = False
      self.__wrong= 0
      print("Open")

box= Locker("A12", 4410)
box.open(1111)
print(box.get_wrong())
box.open(2222)
print(box.get_wrong())
box.open(4410)
print(box)
print(box.get_wrong())
print(box.is_closed())
box.set_pin(5500)
box.open(5500)
box.close()
print(box)
box.open(4410)
box.open(1234)
box.open(9999)
print(box.is_stuck())
print(box)
box.open(5500)
box.close()
box.set_pin(1)

# prob 2

class Garage:
  def __init__(self, name, cars):
    self.name= name
    self.__cars= int(cars)
    self.__open= False
    self.__moves= 0
  def get_cars(self):
    return self.__cars
  def get_moves(self):
    return self.__moves
  def is_open(self):
    return self.__open
  def open_door(self):
    if self.is_open():
      print("Already open.")
    else:
      self.__open= True
      print("Door open.")
  def close_door(self):
    if self.__open == False:
      print("Already closed")
    else:
      self.__open= False
      print("Door closed")
  def __str__(self):
    return f"Garage {self.name}: {self.__cars} cars, {'open' if self.__open else 'closed'}"

  def __door_ok(self):
    if self.__open:
      return True
    else:
      return False
  def __space_ok(self, n):
    if self.__cars+n<6:
      return True
    else:
      return False
  def __cars_ok(self, n):
    if n <= self.__cars:
      return True
    else:
      return False
  def __ready_in(self, n):
    if self.__door_ok() and self.__space_ok(n):
      return True
    else:
      return False
  def can_enter(self, n):
    return self.__ready_in(n)
  def enter(self, n):
    if n <= 0:
      print("Invalid number.")
    elif not self.__open:
      print("Door  closed.")
    elif not self.__space_ok(n):
      print("Garage full")
    else:
      self.__cars+= n
      self.__moves+=1
      print(f"In: {n} car(s)")
  def leave(self, n):
      if n <= 0:
          print("Invalid number.")
      elif not self.__open:
          print("Door  closed.")
      elif self.__cars < n:
        print("Not enough cars")
      else:
        self.__cars-=n
        self.__moves+=1
        print(f"Out: {n} car(s)")
      

g = Garage("G1", 2)
print(g)
print(g.is_open())
print(g.get_cars())
print(g.get_moves())
g.close_door()
g.open_door()
g.open_door()
print(g)
print(g.can_enter(1))
print(g.can_enter(5))
g.enter(1)
print(g.get_cars())
print(g.get_moves())
g.enter(4)
g.enter(0)
g.leave(10)
g.leave(2)
print(g.get_cars())
g.leave(2)
g.close_door()
g.enter(1)
g.open_door()
g.open_door()
print(g.get_moves())
print(g)

try:
    with open("snacks.txt", "r") as file:
        rows = []
        for line in file:
            fields = line.strip().split(",")
            try:
                amount = int(fields[2])
            except (ValueError, IndexError):
                continue             
            rows.append([fields[0], fields[1], amount])

    sold = {}
    kinds = {}
    for name, snack, amount in rows:
        sold[name] = amount
        if snack not in kinds:
            kinds[snack] = []
        kinds[snack].append(name)

    print(len(rows))
    print("Sold:", sold)
    print("Kinds:", kinds)
    print(len(kinds["chips"]))

    with open("big.txt", "w") as out:
        for name, snack, amount in rows:
            if amount >= 3:
                out.write(name + "\n")

except FileNotFoundError:
    print("File not found.")
