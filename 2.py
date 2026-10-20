import turtle as tu
import math

class Vector3:
    def __init__(self, x = 0, y = 0, z = 0):
        self.x = x
        self.y = y
        self.z = z

    def normalize(self):
        vector_magnitude = self.magnitude()
        self.x /= vector_magnitude
        self.y /= vector_magnitude
        self.z /= vector_magnitude

    def normalized_vetor(self):
        vector_magnitude = self.magnitude()
        new_vector = self / vector_magnitude
        return new_vector

    def magnitude(self):
        return (self.x**2 + self.y**2 + self.z**2)**0.5
    
    def to_2D(self):
        if (self.z != 0):
            return (self.x/abs(self.z), self.y/abs(self.z))
        else:
            return (self.x, self.y)

    def ScreenPoints(self, WIDTH, HEIGHT):
        x, y = self.to_2D()
        x = x*WIDTH
        y = y*HEIGHT
        return x, y
    
    def to_list(self):
        return self.x, self.y, self.z

    def __truediv__(self, other):
        if (not isinstance(other, (int, float)) or other == 0):
            if (other == 0):
                raise ZeroDivisionError("Деление на ноль не возможно")
            else:
                raise ValueError("Деление возможно только на число")
        else:
            return Vector3(self.x / other, self.y / other, self.z / other)
            
    def __mul__(self, other):
        if (not isinstance(other, (int, float, Matrix3x3))):
            raise ValueError("Умножение возможно только на число")            
        if (isinstance(other, Matrix3x3)):
            result_vector = [0, 0 ,0]
            for i in range(3):
                for j in range(3):
                    result_vector[i] += other.volues[i][j] * self.to_list()[j]
            return Vector3(result_vector[0], result_vector[1], result_vector[2])
        else:
            return Vector3(self.x * other, self.y * other, self.z * other)

    def __add__(self, other):
        if (not isinstance(other, (Vector3))):
            raise ValueError("Сложение возможно только между векторами")
        else:
            return Vector3(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        if (not isinstance(other, (Vector3))):
            raise ValueError("Вычетание возможно только между векторами")
        else:
            return self + (other * (-1))

    def __str__(self):
        return str([self.x, self.y, self.z])

class Matrix3x3:
    def __init__(self, matrixVolues: list[list[float]] = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]):
        self.volues = matrixVolues

    def __add__(self, other):
        if (isinstance(other, Matrix3x3)):
            result_matrix = [[0, 0, 0] for _ in range(3)]
            for i in range(3):
                for j in range(3):
                    result_matrix[i][j] = self.volues[i][j] + other.volues[i][j]
            return Matrix3x3(result_matrix)
        else:
            raise ValueError("Поддерживаеться только сложение матриц 3 на 3")
        # if (isinstance(other, (int, float))):

    def __mul__(self, other):
        if (isinstance(other, (int, float))):
            result_matrix = [[0, 0, 0] for _ in range(3)]
            for i in range(3):
                for j in range(3):
                    result_matrix[i][j] = self.volues[i][j] * other
            return Matrix3x3(result_matrix)
        if (isinstance(other, Matrix3x3)):
            result_matrix = [[0, 0, 0] for _ in range(3)]
            for i in range(3):
                for j in range(3):
                    for k in range(3):
                        result_matrix[i][j] += self.volues[i][k] * other.volues[k][j]
            return Matrix3x3(result_matrix)
        else:
            raise ValueError("Ошибка выбора умножаемого типа типа")

class Color:
    def __init__(self, r: int, g: int, b: int):
        if (not(0 <= r <= 255) or not(0 <= g <= 255) or not(0 <= b <= 255)):
            raise ValueError("Выход за пределы цветового пространства")
        if (not isinstance(r, int) or not isinstance(b, int) or not isinstance(b, int)):
            raise ValueError("Неверный тип значения")
        self.r = r
        self.g = g
        self.b = b

    def get_hex(self):
        r = hex(self.r)[2:].zfill(2)
        g = hex(self.g)[2:].zfill(2)
        b = hex(self.b)[2:].zfill(2)
        return f"#{r.upper()}{g.upper()}{b.upper()}"

    def __add__(self, other):
        if (not isinstance(other, (Color))):
            raise ValueError("Сложение возможно только между векторами")
        else:
            return Color(self.r + other.r, self.g + other.g, self.b + other.b)

    def __str__(self):
        return self.get_hex()

    def get_rgb(self):
        return self.r, self.g, self.b

    def from_hex(hex: str):
        if (hex[0] != "#" or len(hex[1:]) != 6):
            raise ValueError("Не верное представление hex кода, формат должен представлять #RRGGBB")

        try:
            r = int(hex[1:3], 16)
            g = int(hex[3:5], 16)
            b = int(hex[5:7], 16)
            return Color(r, g, b)
        except ValueError:
            raise ValueError("Не верное кодирование hex кода, диапазон значений должен быть от 0 до F в 16-ричной системе счисления")


    
class Shape3D:
    MAX_PENSIZE = 50
    WIDTH = 800
    HEIGHT = 800

    # def __init__(self, pointsList: list[vector3], connectionsList: list[list[int]], centerOfMass: vector3 = vector3(), globalPosition: vector3 = vector3()):
    #     self.mass_center: vector3 = centerOfMass
    #     self.global_position: vector3 = globalPosition
    #     self.scale = 1
    #     self.points_list: dict[vector3, list[int]] = [[i + self.mass_center, []] for i in pointsList]
    #     for i in connectionsList:
    #         if (i[0] < len(self.points_list) and i[1] < len(self.points_list)):
    #             self.points_list[i[0]][1].append(i[1])
    #     self.transform_vectors = [vector3(1, 0, 0), vector3(0, 1, 0), vector3(0, 0, 1)]


    # Саммари:
    #   pointsList - список точек фигуры
    #   normals_colorized - список списков из нормли к пломскости и цвета этой плоскости
    #   connectionsList - список списков из индексов-связей между точко и нормалью плоскости к которой она относится
    #   centerOfMass - НЕ ИМПЛЕМЕНТИРОВАННО точка вокруг которой порисходит вращение фигуры
    #   globalPosition - точка смещения фигуры относительно глобальных координат
    def __init__(self, pointsList: list[Vector3], normals_colorized: list[list[Vector3, Color]], connectionsList: list[list[int]], centerOfMass: Vector3 = Vector3(), globalPosition: Vector3 = Vector3()):
        self.mass_center: Vector3 = centerOfMass
        self.global_position: Vector3 = globalPosition
        self.scale = 1
        self.connected_points: dict[Vector3, list[Color, list[Vector3]]] = [[i[0], [i[1], []]] for i in normals_colorized]
        for i in range(len(connectionsList)):
            if (connectionsList[i][0] > len(normals_colorized)):
                raise IndexError("указатели на нормаль в connectionsList должены быть не больше количества нормалей")
            self.connected_points[normals_colorized[i][0]][1][1].append(pointsList[connectionsList[i][1]])


    def set_position(self, newGlobalPosition: Vector3):
        self.global_position = newGlobalPosition

    def shift_shape(self, shiftAmount: Vector3):
        self.global_position += shiftAmount

    def rotate(self, angle: float, axis: Vector3):
        axis.normalize()
        angle = angle * 3.14/180
        R = Matrix3x3()
        K = Matrix3x3([[0, axis.z * (-1), axis.y], 
                       [axis.z, 0, axis.x * (-1)],
                       [axis.y * (-1), axis.x, 0]])
        R += K * math.sin(angle)
        R += K * K * (1 - math.cos(angle))
        for point in range(len(self.points_list)):
            self.points_list[point][0] = (self.points_list[point][0] + self.mass_center) * R
        for i in range(3):
            self.transform_vectors[i] *= R

    def change_scale(self, scale: float):
        self.scale = max(0, scale)

    def to_2D(self):
        poitns_list_2D = [Vector3(i.x/(abs(i.z) if i.z != 0 else 1) * Shape3D.WIDTH, ((i.y/abs(i.z)) if i.z != 0 else 0) * Shape3D.HEIGHT, i.z) for i in self.points_list]
        return poitns_list_2D

    def DrawShape(self):
        for point_index in range(len(self.points_list)):
            for t_point_index in range(len(self.points_list[point_index][1])):
                from_point = (self.points_list[point_index][0] * self.scale) + self.global_position
                to_point = (self.points_list[self.points_list[point_index][1][t_point_index]][0] * self.scale) + self.global_position
                Shape3D.DrawLine(from_point, to_point, "green")

    def UpdateShape(self, DeltaTime: float):
        pass

    def GetRaw(self):
        points: list[Vector3] = [i[0] for i in self.points_list]
        connections: list[list[int]] = [i[1] for i in self.points_list]
        return points, connections

    def __str__(self):
        string = ""
        for i in range(len(self.points_list)):
            string += str(i) + "\n" + str([str(j) for j in self.points_list[i]]) + "\n"
        return string

    def __add__(self, other):
        if (not isinstance(other, Shape3D)):
            raise TypeError("Объеденение поддерживается только между фигурами")
        
        p1, c1 = self.GetRaw()
        p2, c2 = other.GetRaw()
        p1 = [i + self.global_position for i in p1]
        p2 = [i + other.global_position for i in p2]
        connections = []
        for i in range(len(p1)):
            for j in range(len(c1[i])):
                connections += [[i, c1[i][j]]]
        for i in range(len(p2)):
            for j in range(len(c2[i])):
                #print(i + len(p1))
                connections += [[i + len(p1), c2[i][j] + len(p1)]]
        #print(connections)
        return Shape3D(p1 + p2, connections, self.mass_center, self.global_position)

    def DarwPlane(self):
        pass

    def DrawLine(from_point: Vector3, to_point: Vector3, color: str, is_debug = False):
        thikness = 0
        if ((from_point.z + to_point.z)/2 > 0):
            thikness = Shape3D.MAX_PENSIZE/abs((from_point.z + to_point.z)/2)
        if (from_point.z <= 0 and to_point.z <= 0):
            tu.color("black")
        else:
            tu.color(color)
        tu.pensize(thikness)
        tu.penup()
        tu.goto(from_point.ScreenPoints(WIDTH=Shape3D.WIDTH, HEIGHT=Shape3D.HEIGHT))
        tu.pendown()
        if (is_debug):
            tu.dot(thikness*2)
        tu.goto(to_point.ScreenPoints(WIDTH=Shape3D.WIDTH, HEIGHT=Shape3D.HEIGHT))
        #tu.update()
    
    def transform_direction(self, vector: Vector3):
        res_vec = Vector3()
        listed_vector = vector.to_list()
        for i in range(3):
            res_vec += self.transform_vectors[i] * listed_vector[i]
        return res_vec


class Space3D:
    defaul_shapes = {
        "cube": ([Vector3(list(map(float, i.split(",")))[0], list(map(float, i.split(",")))[1], list(map(float, i.split(",")))[2]) for i in "1,1,-1;-1,1,-1;-1,-1,-1;1,-1,-1;1,1,1;-1,1,1;-1,-1,1;1,-1,1".split(";")], 
                       [[0, 1], [1, 2], [2, 3], [3, 0],
                        [4, 5], [5, 6], [6, 7], [7, 4],
                        [0, 4], [1, 5], [2, 6], [3, 7]], 
                        Vector3(0, 0, 0), Vector3(0, 0, 0)),
        "tetraider": ([Vector3(list(map(float, i.split(",")))[0], list(map(float, i.split(",")))[1], list(map(float, i.split(",")))[2]) for i in "-1,-1,-1;1,-1,-1;0,-1,1;0,1,-0.25".split(";")],
                       [[0, 1], [1, 2], [2, 3], [3, 0],
                        [3, 1], [2, 0]],
                        Vector3(0, 0, 0), Vector3(0, 0, 0)),
        "octaeder": ([Vector3(list(map(float, i.split(",")))[0], list(map(float, i.split(",")))[1], list(map(float, i.split(",")))[2]) for i in "-1.5,0,0;1.5,0,0;0,-1.5,0;0,1.5,0;0,0,-1.5;0,0,1.5".split(";")],
                       [[0, 2], [0, 3], [0, 4], [0, 5], [1, 2], [1, 3], [1, 4], [1, 5], [2, 4], [2, 5], [3, 4], [3, 5]],
                        Vector3(0, 0, 0), Vector3(0, 0, 0)),
        "sphere": ([Vector3(i[0], i[1], i[2]) for i in [[1.0, 1.0, -1.0],[-1.0, 1.0, -1.0],[-1.0, -1.0, -1.0],[1.0, -1.0, -1.0],[1.0, 1.0, 1.0], [-1.0, 1.0, 1.0], [-1.0, -1.0, 1.0], [1.0, -1.0, 1.0], 
                          [-1.5, 0.0, 0.0], [1.5, 0.0, 0.0], [0.0, -1.5, 0.0], [0.0, 1.5, 0.0], [0.0, 0.0, -1.5], [0.0, 0.0, 1.5]]],
                          [[0, 9], [0, 11], [0, 12], [1, 12], [2, 2], [3, 3], [4, 4], [5, 5], [6, 6], [7, 7], [8, 8], [9, 9], [10, 10], [11, 11], [12, 12], [13, 13]],
                          Vector3(), Vector3(2, 0, 0))
    }
    def __init__(self):
        self.shapes: list[Shape3D] = []
        tu.bgcolor("black")
        tu.tracer(0, 0)
        tu.hideturtle()

    def __add__(self, other):
        if (not isinstance(other, Shape3D)):
            raise ValueError("Отрисовка поддерживается только для фигур")
        else:
            self.shapes.append(other)

    def __sub__(self, other):
        if (not isinstance(other, Shape3D)):
            raise ValueError("Отрисовка поддерживается только для фигур")
        else:
            self.shapes.remove(other)

    def Update(self, deltaTime = 0):
        tu.clear()
        for shape in self.shapes:
            if (shape.global_position.z >= 0):
                shape.DrawShape()
        tu.update()