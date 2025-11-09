from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self,make, model, year):
      self.__make = make
      self.__model = model
      self.__year = year



    def get_make(self):
        return self.__make

    def set_make(self, new_make):
        input (f"enter {new_make}")
        self.make = new_make
        print (f'Vehicle make is now: {new_make}')


    def get_model(self):
        return self.__model 

    def set_model(self, new_model):
        input (f"enter {new_model}")
        self.model = new_model
        print (f'Vehicle model is now: {new_model}')


    def get_year(self):
        return self.__year

    def set_year(self, new_year):
        input (f"enter {new_year}")
        self.year = new_year
        print (f'Vehicle year is now: {new_year}')
   

    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass



class Truck(Vehicle):
    def __init__(self, make, model, year, bed_size, price):
      super().__init__(make, model, year)
      self.bed_size = bed_size
      self.price = price

    def start_engine(self):  
        print (f'The truck enginge sputters, then starts')


    def stop_engine(self):
        print (f'The truck enginge backfires then stops')  
            

    

class Car(Vehicle):
    def __init__(self, make, model, year, doors, price):
      super().__init__(make, model, year)
      self.doors = doors
      self.price = price

    def start_engine(self):  
        print (f'The car engine starts up quickly')


    def stop_engine(self):
        print (f'The engine has stopped')  




class Motorcycle(Vehicle):
    def __init__(self, make, model, year, displacement, price):
      super().__init__(make, model, year)
      self.displacement = displacement
      self.price = price
      
    def start_engine(self):  
        print (f'The engine roars to life')


    def stop_engine(self):
        print (f'The engine rumbles and stops')  



def vehicle_choice():
    print (""" 
    Choose your vehicle type:
    1 - Car
    2 - Truck
    3 - Motorcycle 
    4 - Shoes""")
   
    selected_vehicle = input('Enter your choice by number:  ')
    vehicle_make = input (f'Enter your vehicle make:  ')
    vehicle_model = input (f'Enter your vehicle model:  ')
    vehicle_year = input (f'Enter your vehicle year:  ')
    my_vehicle = ""
        

    if selected_vehicle == '1':
        doors = int(input ('How many doors? '))
        price = int(input('Enter vehicle price: $'))
        my_vehicle = Car
        return Car(vehicle_make, vehicle_model, vehicle_year, doors, price)
    
    elif selected_vehicle == '2':
        bed_size = int(input(f'Enter the bed size: '))
        price = int(input('Enter vehicle price: $'))
        my_vehicle = Truck 
        return Truck(vehicle_make, vehicle_model, vehicle_year, bed_size, price)
    
    elif selected_vehicle == '3':
        diplacement = int(input(f"Enter motor size:  "))
        price = int(input('Enter vehicle price:  $'))
        my_vehicle = Motorcycle
        return Motorcycle(vehicle_make, vehicle_model, vehicle_year, diplacement, price)
    
    elif selected_vehicle == '4':
        print('Comeback when you have some money')

    else:
        print('Choice not recognized, read the list and try again')

def vehicle_action(my_vehicle):
    """Perform an action on the given vehicle instance."""
    if my_vehicle is None:
        print('No vehicle selected.')
        return

    print ("""
    Choose your action:
    1 - Start Engine
    2 - Stop Engine
    3 - Get Make
    4 - Set Make
    5 - Get Model
    6 - Set Model
    7 - Get Year
    8 - Set Year """)


    selected_action = input ('Enter your Action selection number: ')

    if selected_action == '1':
        my_vehicle.start_engine()
    elif selected_action == '2':
        my_vehicle.stop_engine()
    elif selected_action == '3':
        print(f'Make: {my_vehicle.get_make()}')
    elif selected_action == '4':
        new_make = input('Enter new make: ')
        my_vehicle.set_make(new_make)
    elif selected_action == '5':
        print(f'Model: {my_vehicle.get_model()}')
    elif selected_action == '6':
        new_model = input('Enter new model: ')
        my_vehicle.set_model(new_model)
    elif selected_action == '7':
        print(f'Year: {my_vehicle.get_year()}')
    elif selected_action == '8':
        new_year = input('Enter new year: ')
        my_vehicle.set_year(new_year)
    else:
        print('Action not recognized.')

# The Following section was added by AI///////////////
if __name__ == '__main__':
    # Create a vehicle first, then perform an action on it.
    selected = vehicle_choice()
    # vehicle_choice returns an instance (or None); pass it into vehicle_action
    if selected:
        vehicle_action(selected)
    else:
        print('No vehicle created.')





    