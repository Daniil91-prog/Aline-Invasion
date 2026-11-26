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
        self.ship_limit = 3

        # Параметры снаряда
        self.bullet_speed = 1
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3

        # Настройки пришельцев
        self.alien_speed = 1.0
        self.fleet_drop_speed = 10
        # fleet_direction = 1 обозачает движение вправо; а -1 - влево.
        self.fleet_direction = 1
        



