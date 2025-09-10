class rectangle:
    """this class describes a rectangle"""
    #attributes
    def __init__(self):
        self.length = 0.0
        self.breadth = 0.0
    #functions
    def getlength(self):
        return self.length
    def getbreadth(self):
        return self.breadth
    def setlength(self,newlength):
        self.length = newlength
    def setbreadth(self,newbreadth):
        self.breadth = newbreadth
    def areaRectangle(self):
        area = self.length* self.breadth
        return area
    # the objects

RedRectangle = rectangle()
RedRectangle.setlength(20)
RedRectangle.setbreadth(25.2)
print("the are of the red rectanlge is",RedRectangle.areaRectangle())
BlueRectangle = rectangle()
BlueRectangle.setlength(12.5)
BlueRectangle.setbreadth(15.5)
print("the area of the blue rectangle is", BlueRectangle.areaRectangle())
print("the length of the blue rectangle is", BlueRectangle.getlength())
print("the breadth of the blue rectangle is", BlueRectangle.getbreadth())





