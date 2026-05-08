import math

class Point:
    def __init__(self, x=0, y=0):
        self.__x = x
        self.__y = y
    def read(self):
        self.__x, self.__y = map(int, input().split())
    def print(self):
        print(f"({self.__x}, {self.__y})", end="")
    def move(self, dx, dy):
        self.__x += dx
        self.__y += dy
    def getX(self):
        return self.__x
    def getY(self):
        return self.__y
    def setXY(self, x, y):
        self.__x = x
        self.__y = y
    def distance(self, P=None):
        if P is None:
            return math.sqrt(self.__x**2 + self.__y**2)
        else:
            return math.sqrt((self.__x - P.getX())**2 + (self.__y - P.getY())**2)

class ColorPoint(Point):
    def __init__(self, x=0, y=0, color="xanh"):
        super().__init__(x, y)
        self.__color = color

    @classmethod
    def from_colorpoint(cls, cp):
        return cls(cp.getX(), cp.getY(), cp._ColorPoint__color)
    def read(self):
        line = input().split()
        self.setXY(int(line[0]), int(line[1]))
        self.__color = line[2]
    def print(self):
        super().print()                    # In "(x, y)" không xuống dòng
        print(": " + self.__color)         # In ": color" rồi xuống dòng
    def setColor(self, color):
        self.__color = color

    @property
    def color(self):
        return self.__color

    @color.setter
    def color(self, value):
        self.__color = value

class C002454:
    @staticmethod
    def testCase1():
        A = ColorPoint(5, 10, "trắng")
        A.print()

    @staticmethod
    def testCase2():
        B = ColorPoint()
        B.read()
        B.move(10, 8)
        B.print()

    @staticmethod
    def testCase3():
        C = ColorPoint(6, 3, "đen")
        D = ColorPoint.from_colorpoint(C)
        D.print()
        D.setColor("vàng")
        D.print()
        C.print()

    @staticmethod
    def main():
        C002454.testCase1()
        C002454.testCase2()
        C002454.testCase3()

C002454.main()
