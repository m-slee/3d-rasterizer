from main import *


def draw_line():
    # tests line drawing by drawing lines with slopes covering all cases
    rasterizer = Rasterizer(100, 100, enable_depth_test=False)

    # test 1
    rasterizer.draw_line((0, 0), (100, 50))
    rasterizer.draw_line((100, 50), (0, 0))

    # test 2
    rasterizer.draw_line((0, 50), (100, 0))
    rasterizer.draw_line((100, 0), (0, 50))

    # test 3
    rasterizer.draw_line((0, 50), (100, 50))
    rasterizer.draw_line((100, 50), (0, 50))

    # test 4
    rasterizer.draw_line((0, 0), (50, 100))
    rasterizer.draw_line((50, 100), (0, 0))

    # test 5
    rasterizer.draw_line((0, 100), (50, 0))
    rasterizer.draw_line((50, 0), (0, 100))

    # test 6
    rasterizer.draw_line((50, 0), (50, 100))
    rasterizer.draw_line((50, 100), (50, 0))

    rasterizer.save("render.png")

def draw_triangle():
    rasterizer = Rasterizer(200, 200, enable_depth_test=False)
    triangle_vertices = [
        Vertex2D(10, 10, color=Color(1,0,0)),
        Vertex2D(10, 190, color=Color(0,1,0)),
        Vertex2D(190, 10, color=Color(0,0,1))
    ]

    rasterizer.draw_triangle(triangle_vertices)

    rasterizer.save("render.png")

def draw_wireframe_cube():
    camera = Camera(
        Vector3(0,0,10),
        Vector3(0,0,-1),
        Vector3(0,1,0)
    )

    # l,r,b,t,n,f
    view_volume = ViewVolume(-1,1,-1,1,-1,-2)

    renderer = Renderer(800, 800, view_volume, camera, enable_depth_test=False)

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
    y_rotation = YAxisRotation(math.pi / 3)
    translation = Translation(Vector3(1,0,-5))

    renderer.render_wireframe([default_cube], [y_rotation, translation, scale])
    renderer.save("render.png")

def draw_rasterized_cubes():
    camera = Camera(
        Vector3(1,1,8),
        Vector3(0,0,1),
        Vector3(0,1,0)
    )

    # l,r,b,t,n,f
    view_volume = ViewVolume(-1,1,-1,1,-1,-2)

    light_source = LightSource(
        Vector4(-10,350,-10,0),
        Color(1,1,1)
    )

    renderer = PhongLightingRenderer(500, 500, view_volume, camera, light_source=light_source)

    xStart = -1
    xEnd = 1
    yStart = -1
    yEnd = 1
    zStart = -1
    zEnd = 1

    # default unit cube
    cube_0 = Cube([
        Vector4(xStart, yStart, zEnd, 1, color=Color(1,0,0)),
        Vector4(xEnd, yStart, zEnd, 1, color=Color(1,0,0)),
        Vector4(xStart, yStart, zStart, 1, color=Color(1,0,0)),
        Vector4(xEnd, yStart, zStart, 1, color=Color(1,0,0)),
        Vector4(xStart, yEnd, zEnd, 1, color=Color(1,0,0)),
        Vector4(xEnd, yEnd, zEnd, 1, color=Color(1,0,0)),
        Vector4(xStart, yEnd, zStart, 1, color=Color(1,0,0)),
        Vector4(xEnd, yEnd, zStart, 1, color=Color(1,0,0)),
    ])

    transformations_0 = [
        Scale(4,4,4),
        YAxisRotation(math.pi / 4),
        Translation(Vector3(-3, 0, -10))
    ]

    cube_1 = cube_0.clone()
    cube_1.set_color(Color(0,1,0))

    transformations_1 = [
        Scale(4,10,4),
        YAxisRotation(math.pi / 4),
        Translation(Vector3(3,0,-11))
    ]

    cube_2 = cube_0.clone()
    cube_2.set_color(Color(0,0,1))

    transformations_2 = [
        YAxisRotation(math.pi / 12),
        Scale(12,25,5),
        Translation(Vector3(25,5,-28))
    ]

    renderer.render([cube_0, cube_1], [transformations_0, transformations_1])
    renderer.save("render.png")

def draw_single_cube():
    camera = Camera(
        Vector3(1,1,8),
        Vector3(0,0,1),
        Vector3(0,1,0)
    )

    # l,r,b,t,n,f
    view_volume = ViewVolume(-1,1,-1,1,-1,-2)

    light_source = LightSource(
        Vector4(-18,350,-5,0),
        Color(1,1,1)
    )

    renderer = PhongLightingRenderer(500, 500, view_volume, camera, light_source=light_source, bg="black")

    xStart = -1
    xEnd = 1
    yStart = -1
    yEnd = 1
    zStart = -1
    zEnd = 1

    # default unit cube
    cube_0 = Cube([
        Vector4(xStart, yStart, zEnd, 1, color=Color(1,0,0)),
        Vector4(xEnd, yStart, zEnd, 1, color=Color(1,0,0)),
        Vector4(xStart, yStart, zStart, 1, color=Color(1,0,0)),
        Vector4(xEnd, yStart, zStart, 1, color=Color(1,0,0)),
        Vector4(xStart, yEnd, zEnd, 1, color=Color(1,0,0)),
        Vector4(xEnd, yEnd, zEnd, 1, color=Color(1,0,0)),
        Vector4(xStart, yEnd, zStart, 1, color=Color(1,0,0)),
        Vector4(xEnd, yEnd, zStart, 1, color=Color(1,0,0)),
    ])

    transformations_0 = [
        Scale(5,5,5),
        YAxisRotation(math.pi / 3),
        Translation(Vector3(0, 0, -10))
    ]

    cube_0.set_color(Color(0.7,0.7,0.7))

    renderer.render([cube_0], [transformations_0])
    renderer.save("render.png")

def test_obj_loader():
    obj_reader = OBJReader()
    mesh = obj_reader.load_mesh("models/utah_teapot.obj")
    print(len(mesh["vertices"]))
    print(len(mesh["faces"]))
    print(mesh["faces"][0])

def draw_loaded_model():

    camera = Camera(
        Vector3(0,0,2),
        Vector3(0,0,1),
        Vector3(0,1,0)
    )

    # l,r,b,t,n,f
    view_volume = ViewVolume(-1,1,-1,1,-1,-2)

    light_source = LightSource(
        Vector4(0,150,-90,0),
        Color(1,1,1)
    )

    renderer = PhongLightingRenderer(1000, 1000, view_volume, camera, light_source=light_source, bg="black")

    # utah_teapot = LoadedModel("models/utah_teapot.obj")

    # testing with custom obj reader
    utah_teapot = LoadedModel("models/utah_teapot.obj", model_reader=OBJReader())

    transformations_0 = [
        Scale(1,1,1),
        ZAxisRotation(math.pi / 12),
        XAxisRotation(math.pi / 4),
        Translation(Vector3(0, -1, -4))
    ]

    renderer.render([utah_teapot], [transformations_0])
    renderer.save("render.png")


if __name__=="__main__":
    # draw_line()
    # draw_triangle()
    # draw_rasterized_cubes()
    # draw_single_cube()
    # draw_wireframe_cube()
    draw_loaded_model()
    # test_obj_loader()
