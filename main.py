"""Главный модуль."""

import arcade

import config


class Sprite(arcade.Sprite):
    """Спрайт."""

    def __init__(self) -> None:
        """Инициализирует спрайт."""
        super().__init__()
        self.texture = arcade.load_texture(config.IMG_DIR / "test.png")
        self.center_x = 500
        self.center_y = 500


class GameView(arcade.View):
    """Представление игры."""

    def __init__(self) -> None:
        """Инициализирует представление."""
        super().__init__()
        self.sprites = arcade.SpriteList()
        sprite = Sprite()
        self.sprites.append(sprite)

    def on_draw(self) -> None:
        """Отрисовывает спрайты в окне."""
        self.sprites.draw()

    def on_key_press(self, symbol: int, _: int) -> None:
        """Реакция на нажатия клавиш."""
        if symbol == arcade.key.ESCAPE:
            arcade.exit()


window = arcade.Window(fullscreen=True)
view = GameView()
window.show_view(view)
arcade.run()
