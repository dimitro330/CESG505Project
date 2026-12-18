from math import pi
from Vector import *
'''
Circle class

* This class will create an instance a circular shape representing a rebar that can be added to the CrossSection() class

* This class has the input parameters:
- refPt: (x,y) coordinate in a tuple
- D: (D) diameter of the circle
- params: Contains E (Young's Modulus)

* This class has the following methods:
- center(): computes the centroid of the circle and returns a (x,y) coordinate as a tuple
- EA(): computes the axial stiffness of the circle
- EIxx(): computes the flexural rigidity along the xx-axis
- EIyy(): computes the flexural rigidity along the yy-axis (Note this is the same as EIxx)
- EIxy(): computes the flexural rigidity along the xy-axis (Note this is the same as EIxx)
- part_properties(): returns a dictionary of the section properties of the circle
- draw(): creates the x & y-coordinate to plot the circle
- maxmin(): returns a list of maximum and minimum x & y coordinate values of the shape
'''

class Circle:
    def __init__(self, refPt, D, params, **kwargs): # define class variables
        self.ID = "Circle"
        self.refPt = refPt # (x,y) tuple
        self.dims = D # diameter
        self.params = params # material prop dictionary
        self.x = []  # list of x-coordinates for plotting the shape
        self.y = []  # list of y-coordinates for plotting the shape
        # designate class variable for plotting
        if 'color' in kwargs:
            self.color = kwargs['color']
        else:
            self.color = 'black' # leave default border color as black
        if 'fill' in kwargs:
            self.fill = kwargs['fill']
        else:
            self.fill = 'blue' # leave default fill color as blue

    def center(self):
        x = self.refPt[0] # x-coordinate of the center
        y = self.refPt[1] # y-coordinate of the center
        return (x,y) # return x-y coordinate of the center

    def EA(self):
        return self.params["E"] * pi * self.dims**2 / 4 # returns E * pi * D^2 / 4

    def EIxx(self):
        return self.params["E"] * pi * self.dims**4 / 64  # returns E * pi * D^4 / 64

    def EIyy(self):
        return self.EIxx()  # returns same value as EIxx

    def EIxy(self):
        return self.EIxx()  # returns same value as EIxx

    def part_properties(self): # computes and outputs a dictionary with the part's section properties
        self.props = {"center": self.center(),  # dictionary of the part's section properties
                      "EA": self.EA(),
                      "EIxx": self.EIxx(),
                      "EIyy": self.EIyy(),
                      "EIxy": self.EIxy()}
        return self.props

    def draw(self):
        # starting point is the bottom. This will be at the same x-coordinate but
        # a y-coordinate of the center point minus radius
        pt = [self.refPt[0],self.refPt[1]-self.dims/2]
        v = Vector(self.dims*pi/180, 0) # start with the bottom horizontal. Also convert input diameter to the length of the vector
        # add first point to x & y
        self.x.append(pt[0])
        self.y.append(pt[1])

        N = 180 # large number of sides to create a polygon that looks like a circle
        for i in range(N): # run through all sides of the polygon ("circle")
            pt = v.move(pt) # moves to the next point of the polygon ("circle")
            # save new point to x & y
            self.x.append(pt[0])
            self.y.append(pt[1])
            v.rotate(2*pi/N) # rotate the vector for the next point

    def maxmin(self): # returns values for use in plotting string axis of the composite cross-section
        return (max(self.x),min(self.x),max(self.y),min(self.y)) # returns the max & min values in a tuple

if __name__ == "__main__": # test function to run inside the class python code
    bar = Circle((0,0),2,{"E":29000,"v":0.02})
    print(bar.part_properties())