from Vector import *
from math import sqrt, sin, cos, tan

'''
CrossSection class

* This class will create a composite cross-section comprised of rectangle and circular bar shapes. Information of each added
shape shall be defined by either the Rectangle() class or Bar() class.

* This class has the name of the cross-section (str format) to be created as the input

* This class has the following methods:
- addPart(part): Receives either Rectangle() or Bar() as the input to add the shape into the composite cross-section
- get_name(): Returns the name (input) of the instance
- section_properties(): Computes and returns a dictionary of all the computed section property parameters
- plot(): Plots the composite cross-section
- EI12Valid(): Performs a validation of computed EI12 using theta that was calculated
'''
import matplotlib.pyplot as plt

from SectPropCompute import *

class CrossSection:
    def __init__(self, name): # define class variables
        self.name = name # creates a variable for the name of this instance of the composite cross-section
        self.shapes = [] # creates a list to store all the added shapes that the composite cross-section is comprised of
        self.prop = {"Xc": '', # dictionary with all the computed section property parameters
                     "Yc": '',
                     "EA": '',
                     "EIxx": '',
                     "EIyy": '',
                     "EIxy": '',
                     "EI1": '',
                     "EI2": '',
                     "theta": ''}

    def addPart(self, shape): # adds shape to the instance
        shape.draw() # have the shape generate it's x & y-coordinates
        self.shapes.append(shape) # adds the shape to the shapes list

    def get_name(self):
        return self.name  # returns instance name

    def section_properties(self): # computes and returns the section properties of the composite cross-section using methods from SectPropCompute()
        self.prop["EA"] = SectPropCompute().axStif(self.shapes) # calculate cross-section EA
        self.prop["Xc"] = SectPropCompute().xc(self.shapes,self.prop["EA"])  # calculate cross-section Xc using calculated EA
        self.prop["Yc"] = SectPropCompute().yc(self.shapes,self.prop["EA"])  # calculate cross-section Yc using calculated EA
        self.prop["EIxx"] = SectPropCompute().EIxx(self.shapes,self.prop["Yc"],self.prop["EA"])  # calculate cross-section EIxx
        self.prop["EIyy"] = SectPropCompute().EIyy(self.shapes,self.prop["Xc"],self.prop["EA"])  # calculate cross-section EIyy
        self.prop["EIxy"] = SectPropCompute().EIxy(self.shapes,self.prop["Xc"],self.prop["Yc"],self.prop["EA"])  # calculate cross-section EIxy
        self.prop["EI1"] = SectPropCompute().EI12(self.prop["EIxx"], self.prop["EIyy"],self.prop["EIxy"])[0]  # calculate cross-section EI1
        self.prop["EI2"] = SectPropCompute().EI12(self.prop["EIxx"], self.prop["EIyy"],self.prop["EIxy"])[1] # calculate cross-section EI2
        self.prop["theta"] = SectPropCompute().theta(self.prop["EIxx"], self.prop["EIyy"], self.prop["EIxy"])  # calculate cross-section theta
        return self.prop # returns the prop dictionary

    def plot(self):
        fig, ax = plt.subplots() # generate figure and axis space for the plot
        ax.set_aspect('equal') # set equal aspect ratio for the plot

        for s in self.shapes: # run through each individual shape to plot
            s.draw(ax)

        ax.plot(self.prop["Xc"],self.prop["Yc"],'o',color='red',markersize=12) # plot computed centroid of the cross-section

        # plotting the stiffest axis and the axis orthogonal to it of the cross-section that goes through the centroid
        # find max and min x & y coordinates of the built cross-section
        xmax = 0; xmin = 0; ymax = 0; ymin = 0
        for i in self.shapes:
            mm = i.maxmin() # saves tuple of max & min coordinates (xmax,xmin,ymax,ymin)
            if mm[0] > xmax: # updates cross-section xmax value if the part's xmax is larger
                xmax = mm[0]
            if mm[1] < xmin: # updates cross-section xmin value if the part's xmin is smaller
                xmin = mm[1]
            if mm[2] > ymax: # updates cross-section ymax value if the part's ymax is larger
                ymax = mm[2]
            if mm[3] < ymin: # updates cross-section ymin value if the part's ymin is smaller
                ymin = mm[3]

        # creating coordinates for the strong axis
        slope = tan(self.prop["theta"]*pi/180) # slope of axis (convert theta to radians)
        if slope == 0:
            sx = [xmin, xmax]
            sy = [self.prop["Yc"], self.prop["Yc"]]
            wx = [self.prop["Xc"], self.prop["Xc"]]
            wy = [ymin, ymax]

        else:
            yint = self.prop["Yc"] - slope * self.prop["Xc"] # b = y - m*x
            xtest = (ymax - yint)/slope # test using ymax
            ytest = slope * xmax + yint # test using xmax
            if xtest > xmax or xtest < xmin: # if x-value from ymax exceeds the max/min x-values, xmax & xmin controls
                xtest = (ymin - yint)/slope
                sx = [xmin, xmax]
                sy = [slope * xmin + yint, slope * xmax + yint]
            else: # ymax & ymin controls
                sx = [(ymin - yint)/slope, (ymax - yint)/slope]
                sy = [ymin, ymax]
            # creating coordinates for the weak axis (rotate 90 degrees)
            slope = tan(self.prop["theta"]*pi/180 + pi/2)
            yint = self.prop["Yc"] - slope * self.prop["Xc"] # b = y - m*x
            xtest = (ymax - yint)/slope # test using ymax
            if xtest > xmax or xtest < xmin: # if x-value from ymax exceeds the max/min x-values, xmax & xmin controls
                wx = [xmin, xmax]
                wy = [slope * xmin + yint, slope * xmax + yint]
            else: # ymax & ymin controls
                wx = [(ymin - yint)/slope, (ymax - yint)/slope]
                wy = [ymin, ymax]

        ax.plot(sx,sy,'r-.',wx,wy,'r-.') # plot the strong and orthogonal axis

        plt.grid() # turn grid on
        plt.title(self.name) # add the cross-section name as the plot title
        plt.xlabel('x'); plt.ylabel('y')
        plt.show()

    def EI12Valid(self):
        theta1 = self.prop["theta"]*pi/180 # convert to radians
        theta2 = (self.prop["theta"]+90)*pi/180 # convert to radians
        EI1 = self.prop["EIxx"] * cos(theta1)**2 + self.prop["EIyy"] * sin(theta1)**2 - 2*self.prop["EIxy"] * sin(theta1) * cos(theta1)
        EI2 = self.prop["EIxx"] * cos(theta2)**2 + self.prop["EIyy"] * sin(theta2)**2 - 2 * self.prop["EIxy"] * sin(theta2) * cos(theta2)
        print("Validation of EI12\nEI1:",EI1, "\nEI2:",EI2)

if __name__ == "__main__": # test function to run inside the class python code
    from Rectangle import *
    from Bar import *
    material = dict(
        E = 1000.,
        v = 0.2
    )
    CS = CrossSection("Rectangle")
    print(CS.get_name())
    CS.addPart(Rectangle((0,0),(1,1),material,color='black'))
    CS.addPart(Rectangle((1,0), (1, 1), material,fill='yellow',color='orange'))
    CS.addPart(Rectangle((0,1), (1,1), material,fill='cyan'))
    CS.addPart(Rectangle((1, 1), (1, 1), material))
    CS.addPart(Bar((1,0.5),0.5,material,fill='green'))
    print(CS.section_properties())
    CS.plot()
    CS.EI12Valid()