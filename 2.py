import turtle as tu
import math
import time
from functools import wraps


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
        if (not isinstance(other, (int, float, Matrix3x3, Vector3))):
            raise ValueError("Умножение возможно только на число, матрицу или вектор")            
        if (isinstance(other, Matrix3x3)):
            result_vector = [0, 0 ,0]
            for i in range(3):
                for j in range(3):
                    result_vector[i] += other.volues[i][j] * self.to_list()[j]
            return Vector3(result_vector[0], result_vector[1], result_vector[2])
        if (isinstance(other, Vector3)):
            return Vector3(self.y * other.z - self.z * other.y, 
                           self.z * other.x - self.x * other.z, 
                           self.x * other.y - self.y * other.x)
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

    def get_angle(self, other):
        if (not isinstance(other, (Vector3))):
            raise ValueError("Вычисление угла возможно только между двумя векторами")

        sk_vec = self.sk_mul(other)
        mag = self.magnitude() * other.magnitude()
        if (mag != 0):
            return math.acos(sk_vec/mag)
        else:
            raise ZeroDivisionError("Ни один из векторов не может быть нулевой длины")

    def sk_mul(self, other):
        if (not isinstance(other, (Vector3))):
            raise ValueError("Вычисление сколярного произведения возможно только между двумя векторами")

        return Vector3(self.x * other.x, self.y * other.y, self.z * other.z)
        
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

class FPS:
    START_TIME = time.time()
    LAST_FPS_CHECK = 0
    FPS = 24
    DELTA_TIME = 0

    def time_sence_start():
        return time.time() - FPS.START_TIME

    def FPS_counter(func):
        @wraps(func)
        def wrapped(self, *args, **kwargs):
            start = time.perf_counter()

            result = func(self, *args, **kwargs)

            frame_time = time.perf_counter() - start
            target_time = 1 / FPS.FPS
            time.sleep(max(0, target_time - frame_time))

            FPS.DELTA_TIME = time.perf_counter() - start
            FPS.LAST_FPS_CHECK += FPS.DELTA_TIME

            print(
                f"FPS: {1 / FPS.DELTA_TIME:.2f} | "
                f"Delta time: {FPS.DELTA_TIME:.4f}"
            )
            return result
        return wrapped

def get_normal_by_3_points(p1: Vector3, p2: Vector3, p3: Vector3):
    vec1 = p1 - p3
    vec2 = p2 - p3
    return (vec1 * vec2).normalized_vetor()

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

    def __init__(self, pointsList: list[Vector3], normalsColorized: list[list[Vector3, Color]], connectionsList: list[list[int]], centerOfMass: Vector3 = Vector3(), globalPosition: Vector3 = Vector3()):
        '''
        Саммари:
            pointsList - список точек фигуры
            normals_colorized - список списков из нормли к пломскости и цвета этой плоскости
            connectionsList - список списков из индексов-связей между точко и нормалью плоскости к которой она относится
            centerOfMass - НЕ ИМПЛЕМЕНТИРОВАННО точка вокруг которой порисходит вращение фигуры
            globalPosition - точка смещения фигуры относительно глобальных координат
        '''
        self.mass_center: Vector3 = centerOfMass
        self.global_position: Vector3 = globalPosition
        self.scale = 1
        self.transform_vectors = [Vector3(1, 0, 0), Vector3(0, 1, 0), Vector3(0, 0, 1)]
        self.normals_colorized: list[list[Vector3, Color]] = normalsColorized
        self.vertices_coralated_to_normals: list[Vector3, list[int]] = [[i, []] for i in pointsList]
        for i in range(len(connectionsList)):
            if (len(connectionsList[i]) != 2):
                raise IndexError("в списке connectionsList должно быть ровно 2 указателя, указатель на вершину и указатель на нормаль")
            if (connectionsList[i][0] > len(pointsList)):
                raise IndexError("указатели на нормаль в connectionsList должены быть меньше количества вершин")
            if (connectionsList[i][1] > len(normalsColorized)):
                raise IndexError("указатели на нормаль в connectionsList должены быть меньше количества нормалей")
            for j in range(len(self.vertices_coralated_to_normals)):
                if (self.vertices_coralated_to_normals[j][0] == pointsList[connectionsList[i][0]]):
                    self.vertices_coralated_to_normals[j][1].append(connectionsList[i][1])

        for i in range(len(self.normals_colorized)):
            if (self.normals_colorized[i][0].magnitude() == 0):
                points = []
                for j in range(len(self.vertices_coralated_to_normals)):
                    if (i in self.vertices_coralated_to_normals[j][1]):
                        points.append(self.vertices_coralated_to_normals[j][0])
                normal = get_normal_by_3_points(points[0], points[1], points[2])
                median = (points[0] + points[1] + points[2])/3
                if ((normal + median - self.mass_center).magnitude() > ((normal * -1) + median - self.mass_center).magnitude()):
                    print(normal)
                    normal *= -1
                self.normals_colorized[i][0] = normal
                print(i, normal)


    def set_position(self, newGlobalPosition: Vector3):
        self.global_position = newGlobalPosition

    def shift_position(self, shiftAmount: Vector3):
        self.global_position += shiftAmount

    def scale_change(self, scale: float):
        for i in self.vertices_coralated_to_normals:
            i[0] *= max(0, scale)

    def rotate(self, angle: float, axis: Vector3):
        axis.normalize()
        angle = angle * 3.14/180 * FPS.DELTA_TIME
        R = Matrix3x3()
        K = Matrix3x3([[0, axis.z * (-1), axis.y], 
                       [axis.z, 0, axis.x * (-1)],
                       [axis.y * (-1), axis.x, 0]])
        R += K * math.sin(angle)
        R += K * K * (1 - math.cos(angle))
        for point in range(len(self.vertices_coralated_to_normals)):
            self.vertices_coralated_to_normals[point][0] = (self.vertices_coralated_to_normals[point][0] + self.mass_center) * R
        for i in range(3):
            self.transform_vectors[i] *= R

    # TODO: rewrite or can be deleted?
    def to_2D(self):
        poitns_list_2D = [Vector3(i.x/(abs(i.z) if i.z != 0 else 1) * Shape3D.WIDTH, ((i.y/abs(i.z)) if i.z != 0 else 0) * Shape3D.HEIGHT, i.z) for i in self.vertices_coralated_to_normals]
        return poitns_list_2D

    def DrawShape(self):
        for playne_index in range(len(self.normals_colorized)):
            if (self.is_plane_visible(playne_index)):
                self.DarwPlane(playne_index)
            # Shape3D.DrawLine(Vector3(playne_index/2 + 2, 0, 10), 
            #                  Vector3(0, self.is_plane_visible(playne_index), 0) + Vector3(playne_index/2 + 2, 0, 10), 
            #                  color=self.normals_colorized[playne_index][1].get_hex() , is_debug = True)
            # tu.update()
            # time.sleep(2)
            # tu.clear()

    def is_plane_visible(self, id):
        normal = self.transform_direction(self.normals_colorized[id][0])
        plane_center = Vector3()
        amount = 0
        for i in self.vertices_coralated_to_normals:
            if (id in i[1]):
                plane_center += i[0]
                amount += 1
        if (amount != 0):
            plane_center /= amount
        else:
            raise IndexError("Данного id нет в списке")
        plane_center += self.global_position
        rs = normal.x * plane_center.x + normal.y * plane_center.y + normal.z * plane_center.z
        return rs >= 0

    # TODO: debug
    def GetRaw(self):
        points: list[Vector3] = [i[0] for i in self.vertices_coralated_to_normals]
        connections: list[list[int]] = []
        for i in range(len(self.vertices_coralated_to_normals)):
            for j in self.vertices_coralated_to_normals[i]:
                connections.append([i, j])
        return points, self.normals_colorized, connections

    # TODO: rewrite
    # def __str__(self):
    #     string = ""
    #     for i in range(len(self.vertices_coralated_to_normals)):
    #         string += str(i) + "\n" + str([str(j) for j in self.vertices_coralated_to_normals[i]]) + "\n"
    #     return string

    # TODO: rewrite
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

    def DarwPlane(self, noramlId):
        plane_vertices = []
        for i in range(len(self.vertices_coralated_to_normals)):
            if (noramlId in self.vertices_coralated_to_normals[i][1]):
                plane_vertices.append(self.vertices_coralated_to_normals[i][0])

        # print(self.normals_colorized[noramlId][1].get_hex())
        tu.fillcolor(self.normals_colorized[noramlId][1].get_hex())
        if (len(plane_vertices) == 3):
            tu.goto(((plane_vertices[0] + self.global_position) * self.scale).ScreenPoints(WIDTH=Shape3D.WIDTH, HEIGHT=Shape3D.HEIGHT))
            tu.begin_fill()
            for i in range(len(plane_vertices)):
                Shape3D.DrawLine((plane_vertices[i - 1] + self.global_position) * self.scale, (plane_vertices[i] + self.global_position) * self.scale)
        # tu.dot(10, "red")
        tu.end_fill()

    def DrawLine(from_point: Vector3, to_point: Vector3, color: str = "green", is_debug: bool = False):
        thikness = 0

        print(type(from_point))
        if ((from_point.z + to_point.z)/2 > 0):
            thikness = Shape3D.MAX_PENSIZE/abs((from_point.z + to_point.z)/2)
        tu.pensize(thikness)
        tu.penup()
        tu.goto(from_point.ScreenPoints(WIDTH=Shape3D.WIDTH, HEIGHT=Shape3D.HEIGHT))
        if (is_debug):
            tu.color(color)
            tu.pendown()
            tu.dot(thikness*2)
        tu.goto(to_point.ScreenPoints(WIDTH=Shape3D.WIDTH, HEIGHT=Shape3D.HEIGHT))
        tu.penup()

    def transform_direction(self, vector: Vector3):
        res_vec = Vector3()
        listed_vector = vector.to_list()
        for i in range(3):
            res_vec += self.transform_vectors[i] * listed_vector[i]
        return res_vec


class Space3D:
    defaul_shapes = {
        "tetraider": ([Vector3(list(map(float, i.split(",")))[0], list(map(float, i.split(",")))[1], list(map(float, i.split(",")))[2]) for i in "-1,-1,-1;1,-1,-1;0,-1,1;0,1,-0.25".split(";")],
                      [[Vector3(), Color(0, 0, 255)], [Vector3(), Color(0, 255, 0)], [Vector3(), Color(0, 255, 255)], [Vector3(), Color(255, 0, 0)]],
                     [[0, 0], [0, 1], [0, 2], [1, 0], [1, 2], [1, 3], 
                      [2, 0], [2, 1], [2, 3], [3, 1], [3, 2], [3, 3]],
                      Vector3(0, 0, 0), Vector3(0, 0, 0)),
        "cube": ([Vector3(list(map(float, i.split(",")))[0], list(map(float, i.split(",")))[1], list(map(float, i.split(",")))[2]) for i in "-1,-1,-1;-1,1,-1;1,-1,-1;1,1,-1;-1,-1,1;1,-1,1;-1,1,1;1,1,1".split(";")],
                      [[Vector3(), Color(0, 0, 255)], [Vector3(), Color(0, 0, 255)], [Vector3(), Color(0, 255, 255)], 
                       [Vector3(), Color(0, 255, 255)], [Vector3(), Color(255, 0, 0)], [Vector3(), Color(255, 0, 0)], 
                       [Vector3(), Color(0, 255, 0)], [Vector3(), Color(0, 255, 0)], [Vector3(), Color(255, 255, 0)], 
                       [Vector3(), Color(255, 255, 0)], [Vector3(), Color(255, 255, 255)], [Vector3(), Color(255, 255, 255)]],
                     [[0, 0], [1, 0], [2, 0], [1, 1], [2, 1], [3, 1], 
                      [0, 2], [6, 2], [4, 2], [0, 3], [1, 3], [6, 3], 
                      [0, 4], [5, 4], [4, 4], [0, 5], [2, 5], [5, 5], 
                      [6, 6], [3, 6], [7, 6], [1, 7], [3, 7], [6, 7], 
                      [2, 8], [7, 8], [5, 8], [2, 9], [3, 9], [7, 9], 
                      [4, 10], [7, 10], [6, 10], [4, 11], [5, 11], [7, 11]],
                      Vector3(0, 0, 0), Vector3(0, 0, 0)),
    }
    def __init__(self):
        self.shapes: list[Shape3D] = []
        tu.bgcolor("black")
        tu.tracer(0)
        tu.hideturtle()
        self.Update_sreen()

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

    @FPS.FPS_counter
    def Update_sreen(self):
        tu.clear()
        render_queue = sorted(self.shapes, key=lambda x: x.global_position.z)[::-1]
        for shape in render_queue:
            if (shape.global_position.z >= 0):
                shape.DrawShape()
        tu.update()
space = Space3D()
FPS.FPS = 55
space + Shape3D(Space3D.defaul_shapes["cube"][0], Space3D.defaul_shapes["cube"][1], Space3D.defaul_shapes["cube"][2])
space + Shape3D(Space3D.defaul_shapes["tetraider"][0], Space3D.defaul_shapes["tetraider"][1], Space3D.defaul_shapes["tetraider"][2])
space.shapes[0].shift_position(Vector3(0, 0, 10))
space.shapes[1].scale_change(0.5)
for _ in range(1000):
    space.shapes[0].rotate(25, Vector3(1, 1, 0))
    space.shapes[1].set_position(Vector3(0 + math.sin(FPS.LAST_FPS_CHECK * 2) * 5, 0, 10 + math.cos(FPS.LAST_FPS_CHECK * 2) * 5))
    space.Update_sreen()
    print(FPS.time_sence_start())
tu.done()
