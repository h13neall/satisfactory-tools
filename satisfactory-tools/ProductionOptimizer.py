### Imports ###
import numpy as np

### Class Definitions ###
class Product:
    def __init__(self, inputs, outputQty, power, clock = 1.0, purity = 'normal'):
        self.inputs = inputs
        self.outputQty = outputQty
        self.power = power

        self.setPurity(purity)
        self.setClock(clock)

    def setPurity(self, newPurity):
        if newPurity == 'normal':
            self.purityMod = 1.0
        elif newPurity == 'pure':
            self.purityMod = 2.0
        elif newPurity == 'impure':
            self.purityMod = 0.5
        else:
            raise KeyError('Invalid ore purity')
        
        self.outputQty *= self.purityMod
        
    def setClock(self, newClock):
        self.clock = newClock
        if self.inputs is not None:
            for i in range(len(self.inputs[0])):
                self.inputs[1][i] *= self.clock
        self.outputQty *= self.clock
        self.power *= self.clock

### Functions ###
# def productionDemand(product):
#     ingredients = np.array()

#     for i in range(len(product.inputs[0])):
#         if product.inputs[0][i] not in ingredients:
#             ingredients.append(product.inputs)


#### Raw Materials ####
ironOre = Product(None, 60, 5)
copperOre = Product(None, 60, 5)
limestone = Product(None, 60, 5)
coal = Product(None, 60, 5)

#### Refined Materials ####
iron = Product([[ironOre], [30]], 30, 4)
copper = Product([[copperOre], [30]], 30, 4)
concrete = Product([[limestone], [45]], 15, 4)
steel = Product([[ironOre, coal], [45, 45]], 45, 16)

print(steel.inputs[0])

#### Tier 1 Products ####
plate = Product([[iron], [30]], 20, 4)
rod = Product([[iron], [15]], 15, 4)
wire = Product([[copper], [15]], 30, 4)
sheet = Product([[copper], [20]], 10, 4)
beam = Product([[steel], [60]], 15, 4)
pipe = Product([[steel], [30]], 20, 4)

#### Tier 2 Products ####
screw = Product([[rod]], [10], 40, 4)
cable = Product([[wire], [60]], 30, 4)
stator = Product([[pipe, wire], [15, 40]], 5, 15)
encBeam = Product([[beam, concrete], [18, 36]], 6, 15)

#### Tier 3 Products ####
rPlate = Product([[plate, screw], [30, 60]], 5, 15)
rotor = Product([[rod, screw], [20, 100]], 4, 15)
autoWire = Product([[stator, cable], [2.5, 50]], 2.5, 15)

#### Tier 4 Products ####
modFrame = Product([[rPlate, rod], [3, 12]], 2, 15)
smartPlate = Product([[rotor, rPlate], [2, 2]], 2, 15)
motor = Product([[stator, rotor], [10, 10]], 5, 15)

#### Tier 5 Products ####
versFrame = Product([[modFrame, beam], [2.5, 30]], 5, 15)