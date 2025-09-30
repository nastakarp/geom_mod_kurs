import tkinter as tk
from tkinter import ttk
import tkinter.font as tkFont
from geometry import params, default_params, rotation_cuboid, rotation_cyl, translation_cuboid, translation_cyl, colors, \
    display_settings


class UIManager:
    def __init__(self, renderer):
        self.renderer = renderer
        self.sliders = {}
        self.color_buttons = {}
        self.setup_ui()

    def setup_ui(self):
        # Основное окно
        self.root = tk.Tk()
        self.root.title("3D Geometry Visualizer - Dark Mode")
        self.root.geometry("525x1000+1002+0")
        self.root.configure(bg='#1a1a1a')
        self.root.resizable(True, True)

        # Установка современного шрифта
        self.default_font = tkFont.Font(family="Segoe UI", size=9)
        self.title_font = tkFont.Font(family="Segoe UI", size=11, weight="bold")
        self.header_font = tkFont.Font(family="Segoe UI", size=10, weight="bold")

        # Цветовая схема
        self.colors = {
            'bg': '#1a1a1a',
            'card_bg': '#2d2d2d',
            'header_bg': '#ffd700',
            'header_fg': '#1a1a1a',
            'text': '#ffffff',
            'accent': '#ffd700',
            'accent_dark': '#b39700',
            'slider_trough': '#404040',
            'slider_active': '#ffd700',
            'success': '#00ff00',
            'warning': '#ff6b00',
            'error': '#ff4444'
        }

        # Палитра цветов для выбора
        self.color_palette = [
            ['#FF4444', '#FF6B6B', '#FF9999'],  # Красные
            ['#44FF44', '#6BFF6B', '#99FF99'],  # Зеленые
            ['#4444FF', '#6B6BFF', '#9999FF'],  # Синие
            ['#FFFF44', '#FFFF6B', '#FFFF99'],  # Желтые
            ['#FF44FF', '#FF6BFF', '#FF99FF'],  # Пурпурные
            ['#44FFFF', '#6BFFFF', '#99FFFF'],  # Голубые
            ['#FFFFFF', '#CCCCCC', '#999999'],  # Белые/серые
            ['#FFA544', '#FFB66B', '#FFC899'],  # Оранжевые
            ['#A544FF', '#B66BFF', '#C899FF'],  # Фиолетовые
            ['#44FFA5', '#6BFFB6', '#99FFC8']  # Бирюзовые
        ]

        self.create_widgets()

    def create_rounded_frame(self, parent, radius=15, **kwargs):
        """Создает фрейм с закругленными углами"""
        kwargs.pop('bg', None)
        frame = tk.Frame(parent, bg=self.colors['bg'], **kwargs)
        return frame

    def create_card(self, parent, **kwargs):
        """Создает карточку с закругленными углами"""
        kwargs.pop('bg', None)
        card = tk.Frame(parent, bg=self.colors['card_bg'], relief='flat',
                        bd=0, highlightthickness=0, **kwargs)
        return card

    def create_header(self, parent, text):
        """Создает заголовок секции"""
        header = tk.Label(parent, text=text, font=self.header_font,
                          bg=self.colors['header_bg'], fg=self.colors['header_fg'],
                          padx=20, pady=12, relief='flat')
        return header

    def create_widgets(self):
        # Основной контейнер с прокруткой
        self.main_container = self.create_rounded_frame(self.root)
        self.main_container.pack(fill='both', expand=True, padx=15, pady=15)

        # Canvas для прокрутки
        self.canvas = tk.Canvas(self.main_container, bg=self.colors['bg'],
                                highlightthickness=0, bd=0)
        self.scrollbar = ttk.Scrollbar(self.main_container, orient="vertical",
                                       command=self.canvas.yview)
        self.scrollable_frame = self.create_rounded_frame(self.canvas)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        # Привязка колеса мыши к прокрутке
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)

        # Создание интерфейса
        self.create_intersection_section()
        self.create_dimensions_section()
        self.create_rotation_section()
        self.create_translation_section()
        self.create_colors_section()
        self.create_display_section()  # Новая секция отображения
        self.create_control_section()

        # Обновление информации при запуске
        self.update_intersection_info()

    def _on_mousewheel(self, event):
        """Обработка прокрутки колесом мыши"""
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def create_intersection_section(self):
        """Секция информации о пересечении"""
        section = self.create_card(self.scrollable_frame)
        section.pack(fill='x', padx=5, pady=(0, 15))

        header = self.create_header(section, "📊 ИНФОРМАЦИЯ О ПЕРЕСЕЧЕНИИ")
        header.pack(fill='x')

        content_frame = tk.Frame(section, bg=self.colors['card_bg'])
        content_frame.pack(fill='x', padx=15, pady=15)

        self.intersection_label = tk.Label(content_frame, text="", justify="left", anchor="w",
                                           bg=self.colors['card_bg'], fg=self.colors['text'],
                                           font=self.default_font, wraplength=550,
                                           padx=15, pady=15)
        self.intersection_label.pack(fill='x')

    def create_dimensions_section(self):
        """Секция размеров объектов"""
        section = self.create_card(self.scrollable_frame)
        section.pack(fill='x', padx=5, pady=(0, 15))

        header = self.create_header(section, "📏 РАЗМЕРЫ ОБЪЕКТОВ")
        header.pack(fill='x')

        content_frame = tk.Frame(section, bg=self.colors['card_bg'])
        content_frame.pack(fill='x', padx=15, pady=15)

        # Создаем две колонки
        left_frame = tk.Frame(content_frame, bg=self.colors['card_bg'])
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))

        right_frame = tk.Frame(content_frame, bg=self.colors['card_bg'])
        right_frame.pack(side='right', fill='both', expand=True, padx=(10, 0))

        # Куб
        self.create_dimension_sliders(left_frame, "🔷 КУБ", "cuboid", [
            ("Длина X", "x", 0.5, 5),
            ("Ширина Y", "y", 0.5, 5),
            ("Высота Z", "z", 0.5, 5)
        ])

        # Цилиндр
        self.create_dimension_sliders(right_frame, "🔴 ЦИЛИНДР", "cyl", [
            ("Радиус", "r", 0.1, 3),
            ("Высота", "h", 0.5, 5)
        ])

    def create_dimension_sliders(self, parent, title, prefix, parameters):
        """Создает слайдеры размеров"""
        # Заголовок
        tk.Label(parent, text=title, font=self.header_font,
                 bg=self.colors['card_bg'], fg=self.colors['accent'],
                 pady=5).pack(fill='x')

        for label, axis, from_val, to_val in parameters:
            param_name = f"{prefix}_{axis}"
            self.create_slider(parent, label, param_name, from_val, to_val, 0.1)

    def create_rotation_section(self):
        """Секция вращения объектов"""
        section = self.create_card(self.scrollable_frame)
        section.pack(fill='x', padx=5, pady=(0, 15))

        header = self.create_header(section, "🔄 ВРАЩЕНИЕ ОБЪЕКТОВ")
        header.pack(fill='x')

        content_frame = tk.Frame(section, bg=self.colors['card_bg'])
        content_frame.pack(fill='x', padx=15, pady=15)

        # Две колонки
        left_frame = tk.Frame(content_frame, bg=self.colors['card_bg'])
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))

        right_frame = tk.Frame(content_frame, bg=self.colors['card_bg'])
        right_frame.pack(side='right', fill='both', expand=True, padx=(10, 0))

        # Вращение куба
        self.create_rotation_sliders(left_frame, "🔷 ВРАЩЕНИЕ КУБА", rotation_cuboid)

        # Вращение цилиндра
        self.create_rotation_sliders(right_frame, "🔴 ВРАЩЕНИЕ ЦИЛИНДРА", rotation_cyl)

    def create_rotation_sliders(self, parent, title, rotation_obj):
        """Создает слайдеры вращения"""
        tk.Label(parent, text=title, font=self.header_font,
                 bg=self.colors['card_bg'], fg=self.colors['accent'],
                 pady=5).pack(fill='x')

        for axis in ['x', 'y', 'z']:
            self.create_rotation_slider(parent, axis.upper(), axis, rotation_obj)

    def create_translation_section(self):
        """Секция смещения объектов"""
        section = self.create_card(self.scrollable_frame)
        section.pack(fill='x', padx=5, pady=(0, 15))

        header = self.create_header(section, "📍 СМЕЩЕНИЕ ОБЪЕКТОВ")
        header.pack(fill='x')

        content_frame = tk.Frame(section, bg=self.colors['card_bg'])
        content_frame.pack(fill='x', padx=15, pady=15)

        # Две колонки
        left_frame = tk.Frame(content_frame, bg=self.colors['card_bg'])
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))

        right_frame = tk.Frame(content_frame, bg=self.colors['card_bg'])
        right_frame.pack(side='right', fill='both', expand=True, padx=(10, 0))

        # Смещение куба
        self.create_translation_sliders(left_frame, "🔷 СМЕЩЕНИЕ КУБА", translation_cuboid)

        # Смещение цилиндра
        self.create_translation_sliders(right_frame, "🔴 СМЕЩЕНИЕ ЦИЛИНДРА", translation_cyl)

    def create_translation_sliders(self, parent, title, translation_obj):
        """Создает слайдеры смещения"""
        tk.Label(parent, text=title, font=self.header_font,
                 bg=self.colors['card_bg'], fg=self.colors['accent'],
                 pady=5).pack(fill='x')

        for axis in ['x', 'y', 'z']:
            self.create_translation_slider(parent, axis.upper(), axis, translation_obj)

    def create_colors_section(self):
        """Секция настройки цветов"""
        section = self.create_card(self.scrollable_frame)
        section.pack(fill='x', padx=5, pady=(0, 15))

        header = self.create_header(section, "🎨 НАСТРОЙКА ЦВЕТОВ")
        header.pack(fill='x')

        content_frame = tk.Frame(section, bg=self.colors['card_bg'])
        content_frame.pack(fill='x', padx=15, pady=15)

        # Создаем цветовые палитры для каждого объекта
        self.create_color_palette(content_frame, "🔷 ЦВЕТ КУБА", "cuboid")
        self.create_color_palette(content_frame, "🔴 ЦВЕТ ЦИЛИНДРА", "cylinder")
        self.create_color_palette(content_frame, "❤️ ЦВЕТ ПЕРЕСЕЧЕНИЯ", "intersection")
        self.create_color_palette(content_frame, "💛 ЦВЕТ КОНТУРА", "wireframe")

    def create_color_palette(self, parent, title, color_key):
        """Создает палитру цветов для выбора"""
        frame = tk.Frame(parent, bg=self.colors['card_bg'])
        frame.pack(fill='x', pady=8)

        # Заголовок и текущий цвет
        top_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        top_frame.pack(fill='x', pady=(0, 8))

        tk.Label(top_frame, text=title, font=self.header_font,
                 bg=self.colors['card_bg'], fg=self.colors['accent']).pack(side='left')

        # Индикатор текущего цвета
        current_color = self.rgb_to_hex(colors[color_key])
        color_indicator = tk.Label(top_frame, text="     ", bg=current_color,
                                   relief='solid', bd=1, width=4)
        color_indicator.pack(side='right', padx=(10, 0))

        # Палитра цветов
        palette_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        palette_frame.pack(fill='x')

        for row in self.color_palette:
            row_frame = tk.Frame(palette_frame, bg=self.colors['card_bg'])
            row_frame.pack(fill='x', pady=2)

            for color_hex in row:
                btn = tk.Button(row_frame, text="", bg=color_hex, width=3, height=1,
                                relief='raised', bd=1, cursor='hand2',
                                command=lambda c=color_hex, k=color_key, ci=color_indicator:
                                self.set_color(c, k, ci))
                btn.pack(side='left', padx=1)

        # Сохраняем индикатор для обновления
        if color_key not in self.color_buttons:
            self.color_buttons[color_key] = color_indicator

    def create_display_section(self):
        """Секция настроек отображения"""
        section = self.create_card(self.scrollable_frame)
        section.pack(fill='x', padx=5, pady=(0, 15))

        header = self.create_header(section, "👁️ НАСТРОЙКИ ОТОБРАЖЕНИЯ")
        header.pack(fill='x')

        content_frame = tk.Frame(section, bg=self.colors['card_bg'])
        content_frame.pack(fill='x', padx=15, pady=15)

        # Галочка для линий пересечения
        wireframe_var = tk.BooleanVar(value=display_settings['show_wireframe'])

        def toggle_wireframe():
            display_settings['show_wireframe'] = wireframe_var.get()
            self.update_intersection_info()

        wireframe_cb = tk.Checkbutton(content_frame, text="Показывать контур пересечения",
                                      variable=wireframe_var, command=toggle_wireframe,
                                      font=self.default_font, bg=self.colors['card_bg'],
                                      fg=self.colors['text'], selectcolor=self.colors['accent'],
                                      activebackground=self.colors['card_bg'],
                                      activeforeground=self.colors['text'])
        wireframe_cb.pack(anchor='w', pady=5)

    def create_control_section(self):
        """Секция управления"""
        section = self.create_card(self.scrollable_frame)
        section.pack(fill='x', padx=5, pady=(0, 15))

        header = self.create_header(section, "⚙️ УПРАВЛЕНИЕ")
        header.pack(fill='x')

        content_frame = tk.Frame(section, bg=self.colors['card_bg'])
        content_frame.pack(fill='x', padx=15, pady=15)

        # Кнопки
        self.create_modern_button(content_frame, "🔄 СБРОС ВСЕХ ПАРАМЕТРОВ",
                                  self.reset_all, self.colors['warning']).pack(fill='x', pady=5)

        self.create_modern_button(content_frame, "🎨 СБРОС ЦВЕТОВ",
                                  self.reset_colors, self.colors['accent']).pack(fill='x', pady=5)

        self.create_modern_button(content_frame, "ℹ️ ИНФОРМАЦИЯ О ПРОГРАММЕ",
                                  self.show_info, self.colors['accent']).pack(fill='x', pady=5)

        self.create_modern_button(content_frame, "🎮 УПРАВЛЕНИЕ КАМЕРОЙ",
                                  self.show_camera_help, self.colors['success']).pack(fill='x', pady=5)

    def create_modern_button(self, parent, text, command, color):
        """Создает современную кнопку"""
        btn = tk.Button(parent, text=text, command=command,
                        font=self.header_font, bg=color, fg=self.colors['header_fg'],
                        relief='flat', bd=0, padx=20, pady=15, cursor='hand2',
                        activebackground=self.colors['accent_dark'],
                        activeforeground=self.colors['header_fg'])
        return btn

    def rgb_to_hex(self, rgb):
        """Конвертирует RGB [0-1] в HEX"""
        r, g, b = [int(x * 255) for x in rgb]
        return f"#{r:02x}{g:02x}{b:02x}"

    def hex_to_rgb(self, hex_color):
        """Конвертирует HEX в RGB [0-1]"""
        hex_color = hex_color.lstrip('#')
        r = int(hex_color[0:2], 16) / 255.0
        g = int(hex_color[2:4], 16) / 255.0
        b = int(hex_color[4:6], 16) / 255.0
        return [r, g, b]

    def set_color(self, hex_color, color_key, color_indicator):
        """Устанавливает цвет для объекта"""
        colors[color_key] = self.hex_to_rgb(hex_color)
        color_indicator.config(bg=hex_color)
        self.update_intersection_info()

    def create_slider(self, parent, label, param, from_val, to_val, resolution):
        """Создает слайдер параметра"""
        frame = tk.Frame(parent, bg=self.colors['card_bg'])
        frame.pack(fill='x', pady=8)

        # Метка и значение
        top_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        top_frame.pack(fill='x')

        tk.Label(top_frame, text=label, font=self.default_font,
                 bg=self.colors['card_bg'], fg=self.colors['text']).pack(side='left')

        value_var = tk.StringVar(value=f"{params[param]:.2f}")
        value_label = tk.Label(top_frame, textvariable=value_var, font=self.default_font,
                               bg=self.colors['card_bg'], fg=self.colors['accent'])
        value_label.pack(side='right')

        # Слайдер
        def update_value(val):
            params[param] = float(val)
            value_var.set(f"{float(val):.2f}")
            self.update_intersection_info()

        slider = tk.Scale(frame, from_=from_val, to=to_val, orient='horizontal',
                          resolution=resolution, command=update_value,
                          showvalue=False, length=200,
                          bg=self.colors['card_bg'], fg=self.colors['text'],
                          troughcolor=self.colors['slider_trough'],
                          highlightbackground=self.colors['card_bg'],
                          sliderrelief='flat')
        slider.set(params[param])
        slider.pack(fill='x')

        self.sliders[param] = slider

    def create_rotation_slider(self, parent, label, axis, rotation_obj):
        """Создает слайдер вращения"""
        frame = tk.Frame(parent, bg=self.colors['card_bg'])
        frame.pack(fill='x', pady=6)

        top_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        top_frame.pack(fill='x')

        tk.Label(top_frame, text=f"{label} ось:", font=self.default_font,
                 bg=self.colors['card_bg'], fg=self.colors['text']).pack(side='left')

        value_var = tk.StringVar(value="0°")
        value_label = tk.Label(top_frame, textvariable=value_var, font=self.default_font,
                               bg=self.colors['card_bg'], fg=self.colors['accent'])
        value_label.pack(side='right')

        def update_rotation(val):
            rotation_obj[axis] = float(val)
            value_var.set(f"{float(val):.0f}°")
            self.update_intersection_info()

        slider = tk.Scale(frame, from_=0, to=360, orient='horizontal', resolution=1,
                          command=update_rotation, showvalue=False, length=150,
                          bg=self.colors['card_bg'], fg=self.colors['text'],
                          troughcolor=self.colors['slider_trough'],
                          highlightbackground=self.colors['card_bg'])
        slider.set(0)
        slider.pack(fill='x')

    def create_translation_slider(self, parent, label, axis, translation_obj):
        """Создает слайдер смещения"""
        frame = tk.Frame(parent, bg=self.colors['card_bg'])
        frame.pack(fill='x', pady=6)

        top_frame = tk.Frame(frame, bg=self.colors['card_bg'])
        top_frame.pack(fill='x')

        tk.Label(top_frame, text=f"{label} ось:", font=self.default_font,
                 bg=self.colors['card_bg'], fg=self.colors['text']).pack(side='left')

        value_var = tk.StringVar(value="0.0")
        value_label = tk.Label(top_frame, textvariable=value_var, font=self.default_font,
                               bg=self.colors['card_bg'], fg=self.colors['accent'])
        value_label.pack(side='right')

        def update_translation(val):
            translation_obj[axis] = float(val)
            value_var.set(f"{float(val):.1f}")
            self.update_intersection_info()

        slider = tk.Scale(frame, from_=-3, to=3, orient='horizontal', resolution=0.1,
                          command=update_translation, showvalue=False, length=150,
                          bg=self.colors['card_bg'], fg=self.colors['text'],
                          troughcolor=self.colors['slider_trough'],
                          highlightbackground=self.colors['card_bg'])
        slider.set(0)
        slider.pack(fill='x')

    def update_intersection_info(self):
        """Обновляет информацию о пересечении"""
        info_text = self.renderer.update_mesh()
        self.intersection_label.config(text=info_text)

    def reset_all(self):
        """Сброс всех параметров"""
        # Сброс размеров
        for key, val in default_params.items():
            params[key] = val
            if key in self.sliders:
                self.sliders[key].set(val)

        # Сброс вращения и смещения
        for r in rotation_cuboid:
            rotation_cuboid[r] = 0
        for r in rotation_cyl:
            rotation_cyl[r] = 0
        for t in translation_cuboid:
            translation_cuboid[t] = 0
        for t in translation_cyl:
            translation_cyl[t] = 0

        # Сброс настроек отображения
        display_settings['show_wireframe'] = True

        self.update_intersection_info()
        self.renderer.reset_camera()

    def reset_colors(self):
        """Сброс цветов к значениям по умолчанию"""
        default_colors = {
            'cuboid': [0.0, 0.4, 1.0],  # Синий
            'cylinder': [0.0, 0.8, 0.2],  # Зеленый
            'intersection': [1.0, 0.0, 0.0],  # Красный
            'wireframe': [1.0, 1.0, 0.0]  # Желтый
        }

        for color_key, color_value in default_colors.items():
            colors[color_key] = color_value.copy()
            if color_key in self.color_buttons:
                hex_color = self.rgb_to_hex(color_value)
                self.color_buttons[color_key].config(bg=hex_color)

        self.update_intersection_info()

    def show_info(self):
        """Показывает информацию о программе"""
        info_text = """
🎯 3D Geometry Visualizer - Dark Edition

Возможности программы:
• 📏 Изменение размеров куба и цилиндра
• 🔄 Вращение объектов по осям X, Y, Z  
• 📍 Смещение объектов в пространстве
• 🎨 Выбор цветов из палитры для всех объектов
• 👁️ Включение/отключение контура пересечения
• 🎨 Визуализация пересечения в реальном времени
• 📊 Автоматический расчет параметров пересечения

Управление в 3D-окне:
• ЛКМ + движение - вращение камеры
• ПКМ + движение - панорамирование
• Колесо мыши - zoom
        """

        self.show_dialog("О программе", info_text)

    def show_camera_help(self):
        """Показывает справку по управлению камерой"""
        help_text = """
🎮 Управление камерой в 3D-окне:

Основные действия:
• ЛКМ + движение мыши - вращение камеры вокруг сцены
• ПКМ + движение мыши - панорамирование (сдвиг камеры)
• Колесо мыши - приближение/отдаление

Горячие клавиши:
• R - сброс камеры в начальное положение
• C - центрирование камеры на объектах

Советы:
• Используйте кнопку 'Сброс камеры' для возврата к стандартному виду
• При панорамировании камера движется параллельно плоскости экрана
        """

        self.show_dialog("Управление камерой", help_text)

    def show_dialog(self, title, text):
        """Показывает диалоговое окно"""
        dialog = tk.Toplevel(self.root)
        dialog.title(title)
        dialog.geometry("500x400")
        dialog.configure(bg=self.colors['bg'])
        dialog.transient(self.root)
        dialog.grab_set()

        # Центрирование окна
        dialog.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() - dialog.winfo_width()) // 2
        y = self.root.winfo_y() + (self.root.winfo_height() - dialog.winfo_height()) // 2
        dialog.geometry(f"+{x}+{y}")

        # Содержимое
        content_frame = self.create_card(dialog)
        content_frame.pack(fill='both', expand=True, padx=20, pady=20)

        text_widget = tk.Text(content_frame, wrap='word', font=self.default_font,
                              bg=self.colors['card_bg'], fg=self.colors['text'],
                              relief='flat', padx=15, pady=15)
        text_widget.insert('1.0', text.strip())
        text_widget.config(state='disabled')
        text_widget.pack(fill='both', expand=True)

        # Кнопка закрытия
        btn_frame = tk.Frame(content_frame, bg=self.colors['card_bg'])
        btn_frame.pack(fill='x', pady=(10, 0))

        close_btn = self.create_modern_button(btn_frame, "Закрыть", dialog.destroy, self.colors['accent'])
        close_btn.pack()

    def run(self):
        """Запускает приложение"""
        self.root.mainloop()