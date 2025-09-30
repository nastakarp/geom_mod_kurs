import vedo
from geometry import create_trimesh, create_meshes, intersection_info, colors, display_settings

class Renderer:
    def __init__(self, size=(1000, 880)):
        # Используем темную тему для vedo
        self.plotter = vedo.Plotter(size=size, bg="black", axes=0, interactive=False)
        self.c_mesh = None
        self.cy_mesh = None
        self.inter_mesh = None
        self.update_mesh()

        # Сохраняем начальное положение камеры
        self.initial_camera = (self.plotter.camera.GetPosition(),
                               self.plotter.camera.GetFocalPoint(),
                               self.plotter.camera.GetViewUp())

    def update_mesh(self):
        cuboid_tm, cyl_tm = create_trimesh()
        try:
            self.inter_mesh = create_meshes(cuboid_tm, cyl_tm)[2]
        except:
            self.inter_mesh = vedo.Mesh([[[0, 0, 0]], []]).color('red')
        self.c_mesh, self.cy_mesh, _ = create_meshes(cuboid_tm, cyl_tm)

        # Добавляем контур для фигуры пересечения если включено
        intersection_wireframe = None
        if (display_settings['show_wireframe'] and
            hasattr(self.inter_mesh, 'vertices') and
            len(self.inter_mesh.vertices) > 0 and
            len(self.inter_mesh.cells) > 0):

            intersection_wireframe = self.inter_mesh.clone().wireframe().linewidth(5).color(colors['wireframe']).alpha(1.0)

        self.plotter.clear()
        # Добавляем все меши и контур
        meshes_to_add = [self.c_mesh, self.cy_mesh, self.inter_mesh]
        if intersection_wireframe:
            meshes_to_add.append(intersection_wireframe)

        self.plotter.add(meshes_to_add)
        self.plotter.render()
        return intersection_info(cuboid_tm, cyl_tm)

    def reset_camera(self):
        pos, focal, up = self.initial_camera
        self.plotter.camera.SetPosition(pos)
        self.plotter.camera.SetFocalPoint(focal)
        self.plotter.camera.SetViewUp(up)
        self.plotter.render()