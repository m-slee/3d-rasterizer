from abc import ABC, abstractmethod
from PIL import Image
from line import *
# from matrix import Matrix, Vector3, Vector4, Scale, ZAxisRotation, YAxisRotation, Translation
from matrix import *
import copy
import math

### will later maybe separate the classes out into own files if needed?

class Raster:
    """ wrapper for PIL's Image """
    def __init__(self, width, height, enable_depth_test=True, bg="black"):
        self.width = width
        self.height = height
        self.image = Image.new("RGB", (width, height), bg)
        self.z_buffer = ZBuffer(width, height)
        self.enable_depth_test = enable_depth_test

    def set_pixel(self, x, y, color, depth=-math.inf):
        """ color is an (r,g,b) tuple """

        if self.enable_depth_test:
            if depth > self.z_buffer.get_depth(x, y): 
                if x >=0 and x < self.width and y >=0 and y < self.height:
                    self.z_buffer.set_depth(x, y, depth)
                    self.image.putpixel((x, y), color)
        else:
            if x >=0 and x < self.width and y >=0 and y < self.height:
                self.image.putpixel((x, y), color)

    def save(self, output_name):
        self.image.save(output_name)


class Scene:
    pass

class Cube: 
    def __init__(self, vertices):
        self.vertices = vertices
        self.edges = self.create_edges()

    def set_color(self, color):
        self.vertices = [
            Vector4(v.x, v.y, v.z, v.h, color=color) for v in self.vertices
        ]

    def clone(self):
        # prototype, so can create a single unit cube, and create copies
        # than can be transformed independently (is essentially a cube_factory)
        return Cube(copy.deepcopy(self.vertices))

    def get_lines(self):
        return [(self.vertices[edge[0]], self.vertices[edge[1]]) for edge in self.edges]

    def create_triangles(self):
        # similar to create_edges, create all triangles for each face of cube?
        # want to add normals here?
        normals = [
            Vector4(0,0,1,1),
            Vector4(0,0,1,1),
            Vector4(0,1,0,1),
            Vector4(0,1,0,1),
            Vector4(0,-1,0,1),
            Vector4(0,-1,0,1),
            Vector4(0,0,-1,1),
            Vector4(0,0,-1,1),
            Vector4(-1,0,0,1),
            Vector4(-1,0,0,1),
            Vector4(1,0,0,1),
            Vector4(1,0,0,1),
        ]

        triangle_vertices = [
            # front face (normal +z)
            [0,1,5],
            [0,4,5],
            # top face (normal +y)
            [4,5,7],
            [4,6,7],
            # bottom face (normal -y)
            [0,1,3],
            [0,2,3],
            # back face (normal -z)
            [2,3,7],
            [2,6,7],
            # left face (normal -x)
            [0,2,6],
            [0,4,6],
            # right face (normal +x)
            [1,3,7],
            [1,5,7],
        ]

        # normals = [
        #     Vector4(0,0,1,1),
        #     Vector4(0,0,1,1),
        #     Vector4(0,1,0,1),
        #     Vector4(0,1,0,1),
        #     Vector4(1,0,0,1),
        #     Vector4(1,0,0,1),
        #     Vector4(0,-1,0,1),
        #     Vector4(0,-1,0,1),
        #     Vector4(0,0,-1,1),
        #     Vector4(0,0,-1,1),
        #     Vector4(-1,0,0,1),
        #     Vector4(-1,0,0,1),
        # ]

        # triangle_vertices = [
        #     # front face (normal +z)
        #     [0,1,5],
        #     [0,4,5],
        #     # top face (normal +y)
        #     [4,5,7],
        #     [4,6,7],
        #     # right face (normal +x)
        #     [1,3,7],
        #     [1,5,7],
        #     # bottom face (normal -y)
        #     [0,1,3],
        #     [0,2,3],
        #     # back face (normal -z)
        #     [2,3,7],
        #     [2,6,7],
        #     # left face (normal -x)
        #     [0,2,6],
        #     [0,4,6],
        # ]

        triangles = []

        for i, vertices in enumerate(triangle_vertices):
            normal = normals[i]
            for vertex in vertices:
                self.vertices[vertex].normal = normal

            triangles.append(
                [self.vertices[vertices[0]], self.vertices[vertices[1]], self.vertices[vertices[2]]] 
            )

        return triangles
        # return [
        #     [self.vertices[vertex[0]], self.vertices[vertex[1]], self.vertices[vertex[2]]] 
        #     for vertex in triangle_vertices
        # ]

    def create_edges(self):
        # vertice pairs corresponding to sides of cube
        return [
            [0, 1],
            [1, 3],
            [3, 2],
            [2, 0],
            [4, 5],
            [5, 7],
            [7, 6],
            [6, 4],
            [0, 4],
            [1, 5],
            [3, 7],
            [2, 6],
        ]


class Color:
    def __init__(self, r, g, b):
        self.r = r
        self.g = g
        self.b = b

    def __mul__(self, scalar):
        return Color(
            (scalar*self.r),
            (scalar*self.g),
            (scalar*self.b)
        )

    def __rmul__(self, scalar):
        return self.__mul__(scalar)

    def mul_componentwise(self, other):
        return Color(
            other.r*self.r, 
            other.g*self.g,
            other.b*self.b
        )


    def __add__(self, other):
        return Color(
            other.r+self.r, 
            other.g+self.g,
            other.b+self.b
        )

    def __str__(self):
        return f"Color({self.r},{self.g},{self.b})"

class Vertex2D:
    """ this represents a fragment (potential pixel) and
        may require a vertice's color and normal
    """
    def __init__(self, x, y, color=None, normal=None):
        self.x = x
        self.y = y
        self.color = color
        self.normal = normal

class Camera:
    # owns the camera matrix
    def __init__(self, position, gaze_dir, up_dir):
        self.position = position
        self.gaze_dir = gaze_dir
        self.up_dir = up_dir
        self.matrix = self.create_camera_matrix()

    def create_camera_matrix(self):
        # uses position ,and dirs (in standard basis) (see eq. 7.4 Shirley)

        # create basis for camera frame
        w = self.gaze_dir.normalize().scale(-1)
        u = self.up_dir.cross(w).normalize()
        v = w.cross(u)

        right_matrix = Matrix([
            [1,0,0,-self.position.x],
            [0,1,0,-self.position.y],
            [0,0,1,-self.position.z],
            [0,0,0,1]
        ])

        left_matrix = Matrix([
            [u.x,u.y,u.z, 0],
            [v.x,v.y,v.z, 0],
            [w.x,w.y,w.z, 0],
            [0,0,0,1]
        ])

        return left_matrix*right_matrix

class LightSource:
    def __init__(self, position, color, ambient_strength=0.1):
        self.position = position
        self.color = color
        self.ambient_strength = ambient_strength

    def get_ambient_color(self):
        return self.ambient_strength * self.color

    def get_diffuse(self, diffuse_value):
        return diffuse_value * self.color

class Rasterizer:
    def __init__(self, width, height, bg="black"):
        self.width = width
        self.height = height
        self.raster = Raster(width, height, bg=bg)
        # can add a wireframe mode to render objects with lines?

    def rasterize(self):
        pass

    def clip(self):
        # need to implement this at some point, for now just keep all objects inside viewing volume?
        pass

    def draw_triangle(self, vertices, depth=-math.inf):
        # may need a few div by 0 checks/etc.

        # vertices is 3 Vertex2D each with an attributes array 
        # (will have color information as first entry)
        x_min = min([vertex.x for vertex in vertices])
        x_max = max([vertex.x for vertex in vertices])
        y_min = min([vertex.y for vertex in vertices])
        y_max = max([vertex.y for vertex in vertices])

        p0 = vertices[0]
        p1 = vertices[1]
        p2 = vertices[2]

        c0 = vertices[0].color
        c1 = vertices[1].color
        c2 = vertices[2].color

        # this comes directly from Shirley's book for computing barycentric coordinates
        f_01_gamma = self._implicit_line_equation(p0.x, p0.y, p1.x, p1.y, p2.x, p2.y)
        f_12_alpha = self._implicit_line_equation(p1.x, p1.y, p2.x, p2.y, p0.x, p0.y)
        f_20_beta = self._implicit_line_equation(p2.x, p2.y, p0.x, p0.y, p1.x, p1.y)

        # arbitrary test point used for determining which pixel to draw when triangles share an edge
        OFFSCREEN_X = -1
        OFFSCREEN_Y = -1
        f_01_offscreen = self._implicit_line_equation(p0.x, p0.y, p1.x, p1.y, OFFSCREEN_X, OFFSCREEN_Y)
        f_12_offscreen = self._implicit_line_equation(p0.x, p0.y, p1.x, p1.y, OFFSCREEN_X, OFFSCREEN_Y)
        f_20_offscreen = self._implicit_line_equation(p0.x, p0.y, p1.x, p1.y, OFFSCREEN_X, OFFSCREEN_Y)

        for y in range(y_min, y_max+1):
            for x in range(x_min, x_max+1):
                # compute barycentric coordinates
                f_01 = self._implicit_line_equation(p0.x, p0.y, p1.x, p1.y, x, y)
                f_12 = self._implicit_line_equation(p1.x, p1.y, p2.x, p2.y, x, y)
                f_20 = self._implicit_line_equation(p2.x, p2.y, p0.x, p0.y, x, y)

                alpha = 0
                beta = 0
                gamma = 0

                if f_12_alpha != 0 and f_20_beta != 0 and f_01_gamma != 0:
                    alpha = f_12 / f_12_alpha 
                    beta = f_20 / f_20_beta
                    gamma = f_01 / f_01_gamma 

                if alpha >= 0 and beta >= 0 and gamma >= 0:
                    # this indicates the point is in the triangle (is a convex comb. so sums to 1)
                    # and checks for which side of shared edge test point is on (for choosing which pixel to render)
                    # basically checks if it is on the interior of the triangle or on the same side of the shared line
                    # as the test point
                    if (
                        (alpha > 0 or f_12_alpha*f_12_offscreen > 0) and
                        (beta > 0 or f_20_beta*f_20_offscreen > 0) and
                        (gamma > 0 or f_01_gamma*f_01_offscreen > 0) 
                    ):
                        color = alpha*c0 + beta*c1 + gamma*c2
                        self.raster.set_pixel(x, y, (int(color.r*255), int(color.g*255), int(color.b*255)), depth=depth)
                        # self.raster.set_pixel(x, y, (255,0,0))

    def draw_line(self, start, end):
        # start and end are points of form (x0, y0), (y0, y1)
        # using midpoint algorithm for line drawing

        x0 = start[0]
        y0 = start[1]
        x1 = end[0]
        y1 = end[1]

        if x0 > x1:
            temp = x0
            x0 = x1
            x1 = temp

            temp = y0
            y0 = y1
            y1 = temp

        dx = x1 - x0
        dy = y1 - y0

        line_strategy = self.create_line_strategy(dy, dx)
        line_strategy.draw_line(self.raster, x0, y0, x1, y1)

    def create_line_strategy(self, dy, dx):
        # factory method to create LineStrategy
        # maybe create a dict of each in constructor to avoid
        # object construction each time, for now I don't care.
        if dx == 0:
            return VerticalLine()

        m = dy / dx

        if m > 0 and m <= 1:
            # m in (0, 1]
            return PositiveSmallSlopeLine()
        elif m <= 0 and m > -1:
            # m in (-1, 0]
            return NegativeSmallSlopeLine()
        elif m > 0 and m > 1:
            # m in (1, inf)
            return PositiveLargeSlopeLine()
        else:
            # m in (-inf, -1]
            return NegativeLargeSlopeLine()

    def _implicit_line_equation(self, x0, y0, x1, y1, x, y):
        # evaluates implict equation of line defined by params as (x,y)
        return (y0-y1)*x + (x1-x0)*y + x0*y1 - x1*y0

    def save(self, output_name):
        self.raster.save(output_name)

class Clipper:
    # here is a potential resource for implementing clipping?
    # https://cs418.cs.illinois.edu/website/text/clipping.html
    pass

class ViewVolume:
    """ defines the bounding planes for the view volume,
        (orthographic/persepective) used for computing the
        projection transformation (follows convention in Shirley)
        (looking toward the -z axis)
    
    """
    def __init__(
        self,
        left,
        right,
        bottom,
        top,
        near,
        far
    ):
        self.left = left
        self.right = right
        self.bottom = bottom
        self.top = top
        self.near = near
        self.far = far

class ZBuffer:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.buffer = [
            [-math.inf for x in range(width)]
            for y in range(height)
        ]

    def get_depth(self, x, y):
        if x > 0 and x < self.width and y > 0 and y < self.height:
            return self.buffer[y][x]
        return -math.inf

    def set_depth(self, x, y, depth):
        self.buffer[y][x] = depth


class Renderer:
    # maybe need this, since rasterizer will be part of the graphics pipeline?
    def __init__(self, width, height, view_volume=None, camera=None, bg="black"):
        # should probably own the image raster as well?
        # self.rasterizer = rasterizer
        # create viewing transformation matrices here?
        self.width = width
        self.height = height
        self.rasterizer = Rasterizer(width, height, bg=bg)
        self.view_volume = view_volume
        self.viewport_matrix = self.create_viewport_matrix(width, height)
        self.perspective_matrix = self.create_perspective_matrix(view_volume)
        self.camera = camera

    def save(self, output_name):
        # change later if renderer needs to own the raster?
        self.rasterizer.save(output_name)

    def create_viewport_matrix(self, width, height):
        """ maps from canonical view volume to screen space/pixel coordinates, from eq. 7.2 Shirley"""
        return Matrix([
            [width/2, 0, 0, (width - 1) / 2],
            [0, height/2, 0, (height - 1) / 2],
            [0, 0, 1, 0],
            [0, 0, 0, 1]
        ])

    def create_perspective_matrix(self, view_volume):
        """ maps from persepctive view volume to canonical view volume, from eq. 7.3 Shirley"""

        # maps from camera coords to persepective to canonical view volume

        orthographic_matrix = Matrix([
            [2/(view_volume.right - view_volume.left), 0, 0, -1*(view_volume.right + view_volume.left) / (view_volume.right - view_volume.left)],
            [0, 2/(view_volume.top - view_volume.bottom), 0, -1*(view_volume.top + view_volume.bottom) / (view_volume.top - view_volume.bottom)],
            [0, 0, 2/(view_volume.near - view_volume.far), -1*(view_volume.near + view_volume.far) / (view_volume.near - view_volume.far)],
            [0, 0, 0, 1]
        ])

        perspective_matrix = Matrix([
            [view_volume.near, 0, 0, 0],
            [0, view_volume.near, 0, 0],
            [0,0, view_volume.near + view_volume.far, -view_volume.far*view_volume.near],
            [0, 0, 1, 0]
        ])

        return orthographic_matrix*perspective_matrix

    def render_wireframe(self, scene, scene_transforms):
        transformation = self.viewport_matrix * self.perspective_matrix * self.camera.matrix

        for cube in scene:
            # scene is a list of cubes for now?
            lines = cube.get_lines()

            for line in lines:

            # need to implement a matrix vector multiply,
            # and need to decide how to represent points (as vec4 with homogeneous coordinates?)
            # (harcoding list of line endpoints as vec4s for now)
                # first apply the transformation (should be a list for each object in scene)
                start = line[0]
                end = line[1]

                for transform in scene_transforms:
                    start = transform.apply(start)
                    end = transform.apply(end)

                start = transformation.mul_vec4(start)
                end = transformation.mul_vec4(end)
                # operations up to here would be considered the vertex processing stage
                # may want to get color information here
                
                # then the rasterization phase
                self.rasterizer.draw_line(
                    (int(start.x / start.h), int(start.y / start.h)),
                    (int(end.x / end.h), int(end.y / end.h))
                )


    def render(self, scene, scene_transforms):
        # will implement graphics pipeline here
        # scene will be a list of vertices (each object in scene)
        # will use projection matrix to get 2D coords (image space)
        # of each, then pass to rasterizer, then to the remaining stages
        # the parts of the projection could be own classes (like Camera)
        # as well as the remaining parts of the pipeline?
        transformation = self.viewport_matrix * self.perspective_matrix * self.camera.matrix

        for cube in scene:
            # scene is a list of cubes for now?
            triangles = cube.create_triangles()

            for triangle in triangles:

            # need to implement a matrix vector multiply,
            # and need to decide how to represent points (as vec4 with homogeneous coordinates?)
            # (harcoding list of line endpoints as vec4s for now)
                # first apply the transformation (should be a list for each object in scene)
                v0 = triangle[0]
                v1 = triangle[1]
                v2 = triangle[2]

                for transform in scene_transforms:
                    v0 = transform.apply(v0)
                    v1 = transform.apply(v1)
                    v2 = transform.apply(v2)

                v0 = transformation.mul_vec4(v0)
                v1 = transformation.mul_vec4(v1)
                v2 = transformation.mul_vec4(v2)
                # operations up to here would be considered the vertex processing stage
                # may want to get color information here

                # change/update color info later?
                triangle_vertex2d = [
                    Vertex2D(int(v0.x / v0.h), int(v0.y / v0.h), color=Color(0,0,1)),
                    Vertex2D(int(v1.x / v1.h), int(v1.y / v1.h), color=Color(0,0,1)),
                    Vertex2D(int(v2.x / v2.h), int(v2.y / v2.h), color=Color(0,0,1)),
                ]
                
                # (need a light source, obtaining normals from cube/etc.)
                # then the rasterization phase
                self.rasterizer.draw_triangle(triangle_vertex2d)

class PhongLightingRenderer(Renderer):
    def __init__(self, width, height, view_volume=None, camera=None, light_source=None, bg="black"):
        super().__init__(width, height, view_volume, camera, bg)
        self.light_source = light_source

    def render(self, scene, scene_transforms):
        transformation = self.viewport_matrix * self.perspective_matrix * self.camera.matrix

        for i, cube in enumerate(scene):
            triangles = cube.create_triangles()

            for triangle in triangles:

                vertices = [vertex for vertex in triangle]
                v_world_space = [vertex for vertex in triangle]
                normals = [vertex.normal for vertex in triangle]
                # these are the correct world coordinates of objects?
                
                # obtain world space coords of vertices and normals
                for transform in scene_transforms[i]:
                    v_world_space = [transform.apply(vertex) for vertex in v_world_space]
                    normals = [transform.apply(normal) for normal in normals]

                # get screen space of vertices
                v0 = transformation.mul_vec4(v_world_space[0])
                v1 = transformation.mul_vec4(v_world_space[1])
                v2 = transformation.mul_vec4(v_world_space[2])


                # lighting comps (lighting is done in world space)?
                ambient_strength = self.light_source.get_ambient_color()
                ambient_colors = [ambient_strength.mul_componentwise(vertex.color) for vertex in triangle]

                light_dirs = [(self.light_source.position - vertex).normalize() for vertex in v_world_space]

                diffuse_quantities = [
                    self.light_source.get_diffuse(max(normal.dot(light_dir), 0)) 
                    for normal, light_dir in zip(normals, light_dirs)
                ]

                ambient_diffuse_sums = [ambient + diffuse for diffuse, ambient in zip(diffuse_quantities, ambient_colors)]
                colors = [
                    ambient_diffuse_sum.mul_componentwise(vertex.color)
                    for ambient_diffuse_sum, vertex in zip(ambient_diffuse_sums, v_world_space)
                ]

                triangle_vertex2d = [
                    Vertex2D(int(v0.x / v0.h), int(v0.y / v0.h), color=colors[0]),
                    Vertex2D(int(v1.x / v1.h), int(v1.y / v1.h), color=colors[1]),
                    Vertex2D(int(v2.x / v2.h), int(v2.y / v2.h), color=colors[2]),
                ]

                # dot_prods = [
                #     normal.dot(light_dir)
                #     for normal, light_dir in zip(normals, light_dirs)
                # ]

                # contains_negative = any(dot > 0 for dot in dot_prods)

                # if contains_negative: 
                self.rasterizer.draw_triangle(triangle_vertex2d, depth=min([v.z for v in v_world_space]))




def main():
    # rasterizer = Rasterizer(200, 200)

    camera = Camera(
        Vector3(0,0,10),
        Vector3(0,0,1),
        Vector3(0,1,0)
    )

    # l,r,b,t,n,f
    view_volume = ViewVolume(-1,1,-1,1,-1,-2)

    renderer = Renderer(800, 800, view_volume, camera)

    # for wireframe is a list of line endpoints to render
    # scene = [
    #     [Vector4(-1, -1, 1, 1), Vector4(1, -1, 1, 1)]
    # ]
    
    # view volume faces -z so objects must be in -z?
    xStart = -1
    xEnd = 1
    yStart = -1
    yEnd = 1
    zStart = -1
    zEnd = 1

    default_cube = Cube([
        Vector4(xStart, yStart, zEnd, 1),
        Vector4(xEnd, yStart, zEnd, 1),
        Vector4(xStart, yStart, zStart, 1),
        Vector4(xEnd, yStart, zStart, 1),
        Vector4(xStart, yEnd, zEnd, 1),
        Vector4(xEnd, yEnd, zEnd, 1),
        Vector4(xStart, yEnd, zStart, 1),
        Vector4(xEnd, yEnd, zStart, 1),
    ])

    scale = Scale(5,6,1)
    z_rotation = ZAxisRotation(math.pi / 4)
    y_rotation = YAxisRotation(math.pi / 8)
    translation = Translation(Vector3(1,0,-5))

    tall_cube = Cube([
        Vector4(xStart + 20, yStart - 20, zEnd, 1),
        Vector4(xEnd + 10, yStart - 20, zEnd, 1),
        Vector4(xStart + 20, yStart - 20, zStart, 1),
        Vector4(xEnd + 10, yStart - 20, zStart, 1),
        Vector4(xStart + 20, yEnd, zEnd, 1),
        Vector4(xEnd + 10, yEnd, zEnd, 1),
        Vector4(xStart + 20, yEnd, zStart, 1),
        Vector4(xEnd + 10, yEnd, zStart, 1),
    ])

    renderer.render_wireframe([default_cube, tall_cube], [y_rotation, translation, scale])
    renderer.save("render.png")

if __name__ == "__main__":
    main()