TABLE_SIZE = 4
WINDOW_HEIGHT = 1080
WINDOW_WIDTH = 1920
WINDOW_TITLE = "2048 game"
CELL_SIZE = 180
CELL_INDENT = 5
INDENT_X = (WINDOW_WIDTH - CELL_SIZE * TABLE_SIZE - CELL_INDENT * (TABLE_SIZE - 1)) // 2
INDENT_Y = (WINDOW_HEIGHT - CELL_SIZE * TABLE_SIZE - CELL_INDENT * (TABLE_SIZE - 1)) // 2
FONT_SIZE = CELL_SIZE // 4
SOME_CONSTANT_FOR_TEXT_CENTERED_Y_PLACEMENT = 0.48
"""
By yangshun - https://github.com/yangshun/2048-python/
Converted to (r,g,b) tuples from hex strings
"""
TEXT_COLOR_DICT = {
	0:  (205, 193, 180),
    1:  (119, 110, 101),
    2:  (119, 110, 101),
    3:  (249, 246, 242),
    4:  (249, 246, 242),
    5:  (249, 246, 242),
    6:  (249, 246, 242),
    7:  (249, 246, 242),
    8:  (249, 246, 242),
    9:  (249, 246, 242),
    10: (249, 246, 242),
    11: (249, 246, 242),
    12: (119, 110, 101),
    13: (249, 246, 242),
    14: (119, 110, 101),
    15: (119, 110, 101),
    16: (249, 246, 242),
}
CELL_COLOR_DICT = {
	0:  (205, 193, 180),
    1:  (238, 228, 218),
    2:  (237, 224, 200),
    3:  (242, 177, 121),
    4:  (245, 149,  99),
    5:  (246, 124,  95),
    6:  (246,  94,  59),
    7:  (237, 207, 114),
    8:  (237, 204,  97),
    9:  (237, 200,  80),
    10: (237, 197,  63),
    11: (237, 194,  46),
}