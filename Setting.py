class Settings:
    def __init__(self):
        self.screen_width=1200
        self.screen_height=800
        self.bg_color=(24,30,44)
        self.ship_speed_factor=1.5
        self.bullet_speed_factor = 3
        self.bullet_width = 5
        self.bullet_height = 20
        self.bullet_color = 200, 200, 200
        self.bullets_allowed = 7
        self.alien_speed_factor = .2
        self.fleet_drop_speed = 5
        # fleet_direction of 1 represents right; -1 represents left.
        self.fleet_direction = 1

        self.ship_limit = 3