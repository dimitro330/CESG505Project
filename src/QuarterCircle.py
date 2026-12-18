from math import pi
from Vector import *
'''
QuarterCircle class

* This class will create an instance a quarter-circular shape representing a rebar that can be added to the CrossSection() class

* This class has the input parameters:
- refPt: (x,y) coordinate in a tuple
- dims: (D,quad) diameter of the quarter-circle and which quadrant (1,2,3,4) the quarter-circle is in
- params: Contains E (Young's Modulus)

* This class has the following methods:
- center(): computes the centroid of the circle and returns a (x,y) coordinate as a tuple
- EA(): computes the axial stiffness of the quarter-circle
- EIxx(): computes the flexural rigidity along the xx-axis
- EIyy(): computes the flexural rigidity along the yy-axis (Note this is the same as EIxx)
- EIxy(): computes the flexural rigidity along the xy-axis (Note this is the same as EIxx)
- part_properties(): returns a dictionary of the section properties of the quarter-circle
- draw(): creates the x & y-coordinate to plot the quarter-circle
- maxmin(): returns a list of maximum and minimum x & y coordinate values of the shape
'''

class QuarterCircle:
    def __init__(self, refPt, dims, params): # define class variables
        self.ID = "1/4 Circle"
        self.refPt = refPt # (x,y) tuple
        self.dims = dims # (D,quad)
        self.params = params # material prop dictionary
        self.x = []  # list of x-coordinates for plotting the shape
        self.y = []  # list of y-coordinates for plotting the shape

    def center(self):
        if self.dims[1] in (1,2): # if in quadrant 1 or 2 (+ve x)
            x = self.refPt[0] + 4/3*self.dims[0]/2/pi # x-coordinate of the center
            if self.dims[1] == 1: # if in quadrant 1 (+ve y)
                y = self.refPt[1] + 4 / 3 * self.dims[0] / 2 / pi  # y-coordinate of the center
            else:
                y = self.refPt[1] - 4 / 3 * self.dims[0] / 2 / pi
        elif self.dims[1] in (3,4): # if in quadrant 3 or 4 (-ve x)
            x = self.refPt[0] - 4 / 3 * self.dims[0] / 2 / pi
            if self.dims[1] == 4:  # if in quadrant 1 (+ve y)
                y = self.refPt[1] + 4/3*self.dims[0]/2/pi
            else:
                y = self.refPt[1] - 4 / 3 * self.dims[0] / 2 / pi
        return (x,y) # return x-y coordinate of the center

    def EA(self):
        return self.params["E"] * pi * self.dims[0]**2 / 16 # returns E * pi * D^2 / 16

    def EIxx(self):
        return self.params["E"] * (pi/16 - 4/(9*pi)) * (self.dims[0]/2)**4  # returns E * (pi/16 - 4/(9pi)) * (D/2)^4

    def EIyy(self):
        return self.EIxx() # same value

    def EIxy(self):
        eixy = self.params["E"] * (1/8 - 4/(9*pi)) * (self.dims[0]/2)**4  # E * (1/8 - 4/(9pi)) * (D/2)^4
        if self.dims[1] in (1,3):
            return -eixy
        elif self.dims[1] in (2,4):
            return eixy

    def part_properties(self): # computes and outputs a dictionary with the part's section properties
        self.props = {"center": self.center(),  # dictionary of the part's section properties
                      "EA": self.EA(),
                      "EIxx": self.EIxx(),
                      "EIyy": self.EIyy(),
                      "EIxy": self.EIxy()}
        return self.props

    def draw(self):
        # starting point is the center
        # add first point to x & y
        self.x.append(self.refPt[0])
        self.y.append(self.refPt[1])
        # next point is the start of the arc and always at the point so it plots counter-clockwise
        if self.dims[1] == 1: # if in quadrant 1
            pt = [self.refPt[0] + self.dims[0] / 2, self.refPt[1]]
        elif self.dims[1] == 2: # if in quadrant 2
            pt = [self.refPt[0], self.refPt[1] - self.dims[0] / 2]
        elif self.dims[1] == 3: # if in quadrant 3
            pt = [self.refPt[0] - self.dims[0] / 2, self.refPt[1]]
        elif self.dims[1] == 4:  # if in quadrant 4
            pt = [self.refPt[0], self.refPt[1] + self.dims[0] / 2]
        # add next point to x & y
        self.x.append(pt[0])
        self.y.append(pt[1])

        # plot the arc in the counter-clockwise direction
        if self.dims[1] == 1: # if in quadrant 1
            v = Vector(self.dims[0] * pi / 720,pi/2) # facing +ve y
        elif self.dims[1] == 2: # if in quadrant 2
            v = Vector(self.dims[0] * pi / 720, 0)  # facing +ve x
        elif self.dims[1] == 3: # if in quadrant 3
            v = Vector(self.dims[0] * pi / 720, -pi/2)  # facing -ve y
        elif self.dims[1] == 4:  # if in quadrant 4
            v = Vector(self.dims[0] * pi / 720, pi)  # facing -ve x

        N = 180 # large number of sides to create a polygon that looks like a quarter-circle
        for i in range(N): # run through all sides of the polygon ("quarter-circle")
            pt = v.move(pt) # moves to the next point of the polygon ("quarter-circle")
            # save new point to x & y
            self.x.append(pt[0])
            self.y.append(pt[1])
            v.rotate(pi/N/2) # rotate the vector for the next point
        # add last point to x & y (back to refPt)
        self.x.append(self.refPt[0])
        self.y.append(self.refPt[1])

    def maxmin(self): # returns values for use in plotting string axis of the composite cross-section
        return (max(self.x),min(self.x),max(self.y),min(self.y)) # returns the max & min values in a tuple

if __name__ == "__main__": # test function to run inside the class python code
    bar = QuarterCircle((0,0),(2,1),{"E":29000,"v":0.02})
    print(bar.part_properties())