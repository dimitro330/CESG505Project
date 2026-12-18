from math import pi
from Vector import *
'''
HalfCircle class

* This class will create an instance a semi-circular shape representing a rebar that can be added to the CrossSection() class

* This class has the input parameters:
- refPt: (x,y) coordinate in a tuple
- dims: (D,direc) diameter of the semi-circle and orientation of the semi-circle if in the positive or negative y-direction
- params: Contains E (Young's Modulus)

* This class has the following methods:
- center(): computes the centroid of the circle and returns a (x,y) coordinate as a tuple
- EA(): computes the axial stiffness of the semi-circle
- EIxx(): computes the flexural rigidity along the xx-axis
- EIyy(): computes the flexural rigidity along the yy-axis (Note this is the same as EIxx)
- EIxy(): computes the flexural rigidity along the xy-axis (Note this is the same as EIxx)
- part_properties(): returns a dictionary of the section properties of the semi-circle
- draw(): creates the x & y-coordinate to plot the semi-circle
- maxmin(): returns a list of maximum and minimum x & y coordinate values of the shape
'''

class HalfCircle:
    def __init__(self, refPt, dims, params): # define class variables
        self.ID = "1/2 Circle"
        self.refPt = refPt # (x,y) tuple
        self.dims = dims # (D, direc)
        self.params = params # material prop dictionary
        self.x = []  # list of x-coordinates for plotting the shape
        self.y = []  # list of y-coordinates for plotting the shape

    def center(self):
        x = self.refPt[0] # x-coordinate of the center
        if self.dims[1] >= 0: # curved side upwards
            y = self.refPt[1] + 4/3*self.dims[0]/2/pi # y-coordinate of the center
        else: # curved side downwards
            y = self.refPt[1] - 4/3*self.dims[0] / 2 / pi
        return (x,y) # return x-y coordinate of the center

    def EA(self):
        return self.params["E"] * pi * self.dims[0]**2 / 8 # returns E * pi * D^2 / 8

    def EIxx(self):
        return self.params["E"] * (pi/8 - 8/(9*pi)) * (self.dims[0]/2)**4  # returns E * (pi/8 - 8/(9pi)) * (D/2)^4

    def EIyy(self):
        return self.params["E"] * pi/8 * (self.dims[0]/2)**4  # returns E * pi * (D/2)^4 / 8

    def EIxy(self):
        return 0  # returns same value as EIxx

    def part_properties(self): # computes and outputs a dictionary with the part's section properties
        self.props = {"center": self.center(),  # dictionary of the part's section properties
                      "EA": self.EA(),
                      "EIxx": self.EIxx(),
                      "EIyy": self.EIyy(),
                      "EIxy": self.EIxy()}
        return self.props

    def draw(self):
        # starting point is the start of the curve
        pt = [self.refPt[0]+self.dims[0]/2,self.refPt[1]]
        # add first point to x & y
        self.x.append(pt[0])
        self.y.append(pt[1])

        # plot the arc
        if self.dims[1] >= 0:
            v = Vector(self.dims[0] * pi / 360,pi/2)  # start with the bottom horizontal. Also convert input diameter to the length of the vector
        else:
            v = Vector(self.dims[0] * pi / 360, -pi/2)

        N = 180 # large number of sides to create a polygon that looks like a semi-circle
        for i in range(N+1): # run through all sides of the polygon ("semi-circle")
            pt = v.move(pt) # moves to the next point of the polygon ("semi-circle")
            # save new point to x & y
            self.x.append(pt[0])
            self.y.append(pt[1])
            if self.dims[1] >= 0:
                v.rotate(pi/N) # rotate the vector for the next point
            else:
                v.rotate(-pi/N)
        pt = [self.refPt[0] + self.dims[0] / 2, self.refPt[1]]
        # add last point to x & y
        self.x.append(pt[0])
        self.y.append(pt[1])

    def maxmin(self): # returns values for use in plotting string axis of the composite cross-section
        return (max(self.x),min(self.x),max(self.y),min(self.y)) # returns the max & min values in a tuple

if __name__ == "__main__": # test function to run inside the class python code
    bar = HalfCircle((0,0),(2,1),{"E":29000,"v":0.02})
    print(bar.part_properties())