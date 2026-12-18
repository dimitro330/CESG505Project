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
