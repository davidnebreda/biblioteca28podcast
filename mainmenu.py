class mainmenu:
    def __init__(self):
        self.menu_options = [
            {"id": 1, "name": "Inicio", "url": "/"},
            {"id": 2, "name": "Programas", "url": "/shows"},
            {"id": 3, "name": "Podcast", "url": "/about_podcast"},
            {"id": 4, "name": "Contacto", "url": "/contact"},
            {"id": 5, "name": "Social", "url": "/social"},
        ]
        
    def get_main_menu(self):
        options = self.menu_options
        return options