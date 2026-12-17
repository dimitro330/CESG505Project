import matplotlib.pyplot as plt
from Vector import *
'''
Rectangle class

* This class will create an instance a rectangular shape that can be added to the CrossSection() class

* This class has the input parameters:
- refPt: (X,Y) coordinate in a tuple
- dims: (B,H) width and height of the rectangle in a tuple
- params: a dictionary defining any parameters by the material description. Should have at least E (Young's Modulus)
- kwargs: additional keyword arguments possible for alter plotting options

* This class has the following methods:
- center(): computes the centroid of the rectangle and returns a (x,y) coordinate as a tuple
- EA(): computes the axial stiffness of the rectangle
- EIxx(): computes the flexural rigidity along the xx-axis
- EIyy(): computes the flexural rigidity along the yy-axis
- EIxy(): computes the flexural rigidity along the xy-axis
- part_properties(): returns a dictionary of the section properties of the rectangle
- draw(ax): draws the rectangle from a given axis as the input
- maxmin(): returns a list of maximum and minimum x & y coordinate values of the shape
'''

class Rectangle:
    def __init__(self, refPt, dims, params, **kwargs): # define class variables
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
        y = self.refPt[1] - self.dims[1]/2 # y-coordinate of the center
        return (x,y) # return x-y coordinate of the center

    def EA(self):
        return self.params["E"] * self.dims[0] * self.dims[1] # returns E * B * H

    def EIxx(self):
        return self.params["E"] * self.dims[0] * self.dims[1]**3 / 12  # returns E * B * H^3 / 12

    def EIyy(self):
        return self.params["E"] * self.dims[1] * self.dims[0]**3 / 12  # returns E * H * B^3 / 12

    def EIxy(self):
        return 0  # returns 0

    def part_properties(self): # computes and outputs a dictionary with the part's section properties
        self.props = {"center": self.center(),  # dictionary of the part's section properties
                      "EA": self.EA(),
                      "EIxx": self.EIxx(),
                      "EIyy": self.EIyy(),
                      "EIxy": self.EIxy()}
        return self.props

    def draw(self, ax):
        pt = self.refPt # starting point is the top left (ref point)
        v = Vector(self.dims[0], 0) # start with the top horizontal (width, B)
        # add first point to x & y
        self.x.append(pt[0])
        self.y.append(pt[1])

        N = 4 # number of sides
        for i in range(N): # run through each of the 4 sides of the rectangle
            pt = v.move(pt) # moves to the next point of the rectangle
            # save new point to x & y
            self.x.append(pt[0])
            self.y.append(pt[1])
            # check if magnitude of the vector needs to change from B to H
            if i%2 == 0: # if i is an even number, rescale v to have a magnitude of H
                v.rescale(self.dims[1])
            else: # if odd number, rescale v to have a magnitude of B
                v.rescale(self.dims[0])
            v.rotate(-2*pi/N) # rotate the vector for the next point

        # plots the rectangle depending on additional kwargs input for plotting
        if self.color and self.fill:
            ax.fill(self.x,self.y,color=self.fill)
            ax.plot(self.x,self.y,color=self.color,lw=1)
        elif self.fill:
            ax.fill(self.x,self.y,color=self.fill,lw=1)
        elif self.color:
            ax.plot(self.x,self.y,color=self.color,lw=1)
        else:
            ax.plot(self.x,self.y,lw=1)

        # plot centroid of the part
        ax.plot(self.center()[0],self.center()[1],'x',c='blue')

    def maxmin(self): # returns values for use in plotting string axis of the composite cross-section
        return (max(self.x),min(self.x),max(self.y),min(self.y)) # returns the max & min values in a tuple

if __name__ == "__main__": # test function to run inside the class python code
    rect = Rectangle((1,0),(1,2),{"E":29000,"v":0.02})
    print(rect.part_properties())


