import math
#bai1.1
class Point:
    def __init__(self, x=0, y=1):
        self.__x = x
        self.__y = y
    def read(self):
        data = input().split()
        self.__x = int(data[0])
        self.__y = int(data[1])
    def print(self):
        print(f"Tọa độ điểm: ({self.__x}, {self.__y})")
    def move(self, dx, dy):
        self.__x += dx
        self.__y += dy
    def getX(self):
        return self.__x
    def getY(self):
        return self.__y
    def distance(self, P=None):
        if P is None:
            return math.sqrt(self.__x**2 + self.__y**2)
        else:
            dx = self.__x - P.getX()
            dy = self.__y - P.getY()
            return math.sqrt(dx**2 + dy**2)
#bai1.2
class PointTest:
    def main(self):
        A = Point(3, 4)
        print("Tọa độ điểm A: ", end="")
        A.print()
        B = Point()
        B.read()
        print("Tọa độ điểm B: ", end="")
        B.print()
        C = Point(-B.getX(), -B.getY())
        print("Tọa độ điểm C: ", end="")
        C.print()
        print("Khoảng cách từ B đến gốc tọa độ O: ", B.distance())
        print("Khoảng cách từ A đến B: ", A.distance(B))
PointTest().main()

   


