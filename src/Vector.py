from numpy import array, sin, cos, pi

'''
Vector class from in-class example
'''

class Vector:
    def __init__(self, len, theta):
        """
        Constructor for the Vector class

        :param len: length of the vector
        :param theta: angle CCW from X in radians
        """
        self.len = len
        self.theta = theta
        self.v = array([len*cos(theta), len*sin(theta)])

    def __str__(self): # returns a string with class variables
        s = "len={:.3f}   theta={:.6f}   v=({:.3f},{:.3f})".format(self.len, self.theta, *self.v)
        return s

    def move(self, pt): # moves the input point by the instance's vector
        return pt + self.v

    def rotate(self, dtheta): # rotates the instance's vector by theta
        self.theta += dtheta
        self.v = array([self.len*cos(self.theta), self.len*sin(self.theta)])

    def rescale(self, M): # rescales the magnitude of v to input M
        self.len = M
        self.v = array([self.len*cos(self.theta), self.len*sin(self.theta)])


if __name__ == "__main__":
    pt = array([0, 0])
    print(pt)

    v = Vector(5, 0)
    print(v)

    pt = v.move(pt)
    print(pt)

    v.rotate(pi/2)
    print(v)

    pt = v.move(pt)
    print(pt)

    v.rotate(pi/2)
    print(v)

    pt = v.move(pt)
    print(pt)

    v.rotate(pi/2)
    print(v)

    pt = v.move(pt)
    print(pt)

    v.rotate(pi/2)
    print(v)

    pt = v.move(pt)
    print(pt)
