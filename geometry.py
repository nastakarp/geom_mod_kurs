import trimesh
import numpy as np
import trimesh.transformations as tf
import vedo

# Начальные параметры
default_params = {'cuboid_x': 2, 'cuboid_y': 2, 'cuboid_z': 2,
                  'cyl_r': 1, 'cyl_h': 3}

# Углы вращения
rotation_cuboid = {'x': 0.0, 'y': 0.0, 'z': 0.0}
rotation_cyl = {'x': 0.0, 'y': 0.0, 'z': 0.0}

# Смещения объектов
translation_cuboid = {'x': 0.0, 'y': 0.0, 'z': 0.0}
translation_cyl = {'x': 0.0, 'y': 0.0, 'z': 0.0}

# Цвета объектов (RGB от 0 до 1)
colors = {
    'cuboid': [0.0, 0.4, 1.0],  # Синий
    'cylinder': [0.0, 0.8, 0.2],  # Зеленый
    'intersection': [1.0, 0.0, 0.0],  # Красный
    'wireframe': [1.0, 1.0, 0.0]  # Желтый
}

# Настройки отображения
display_settings = {
    'show_wireframe': True  # Показывать линии пересечения
}

params = default_params.copy()


def create_trimesh():
    cuboid_tm = trimesh.creation.box(extents=[params['cuboid_x'], params['cuboid_y'], params['cuboid_z']])
    cyl_tm = trimesh.creation.cylinder(radius=params['cyl_r'], height=params['cyl_h'], sections=64)

    # Ротация куба
    R_cube = tf.euler_matrix(np.deg2rad(rotation_cuboid['x']),
                             np.deg2rad(rotation_cuboid['y']),
                             np.deg2rad(rotation_cuboid['z']))
    cuboid_tm.apply_transform(R_cube)

    # Смещение куба
    T_cube = tf.translation_matrix([translation_cuboid['x'], translation_cuboid['y'], translation_cuboid['z']])
    cuboid_tm.apply_transform(T_cube)

    # Ротация цилиндра
    R_cyl = tf.euler_matrix(np.deg2rad(rotation_cyl['x']),
                            np.deg2rad(rotation_cyl['y']),
                            np.deg2rad(rotation_cyl['z']))
    cyl_tm.apply_transform(R_cyl)

    # Смещение цилиндра
    T_cyl = tf.translation_matrix([translation_cyl['x'], translation_cyl['y'], translation_cyl['z']])
    cyl_tm.apply_transform(T_cyl)

    return cuboid_tm, cyl_tm


def create_meshes(cuboid_tm, cyl_tm):
    try:
        inter_tm = cuboid_tm.intersection(cyl_tm)
        if inter_tm.is_empty or len(inter_tm.vertices) == 0:
            # Создаем пустой меш для случая отсутствия пересечения
            inter_mesh = vedo.Mesh([np.array([[0, 0, 0]]), np.array([])]).alpha(0.5)
        else:
            inter_mesh = vedo.Mesh([inter_tm.vertices, inter_tm.faces]).alpha(0.5)
    except Exception as e:
        print(f"Ошибка при создании меша пересечения: {e}")
        inter_mesh = vedo.Mesh([np.array([[0, 0, 0]]), np.array([])]).alpha(0.5)

    # Применяем цвета из настроек
    c_mesh = vedo.Mesh([cuboid_tm.vertices, cuboid_tm.faces]).color(colors['cuboid']).alpha(0.3)
    cy_mesh = vedo.Mesh([cyl_tm.vertices, cyl_tm.faces]).color(colors['cylinder']).alpha(0.3)
    inter_mesh = inter_mesh.color(colors['intersection'])

    return c_mesh, cy_mesh, inter_mesh


def intersection_info(cuboid_tm, cyl_tm):
    try:
        inter_tm = cuboid_tm.intersection(cyl_tm)
        if inter_tm.is_empty:
            return "Пересечение отсутствует"
        vol = inter_tm.volume
        area = inter_tm.area
        bounds = inter_tm.bounds
        text = f"Параметры пересечения:\nОбъём: {vol:.3f}\nПлощадь поверхности: {area:.3f}\nГабариты:\n{bounds}"
        return text
    except Exception as e:
        print(f"Ошибка вычисления пересечения: {e}")
        return "Ошибка вычисления пересечения"