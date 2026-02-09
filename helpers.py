import pygame

from constants import font, SUPPLY_RADIUS


def draw_button(surface, rect, text, color, hover_color, mouse_pos, btn_font=None):
    """Draw a rounded button with hover effect."""
    if btn_font is None:
        btn_font = font
    c = hover_color if rect.collidepoint(mouse_pos) else color
    pygame.draw.rect(surface, c, rect, border_radius=8)
    pygame.draw.rect(surface, (255, 255, 255), rect, 2, border_radius=8)
    txt = btn_font.render(text, True, (255, 255, 255))
    txt_rect = txt.get_rect(center=rect.center)
    surface.blit(txt, txt_rect)


def draw_heart(surface, x, y, size):
    """Draw a simple heart shape at (x, y) with the given size."""
    half = size // 2
    pygame.draw.circle(surface, (255, 0, 0), (x - half // 2, y), half // 2)
    pygame.draw.circle(surface, (255, 0, 0), (x + half // 2, y), half // 2)
    pygame.draw.polygon(surface, (255, 0, 0), [
        (x - half, y),
        (x + half, y),
        (x, y + half),
    ])


def draw_supply_pack(surface, cx, cy):
    """Draw a supply pack: white circle with a green cross inside."""
    pygame.draw.circle(surface, (255, 255, 255), (cx, cy), SUPPLY_RADIUS, 2)
    cross_half = 6
    cross_thick = 3
    pygame.draw.rect(surface, (0, 200, 0),
                     (cx - cross_thick // 2, cy - cross_half, cross_thick, cross_half * 2))
    pygame.draw.rect(surface, (0, 200, 0),
                     (cx - cross_half, cy - cross_thick // 2, cross_half * 2, cross_thick))
