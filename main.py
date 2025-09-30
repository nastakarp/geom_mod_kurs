from ui_manager import UIManager
from renderer import Renderer


def main():
    # Создаем рендерер
    renderer = Renderer()

    # Создаем и запускаем UI
    ui = UIManager(renderer)
    ui.run()


if __name__ == "__main__":
    main()