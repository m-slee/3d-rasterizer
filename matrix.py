from abc import ABC, abstractmethod
import math

class Matrix:
    def __init__(self, entries):
        self.entries = entries
        self.num_rows = len(entries)
        # assert not empty?
        self.num_cols = len(entries[0])

    def mul_vec4(self, vec4):
        # assumes matrix is 4x4 (which is how all will be used)
        dot_products = list(map(lambda row: row[0] * vec4.x + row[1] * vec4.y + row[2] * vec4.z + row[3] * vec4.h, self.entries))

        return Vector4(
            dot_products[0],
            dot_products[1],
            dot_products[2],
            dot_products[3],
            color=vec4.color,
            normal=vec4.normal
        )

    def scale(self, scalar):
        entries = [[scalar*self.entries[i][j] for j in range(self.num_cols)] for i in range(self.num_rows)]
        return Matrix(entries)

    def __mul__(self, other):
        entries = [[0 for j in range(other.num_cols)] for i in range(self.num_rows)]

        for i in range(self.num_rows):
            for j in range(other.num_cols):
                dot_product = 0
                for k in range(self.num_cols):
                    dot_product += self.entries[i][k]*other.entries[k][j]
                entries[i][j] = dot_product

        return Matrix(entries)


    def __add__(self, other):
        entries = [[0 for j in range(self.num_cols)] for i in range(self.num_rows)]

        for i in range(self.num_rows):
            for j in range(self.num_cols):
                entries[i][j] = self.entries[i][j] + other.entries[i][j]

        return Matrix(entries)

    def __str__(self):
        return str(self.entries)

class Transformation(ABC):
    def __init__(self):
        self.matrix = self.create_matrix()

    @abstractmethod
    def create_matrix(self):
        pass

    def apply(self, vec4):
        return self.matrix.mul_vec4(vec4)

class Scale(Transformation):
    def __init__(self, scale_x, scale_y, scale_z):
        self.scale_x = scale_x
        self.scale_y = scale_y
        self.scale_z = scale_z
        super().__init__()

    def create_matrix(self):
        return Matrix([
            [self.scale_x,0,0,0],
            [0,self.scale_y,0,0],
            [0,0,self.scale_z,0],
            [0,0,0,1]
        ])

class AxisRotation(Transformation):
    def __init__(self, theta):
        self.theta = theta
        super().__init__()

class ZAxisRotation(AxisRotation):
    def create_matrix(self):
        return Matrix([
            [math.cos(self.theta),-math.sin(self.theta),0,0],
            [math.sin(self.theta),math.cos(self.theta),0,0],
            [0,0,1,0],
            [0,0,0,1]
        ])

class YAxisRotation(AxisRotation):
    def create_matrix(self):
        return Matrix([
            [math.cos(self.theta),0,math.sin(self.theta),0],
            [0,1,0,0],
            [-math.sin(self.theta),0,math.cos(self.theta),0],
            [0,0,0,1]
        ])

class XAxisRotation(AxisRotation):
    def create_matrix(self):
        return Matrix([
            [1,0,0,0],
            [0, math.cos(self.theta), -math.sin(self.theta),0],
            [0, math.sin(self.theta), math.cos(self.theta),0],
            [0,0,0,1]
        ])

class Translation(Transformation):
    def __init__(self, translation_vector):
        self.translation_vector = translation_vector
        super().__init__()

    def create_matrix(self):
        return Matrix([
            [1,0,0,self.translation_vector.x],
            [0,1,0,self.translation_vector.y],
            [0,0,1,self.translation_vector.z],
            [0,0,0,1]
        ])


class Vector3:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __sub__(self, other):
        return Vector3(self.x-other.x, self.y-other.y, self.z-other.z)

    def __add__(self, other):
        return Vector3(self.x+other.x, self.y+other.y, self.z+other.z)

    def scale(self, scalar):
        return Vector3(scalar*self.x, scalar*self.y, scalar*self.z)

    def dot(self, other):
        return self.x*other.x + self.y*other.y + self.z*other.z

    def normalize(self):
        return self.scale(1 / self.magnitude())

    def magnitude(self):
        return math.sqrt(self.x*self.x + self.y*self.y + self.z*self.z)

    def cross(self, other):
        # from defintion of cross product
        return Vector3(
            self.y*other.z - self.z*other.y,
            self.z*other.x - self.x*other.z,
            self.x*other.y - self.y*other.x
        )

    def __str__(self):
        return f"[{self.x}, {self.y}, {self.z}]"

class Vector4(Vector3):
    # will primarily use a 3d vector with homogeneous coordinate h
    # so some operations will treat as a vec3 and simply preserve the h
    def __init__(self, x, y, z, h, color=None, normal=None):
        self.x = x
        self.y = y
        self.z = z
        self.h = h
        self.color = color
        self.normal = normal

    def __sub__(self, other):
        return Vector4(self.x-other.x, self.y-other.y, self.z-other.z, self.h, color=self.color, normal=self.normal)

    def __add__(self, other):
        return Vector4(self.x+other.x, self.y+other.y, self.z+other.z, self.h, color=self.color, normal=self.normal)

    def scale(self, scalar):
        return Vector4(scalar*self.x, scalar*self.y, scalar*self.z, self.h, color=self.color, normal=self.normal)

    def __str__(self):
        return f"[{self.x}, {self.y}, {self.z}, {self.h}]"

def matrix_tests():
    # some basic tests
    A = Matrix([
        [1,2],
        [3,4],
        [5,6],
    ])

    B = Matrix([
        [1,2,3,4],
        [5,6,7,8],
    ])

    C = Matrix([
        [1,2,3,4],
        [5,6,7,8],
        [1,2,3,4],
        [5,6,7,8]
    ])

    vec4 = Vector4(1,2,3,4)
    
    print(A+A)
    print(A*B)
    print(A.scale(10))
    print(C.mul_vec4(vec4))

def vector_tests():
    a = Vector3(1,3,4)
    b = Vector3(2,7,-5)
    print(a + b)
    print(a.scale(2))
    print(a.dot(b))
    print(a.magnitude())
    print(a.cross(b))
    a_normalized = a.normalize()
    print(a_normalized)
    print(a_normalized.magnitude())

if __name__=="__main__":
    # vector_tests()
    matrix_tests()