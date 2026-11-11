class Settings():
    """Клас для хранения всех настроек игры AlineInvasion"""

    def __init__(self):
        """Инициализирует настройки игры."""

        # Параметр экрана

        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)

        # Насиройки кррабля
        self.ship_speed = 1.5

        # Параметры снаряда
        self.bullet_speed = 1
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3

