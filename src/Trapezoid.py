import matplotlib.pyplot as plt
from Vector import *
'''
Trapezoid class

* This class will create an instance a trapezoidal shape that can be added to the CrossSection() class

* This class has the input parameters:
- refPt: (X,Y) coordinate in a tuple of the bottom left corner
- dims: (A,B,H) top & bottom width and height of the trapezoid in a tuple
- params: a dictionary defining any parameters by the material description. Should have at least E (Young's Modulus)
- kwargs: additional keyword arguments possible for alter plotting options

* This class has the following methods:
- center(): computes the centroid of the trapezoid and returns a (x,y) coordinate as a tuple
- EA(): computes the axial stiffness of the trapezoid
- EIxx(): computes the flexural rigidity along the xx-axis
- EIyy(): computes the flexural rigidity along the yy-axis
- EIxy(): computes the flexural rigidity along the xy-axis
- part_properties(): returns a dictionary of the section properties of the trapezoid
- draw(): creates the x & y-coordinates to draw the trapezoid
- maxmin(): returns a list of maximum and minimum x & y coordinate values of the shape
'''

class Trapezoid:
    def __init__(self, refPt, dims, params, **kwargs): # define class variables
        self.ID = "Trapezoid"
        self.refPt = refPt # (x,y) tuple
        self.dims = dims # (A,B,H) dimension tuple
        self.A = self.dims[0]
        self.B = self.dims[1]
        self.H = self.dims[2]
        self.params = params # material prop dictionary
        self.x = [] # list of x-coordinates for plotting the shape
        self.y = [] # list of y-coordinates for plotting the shape
        # designate class variable for plotting
        if 'color' in kwargs:
            self.color = kwargs['color']
        else:
            self.color = None # leave default border color as None
        if 'fill' in kwargs:
            self.fill = kwargs['fill']
        else:
            self.fill = 'cyan' # leave default fill color as cyan


    def center(self):
        x = self.refPt[0] + self.A/2 # x-coordinate of the center
        y = self.refPt[1] + self.H*(2*self.A+self.B)/3/(self.A+self.B) # y-coordinate of the center
        return (x,y) # return x-y coordinate of the center

    def EA(self):
        return self.params["E"] * (self.A+self.B)/2 * self.H # returns E * (A+B)/2 * H

    def EIxx(self):
        return self.params["E"] * self.H**3*(self.A**2+4*self.A*self.B+self.B**2)/36/(self.A+self.B)  # returns E * H^3(A^2+4AB+B^2) / (36(A+B))

    def EIyy(self):
        return self.params["E"] * self.H*(self.A+self.B)*(self.A**2+self.B**2) / 48  # returns E * H(A+B)(A^2+B^2) / 48

    def EIxy(self):
        return 0  # returns 0

    def part_properties(self): # computes and outputs a dictionary with the part's section properties
        self.props = {"center": self.center(),  # dictionary of the part's section properties
                      "EA": self.EA(),
                      "EIxx": self.EIxx(),
                      "EIyy": self.EIyy(),
                      "EIxy": self.EIxy()}
        return self.props

    def draw(self):
        # create x & y coordinates
        self.x = [self.refPt[0], self.refPt[0] + self.A, self.refPt[0] + (self.A-self.B)/2 + self.B, self.refPt[0] + (self.A-self.B)/2, self.refPt[0]]
        self.y = [self.refPt[1], self.refPt[1], self.refPt[1] + self.H, self.refPt[1] + self.H,self.refPt[1]]

    def maxmin(self): # returns values for use in plotting string axis of the composite cross-section
        return (max(self.x),min(self.x),max(self.y),min(self.y)) # returns the max & min values in a tuple

if __name__ == "__main__": # test function to run inside the class python code
    trap = Trapezoid((1,0),(1,2),{"E":29000,"v":0.02})
    print(trap.part_properties())


