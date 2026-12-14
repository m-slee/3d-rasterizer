from main import *

# img = Raster(200, 200)
# img.set_pixel(100, 100, (0,0,255))
# img.save("render.png")
# rasterizer = Rasterizer(200, 200)

# test 1
# rasterizer.draw_line((0, 0), (100, 50))
# rasterizer.draw_line((100, 50), (0, 0))

# test 2
# rasterizer.draw_line((0, 50), (100, 0))
# rasterizer.draw_line((100, 0), (0, 50))

# test 3
# rasterizer.draw_line((0, 50), (100, 50))
# rasterizer.draw_line((100, 50), (0, 50))

# test 4
# rasterizer.draw_line((0, 0), (50, 100))
# rasterizer.draw_line((50, 100), (0, 0))

# test 5
# rasterizer.draw_line((0, 100), (50, 0))
# rasterizer.draw_line((50, 0), (0, 100))

# test 6
# rasterizer.draw_line((50, 0), (50, 100))
# rasterizer.draw_line((50, 100), (50, 0))

# triangle_vertices = [
#     Vertex2D(10, 10, [Color(255,0,0)]),
#     Vertex2D(10, 190, [Color(0,255,0)]),
#     Vertex2D(190, 10, [Color(0,0,255)])
# ]

# rasterizer.draw_triangle(triangle_vertices)

# camera = Camera(
#     Vector3(0,0,-10),
#     Vector3(0,0,-1),
#     Vector3(0,1,0)
# )

# view_volume = ViewVolume(-10, 10, -10, 10, 10, 0, -10)

# # draw another tri
# triangle_vertices = [
#     Vertex2D(10, 190, [Color(255,0,0)]),
#     Vertex2D(190, 190, [Color(0,255,0)]),
#     Vertex2D(190, 10, [Color(0,0,255)])
# ]

# rasterizer.draw_triangle(triangle_vertices)

# rasterizer.save("render.png")

def draw_triangle():
    rasterizer = Rasterizer(200, 200)
    triangle_vertices = [
        Vertex2D(10, 10, color=Color(255,0,0)),
        Vertex2D(10, 190, color=Color(0,255,0)),
        Vertex2D(190, 10, color=Color(0,0,255))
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

    renderer = Renderer(800, 800, view_volume, camera)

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
    z_rotation = ZAxisRotation(math.pi / 2)
    y_rotation = YAxisRotation(math.pi / 3)
    translation = Translation(Vector3(1,0,-5))

    renderer.render_wireframe([default_cube], [y_rotation, translation, scale])
    renderer.save("render.png")

def draw_rasterized_cube():
    camera = Camera(
        Vector3(0,0,10),
        Vector3(0,0,-1),
        Vector3(0,1,0)
    )

    # l,r,b,t,n,f
    view_volume = ViewVolume(-1,1,-1,1,-1,-2)

    light_source = LightSource(
        Vector4(-1,-5,-3,0),
        Color(1,1,1)
    )

    renderer = PhongLightingRenderer(500, 500, view_volume, camera, light_source=light_source)

    # view volume faces -z so objects must be in -z?
    xStart = -1
    xEnd = 1
    yStart = -1
    yEnd = 1
    zStart = -1
    zEnd = 1

    default_cube = Cube([
        Vector4(xStart, yStart, zEnd, 1, color=Color(1,0,0)),
        Vector4(xEnd, yStart, zEnd, 1, color=Color(1,0,0)),
        Vector4(xStart, yStart, zStart, 1, color=Color(1,0,0)),
        Vector4(xEnd, yStart, zStart, 1, color=Color(1,0,0)),
        Vector4(xStart, yEnd, zEnd, 1, color=Color(1,0,0)),
        Vector4(xEnd, yEnd, zEnd, 1, color=Color(1,0,0)),
        Vector4(xStart, yEnd, zStart, 1, color=Color(1,0,0)),
        Vector4(xEnd, yEnd, zStart, 1, color=Color(1,0,0)),
    ])

    rotation = YAxisRotation(math.pi / 3)
    scale = Scale(8,12,3)
    translation = Translation(Vector3(0,0,-3))

    ##### will want to add ability to give each object in scene its own transformations/apply only to it
    renderer.render([default_cube], [[rotation, translation, scale]])
    renderer.save("render.png")

if __name__=="__main__":
    # draw_triangle()
    draw_rasterized_cube()
    # draw_wireframe_cube()
