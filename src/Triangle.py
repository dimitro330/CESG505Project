import matplotlib.pyplot as plt
from Vector import *
from math import sqrt
'''
Triangle class

* This class will create an instance an isosceles triangular shape that can be added to the CrossSection() class

* This class has the input parameters:
- refPt: (X,Y) coordinate in a tuple
- dims: (B,H) width and height of the triangle in a tuple
- params: a dictionary defining any parameters by the material description. Should have at least E (Young's Modulus)
- kwargs: additional keyword arguments possible for alter plotting options

* This class has the following methods:
- center(): computes the centroid of the triangle and returns a (x,y) coordinate as a tuple
- EA(): computes the axial stiffness of the triangle
- EIxx(): computes the flexural rigidity along the xx-axis
- EIyy(): computes the flexural rigidity along the yy-axis
- EIxy(): computes the flexural rigidity along the xy-axis
- part_properties(): returns a dictionary of the section properties of the triangle
- draw(): creates the x & y-coordinates to draw the triangle
- maxmin(): returns a list of maximum and minimum x & y coordinate values of the shape
'''

class Triangle:
    def __init__(self, refPt, dims, params, **kwargs): # define class variables
        self.ID = "Triangle"
        self.refPt = refPt # (x,y) tuple
        self.dims = dims # (B,H) dimension tuple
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
        x = self.refPt[0] + self.dims[0]/2 # x-coordinate of the center
        y = self.refPt[1] + self.dims[1]/3 # y-coordinate of the center
        return (x,y) # return x-y coordinate of the center

    def EA(self):
        return self.params["E"] * self.dims[0] * self.dims[1] * 0.5 # returns E * B * H * 0.5

    def EIxx(self):
        return self.params["E"] * self.dims[0] * self.dims[1]**3 / 36  # returns E * B * H^3 / 36

    def EIyy(self):
        return self.params["E"] * self.dims[1] * self.dims[0]**3 / 48  # returns E * H * B^3 / 48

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
        self.x = [self.refPt[0],self.refPt[0]+self.dims[0],self.refPt[0] + self.dims[0]/2,self.refPt[0]]
        self.y = [self.refPt[1],self.refPt[1],self.refPt[1]+self.dims[1],self.refPt[1]]

    def maxmin(self): # returns values for use in plotting string axis of the composite cross-section
        return (max(self.x),min(self.x),max(self.y),min(self.y)) # returns the max & min values in a tuple

if __name__ == "__main__": # test function to run inside the class python code
    rect = Rectangle((1,0),(1,2),{"E":29000,"v":0.02})
    print(rect.part_properties())


