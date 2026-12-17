from math import sqrt, atan, degrees, isclose

'''
SectPropCompute class

* This class will contain all the methods to compute section properties of a given composite cross-section. The class will
pull each shape's section properties from the dictionary the shape's class instance created.

* This class has the following methods:
- axStif(shapes): computes the total axial stiffness (E * A) of the input list of shapes
- xc(shapes,EA): computes the centroid in the x-direction of the input list of shapes and from an input total sum of EA
- yc(shapes,EA): computes the centroid in the y-direction of the input list of shapes and from an input total sum of EA
- EIxx(shapes,Yc,EA): computes flexural stiffness about x-x of the input list of shapes, Yc, & EA
- EIyy(shapes,Xc,Ea): computes flexural stiffness about y-y of the input list of shapes, Xc, & EA
- EIxy(shapes,XC,Yc,EA): computes product of inertia with respect to the x-x & y-y axis of the input list of shapes, Xc, Yc, & EA
- EI12(EIxx,EIyy,EIxy): computes flexural stiffness about the principal axis using the computed EIxx, EIyy, & EIxy. Returns 
a tuple (E1, E2) with E1 being the largest flexural stiffness
- theta(EIxx,EIyy,EIxy): computes the angle to the stiffest axis of the section measured CCW from the x-axis
'''

class SectPropCompute:
    def __init__(self):
        pass

    def axStif(self,shapes):
        EA = 0
        for s in shapes: # run through each added shape from the input list
            EA += s.part_properties()["EA"] # sum up the calculated EA of each shape from the list
        return EA

    def xc(self,shapes,EA):
        Xc = 0
        for s in shapes: # run through each added shape from the input list
            Xc += s.part_properties()["center"][0] * s.part_properties()["EA"] # sum up the product of part Xc & EA
        return Xc / EA # centroid is sum of product of part Xc * EA / total EA

    def yc(self,shapes,EA):
        Yc = 0
        for s in shapes: # run through each added shape from the input list
            Yc += s.part_properties()["center"][1] * s.part_properties()["EA"] # sum up the product of part Yc & EA
        return Yc / EA # centroid is sum of product of part Yc * EA / total EA

    def EIxx(self,shapes,Yc,EA):
        EIxx = 0
        for s in shapes: # run through each added shape from the input list
            # retrieve relevant individual shape properties
            EI = s.part_properties()["EIxx"]
            Yi = s.part_properties()["center"][1]
            EAi = s.part_properties()["EA"]
            EIxx += EI + Yi**2*EAi # sum of each shape's EIxx and Yc^2*EA
        return EIxx - Yc**2*EA # return EIxx converted to relative to the centroid

    def EIyy(self,shapes,Xc,EA):
        EIyy = 0
        for s in shapes: # run through each added shape from the input list
            # retrieve relevant individual shape properties
            EI = s.part_properties()["EIyy"]
            Xi = s.part_properties()["center"][0]
            EAi = s.part_properties()["EA"]
            EIyy += EI + Xi**2*EAi # sum of each shape's EIyy and Xc^2*EA
        return EIyy - Xc**2*EA # return EIyy converted to relative to the centroid

    def EIxy(self,shapes,Xc,Yc,EA):
        EIxy = 0
        for s in shapes: # run through each added shape from the input list
            # retrieve relevant individual shape properties
            EI = s.part_properties()["EIxy"]
            Xi = s.part_properties()["center"][0]
            Yi = s.part_properties()["center"][1]
            EAi = s.part_properties()["EA"]
            EIxy += EI + Xi*Yi*EAi # sum of each shape's EIyy and Xc*Yc*EA
        return EIxy - Xc*Yc*EA # return EIxy converted to relative to the centroid

    def EI12(self,EIxx,EIyy,EIxy):
        EI1 = (EIxx+EIyy)/2 + 0.5*sqrt((EIxx-EIyy)**2+4*EIxy**2) # larger value
        EI2 = (EIxx+EIyy)/2 - 0.5*sqrt((EIxx-EIyy)**2+4*EIxy**2)
        return (EI1, EI2) # return (EI1, EI2) in a tuple

    def theta(self,EIxx,EIyy,EIxy):
        if isclose(EIxx,EIyy):
            return 45 # If EIxx & EIyy are the same value, principal axis is 45 degrees
        else:
            value = 2 * EIxy / (EIyy - EIxx)  # value that equals tan(2*theta)
            theta = degrees(atan(value)/2) # value from atan() in radians and converted to degrees
            return theta