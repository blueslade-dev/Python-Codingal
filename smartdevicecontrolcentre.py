from abc import ABC,abstractmethod

class SmartDevice(ABC):
    def show_device(self,name):
        print("Device:",name)
    @abstractmethod
    def turn_on(self):
        pass

class SmartTV(SmartDevice):
    def turn_on(self):
        print("Smart TV turned on.")

class SmartBulb(SmartDevice):
    def turn_on(self):
        print("Smart Bulb turned on.")

class SmartPhone(SmartDevice):
    def turn_on(self):
        print("Smartphone turned on.")

smart_tv = SmartTV()
smart_bulb = SmartBulb()
smartphone = SmartPhone()
names = ["GTPL","Phillips LED","Iphone"]
devices = [smart_tv,smart_bulb,smartphone]
for name,device in zip(names,devices):
   
      device.show_device(name)
      device.turn_on()
      print()     