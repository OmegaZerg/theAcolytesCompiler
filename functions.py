import pygame

def draw_text(surface, text, font, color, rect, line_spacing=2):
    words = text.split(' ')
    lines = []
    current_line = ""

    for word in words:
        test_line = current_line + word + " "
        if font.size(test_line)[0] <= rect.width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word + " "
    lines.append(current_line)  # Add the last line

    y = rect.top
    for line in lines:
        if y + font.size(line)[1] > rect.bottom:
            break  # Stop if text exceeds the rect height
        text_surface = font.render(line, True, color)
        surface.blit(text_surface, (rect.left, y))
        y += font.size(line)[1] + line_spacing
