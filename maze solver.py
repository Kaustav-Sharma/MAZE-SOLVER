import pygame
import random
import collections
import time

# --- Constants for Visualization ---
CELL_SIZE = 20
WALL_COLOR = (20, 20, 40)
PATH_COLOR = (200, 200, 200)
START_COLOR = (0, 255, 0)
END_COLOR = (0, 0, 0) # Black
QUEUE_COLOR = (255, 255, 255) # White, for the current search frontier
PATH_SOLUTION_COLOR = (0, 200, 0) # Green for the final path
DEAD_END_COLOR = (200, 0, 0) # Red for dead ends
INFO_TEXT_COLOR = (255, 255, 255)

# Gradient for visualizing the distance of the search from the start point.
GRADIENT_COLORS = [
    (0, 0, 255), (0, 5, 255), (0, 10, 255), (0, 15, 255), (0, 20, 255),
    (0, 25, 255), (0, 30, 255), (0, 35, 255), (0, 40, 255), (0, 45, 255),
    (0, 50, 255), (0, 55, 255), (0, 60, 255), (0, 65, 255), (0, 70, 255),
    (0, 75, 255), (0, 80, 255), (0, 85, 255), (0, 90, 255), (0, 95, 255),
    (0, 100, 255), (0, 105, 255), (0, 110, 255), (0, 115, 255), (0, 120, 255),
    (0, 125, 255), (0, 130, 255), (0, 135, 255), (0, 140, 255), (0, 145, 255),
    (0, 150, 255), (0, 155, 255), (0, 160, 255), (0, 165, 255), (0, 170, 255),
    (0, 175, 255), (0, 180, 255), (0, 185, 255), (0, 190, 255), (0, 195, 255),
    (0, 200, 255), (0, 205, 255), (0, 210, 255), (0, 215, 255), (0, 220, 255),
    (0, 225, 255), (0, 230, 255), (0, 235, 255), (0, 240, 255), (0, 245, 255),
    (0, 250, 255), (0, 255, 255), (0, 255, 250), (0, 255, 245), (0, 255, 240),
    (0, 255, 235), (0, 255, 230), (0, 255, 225), (0, 255, 220), (0, 255, 215),
    (0, 255, 210), (0, 255, 205), (0, 255, 200), (0, 255, 195), (0, 255, 190),
    (0, 255, 185), (0, 255, 180), (0, 255, 175), (0, 255, 170), (0, 255, 165),
    (0, 255, 160), (0, 255, 155), (0, 255, 150), (0, 255, 145), (0, 255, 140),
    (0, 255, 135), (0, 255, 130), (0, 255, 125), (0, 255, 120), (0, 255, 115),
    (0, 255, 110), (0, 255, 105), (0, 255, 100), (0, 255, 95), (0, 255, 90),
    (0, 255, 85), (0, 255, 80), (0, 255, 75), (0, 255, 70), (0, 255, 65),
    (0, 255, 60), (0, 255, 55), (0, 255, 50), (0, 255, 45), (0, 255, 40),
    (0, 255, 35), (0, 255, 30), (0, 255, 25), (0, 255, 20), (0, 255, 15),
    (0, 255, 10), (0, 255, 5), (0, 255, 0), (5, 255, 0), (10, 255, 0),
    (15, 255, 0), (20, 255, 0), (25, 255, 0), (30, 255, 0), (35, 255, 0),
    (40, 255, 0), (45, 255, 0), (50, 255, 0), (55, 255, 0), (60, 255, 0),
    (65, 255, 0), (70, 255, 0), (75, 255, 0), (80, 255, 0), (85, 255, 0),
    (90, 255, 0), (95, 255, 0), (100, 255, 0), (105, 255, 0), (110, 255, 0),
    (115, 255, 0), (120, 255, 0), (125, 255, 0), (130, 255, 0), (135, 255, 0),
    (140, 255, 0), (145, 255, 0), (150, 255, 0), (155, 255, 0), (160, 255, 0),
    (165, 255, 0), (170, 255, 0), (175, 255, 0), (180, 255, 0), (185, 255, 0),
    (190, 255, 0), (195, 255, 0), (200, 255, 0), (205, 255, 0), (210, 255, 0),
    (215, 255, 0), (220, 255, 0), (225, 255, 0), (230, 255, 0), (235, 255, 0),
    (240, 255, 0), (245, 255, 0), (250, 255, 0), (255, 255, 0), (255, 250, 0),
    (255, 245, 0), (255, 240, 0), (255, 235, 0), (255, 230, 0), (255, 225, 0),
    (255, 220, 0), (255, 215, 0), (255, 210, 0), (255, 205, 0), (255, 200, 0),
    (255, 195, 0), (255, 190, 0), (255, 185, 0), (255, 180, 0), (255, 175, 0),
    (255, 170, 0), (255, 165, 0), (255, 160, 0), (255, 155, 0), (255, 150, 0),
    (255, 145, 0), (255, 140, 0), (255, 135, 0), (255, 130, 0), (255, 125, 0)
]

# --- UI elements constants ---
BUTTON_PANEL_HEIGHT = 80
UI_PANEL_COLOR = (60, 60, 80)
BUTTON_COLOR = (80, 80, 120)
BUTTON_HOVER_COLOR = (110, 110, 150)
BUTTON_TEXT_COLOR = (255, 255, 255)
animation_delay = 0.010
FPS = 120

class Button:
    """A simple clickable button class for Pygame."""
    def __init__(self, x, y, width, height, text):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = pygame.font.Font(None, 30)

    def draw(self, screen):
        mouse_pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            pygame.draw.rect(screen, BUTTON_HOVER_COLOR, self.rect, border_radius=8)
        else:
            pygame.draw.rect(screen, BUTTON_COLOR, self.rect, border_radius=8)
        
        text_surf = self.font.render(self.text, True, BUTTON_TEXT_COLOR)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)

    def is_clicked(self, event):
        return event.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos)

def generate_maze(width, height):
    """
    Generates a maze using the recursive backtracking algorithm.
    """
    maze_w = (width // 2) * 2 + 1
    maze_h = (height // 2) * 2 + 1
    maze = [['#' for _ in range(maze_w)] for _ in range(maze_h)]
    stack = [(random.randint(0, (maze_w - 3) // 2) * 2 + 1, random.randint(0, (maze_h - 3) // 2) * 2 + 1)]
    maze[stack[0][1]][stack[0][0]] = '.'

    while stack:
        x, y = stack[-1]
        neighbors = []
        for dx, dy in [(0, 2), (0, -2), (2, 0), (-2, 0)]:
            nx, ny = x + dx, y + dy
            if 0 < nx < maze_w - 1 and 0 < ny < maze_h - 1 and maze[ny][nx] == '#':
                neighbors.append((nx, ny))
        
        if neighbors:
            nx, ny = random.choice(neighbors)
            maze[ny][nx] = '.'
            maze[y + (ny - y) // 2][x + (nx - x) // 2] = '.'
            stack.append((nx, ny))
        else:
            stack.pop()
    
    maze[1][1] = 'S'
    maze[maze_h - 2][maze_w - 2] = 'E'
    return maze

def is_valid(grid, row, col):
    """
    Checks if a given cell is within the grid boundaries and is a valid path.
    """
    rows = len(grid)
    cols = len(grid[0])
    return 0 <= row < rows and 0 <= col < cols and grid[row][col] != '#'

def bfs_maze_solver_visual(maze, start, end, screen, clock, maze_offset_y, buttons):
    """
    Solves the maze using BFS, returning all stats including the algorithm's execution time.
    """
    queue = collections.deque([(start, [start])])
    visited = {start}
    distances = {start: 0}
    dead_ends = set()

    start_time = time.perf_counter()

    while queue:
        clock.tick(FPS) # This controls the solving animation speed
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return "QUIT", None, None, None, None
        
        (row, col), path = queue.popleft()

        if (row, col) == end:
            end_time = time.perf_counter()
            time_elapsed_ms = (end_time - start_time) * 1000
            return path, visited, distances, dead_ends, time_elapsed_ms

        unvisited_neighbors = []
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_row, new_col = row + dr, col + dc
            if is_valid(maze, new_row, new_col) and (new_row, new_col) not in visited:
                unvisited_neighbors.append((new_row, new_col))
        
        if not unvisited_neighbors and (row, col) != end:
            dead_ends.add((row, col))

        for neighbor_pos in unvisited_neighbors:
            visited.add(neighbor_pos)
            distances[neighbor_pos] = distances[(row, col)] + 1
            new_path = path + [neighbor_pos]
            queue.append((neighbor_pos, new_path))
        
        screen.fill(UI_PANEL_COLOR)
        draw_maze(screen, maze, visited, set(q[0] for q in queue), maze_offset_y, distances, GRADIENT_COLORS, dead_ends)
        draw_ui(screen, game_state, buttons)
        pygame.display.flip()
    
    end_time = time.perf_counter()
    time_elapsed_ms = (end_time - start_time) * 1000
    return None, visited, distances, dead_ends, time_elapsed_ms

def draw_maze(screen, maze, visited, queue_set, offset_y, distances, gradient_colors, dead_ends):
    """
    Draws the maze state, using a gradient for visited cells based on distance.
    """
    rows, cols = len(maze), len(maze[0])
    
    for r in range(rows):
        for c in range(cols):
            rect = pygame.Rect(c * CELL_SIZE, r * CELL_SIZE + offset_y, CELL_SIZE, CELL_SIZE)
            pos = (r, c)
            
            color = PATH_COLOR
            if maze[r][c] == '#':
                color = WALL_COLOR
            elif pos in visited:
                dist = distances.get(pos, 0)
                color_index = min(dist, len(gradient_colors) - 1)
                color = gradient_colors[color_index]
            
            if pos in queue_set: color = QUEUE_COLOR
            if pos in dead_ends: color = DEAD_END_COLOR
            if maze[r][c] == 'S': color = START_COLOR
            elif maze[r][c] == 'E': color = END_COLOR
            
            pygame.draw.rect(screen, color, rect)

def draw_final_path(screen, path, offset_y, slow_draw=False):
    """
    Draws the solved path on top of the maze.
    """
    if not path: return
    
    for r, c in path[1:-1]:
        rect = pygame.Rect(c * CELL_SIZE, r * CELL_SIZE + offset_y, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, PATH_SOLUTION_COLOR, rect)
        if slow_draw:
            pygame.display.flip()
            time.sleep(animation_delay)

def draw_ui(screen, game_state, buttons):
    """Draws the top UI panel, including stats when the search is complete."""
    pygame.draw.rect(screen, UI_PANEL_COLOR, (0, 0, screen.get_width(), BUTTON_PANEL_HEIGHT))
    
    font = pygame.font.Font(None, 24)
    small_font = pygame.font.Font(None, 22)

    if game_state['solving']:
        status_surf = font.render("Solving with BFS...", True, INFO_TEXT_COLOR)
        screen.blit(status_surf, (10, (BUTTON_PANEL_HEIGHT - 20) // 2))
    else:
        path_len = len(game_state['path_found']) if game_state['path_found'] else 0
        cells_explored = len(game_state['visited_cells'])
        dead_ends = len(game_state['dead_end_cells'])
        time_ms = game_state['time_taken']
        efficiency = game_state['efficiency']
        total_navigable = game_state.get('total_navigable', 1)

        stats_col1 = [
            f"Path: {path_len}",
            f"Explored: {cells_explored} / {total_navigable}",
            f"Dead Ends: {dead_ends}"
        ]
        stats_col2 = [
            f"Time: {time_ms:.2f} ms",
            f"Efficiency: {efficiency:.1f}%"
        ]

        surfaces_col1 = [small_font.render(text, True, INFO_TEXT_COLOR) for text in stats_col1]
        
        max_width_col1 = 0
        if surfaces_col1:
            max_width_col1 = max(surf.get_width() for surf in surfaces_col1)

        surfaces_col2 = [small_font.render(text, True, INFO_TEXT_COLOR) for text in stats_col2]
        
        x_start_col1 = 10
        y_start = 10
        line_height = small_font.get_height() + 4
        x_padding = 20
        x_start_col2 = x_start_col1 + max_width_col1 + x_padding
        
        current_y = y_start
        for surf in surfaces_col1:
            screen.blit(surf, (x_start_col1, current_y))
            current_y += line_height

        current_y = y_start
        for surf in surfaces_col2:
            screen.blit(surf, (x_start_col2, current_y))
            current_y += line_height

    for button in buttons:
        button.draw(screen)

def reset_maze_state(width, height):
    """Generates a new maze and finds start/end points."""
    maze_grid = generate_maze(width, height)
    start_pos, end_pos = (1, 1), (len(maze_grid) - 2, len(maze_grid[0]) - 2)
    
    
    navigable_cells = 0
    for row in maze_grid:
        for cell in row:
            if cell != '#':
                navigable_cells += 1
    
    return maze_grid, start_pos, end_pos, navigable_cells

if __name__ == "__main__":
    pygame.init()
    
    maze_width, maze_height = 41, 31
    screen_width = maze_width * CELL_SIZE
    screen_height = maze_height * CELL_SIZE + BUTTON_PANEL_HEIGHT
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("BFS Maze Solver Visualization")
    clock = pygame.time.Clock()
    
    game_state = {
        'solving': True,
        'path_found': None,
        'visited_cells': set(),
        'distance_map': {},
        'dead_end_cells': set(),
        'time_taken': 0,
        'efficiency': 0.0,
        'total_navigable': 0
    }
    
    maze_grid, start_pos, end_pos, total_navigable_cells = reset_maze_state(maze_width, maze_height)
    game_state['total_navigable'] = total_navigable_cells
    
    regenerate_button = Button(screen_width - 330, 20, 150, 40, "Regenerate")
    quit_button = Button(screen_width - 170, 20, 150, 40, "Quit")
    buttons = [regenerate_button, quit_button]

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if not game_state['solving'] and regenerate_button.is_clicked(event):
                maze_grid, start_pos, end_pos, total_navigable_cells = reset_maze_state(maze_width, maze_height)
                game_state = {
                    'solving': True, 'path_found': None, 'visited_cells': set(),
                    'distance_map': {}, 'dead_end_cells': set(), 'time_taken': 0, 
                    'efficiency': 0.0, 'total_navigable': total_navigable_cells
                }
                screen.fill(UI_PANEL_COLOR)
                draw_maze(screen, maze_grid, set(), set(), BUTTON_PANEL_HEIGHT, {}, [], set())
                draw_ui(screen, game_state, buttons)
                pygame.display.flip()
            
            if quit_button.is_clicked(event):
                running = False

        if game_state['solving']:
            result, final_visited, final_distances, final_dead_ends, time_ms = bfs_maze_solver_visual(
                maze_grid, start_pos, end_pos, screen, clock, BUTTON_PANEL_HEIGHT, buttons
            )
            
            if result == "QUIT":
                running = False
                continue

            game_state['path_found'] = result
            game_state['visited_cells'] = final_visited if final_visited else set()
            game_state['distance_map'] = final_distances if final_distances else {}
            game_state['dead_end_cells'] = final_dead_ends if final_dead_ends else set()
            game_state['time_taken'] = time_ms

            if game_state['path_found']:
                path_len = len(game_state['path_found'])
                cells_explored = len(game_state['visited_cells'])
                if cells_explored > 0:
                    game_state['efficiency'] = (path_len / cells_explored) * 100
                
                screen.fill(UI_PANEL_COLOR)
                draw_maze(screen, maze_grid, game_state['visited_cells'], set(), BUTTON_PANEL_HEIGHT, 
                          game_state['distance_map'], GRADIENT_COLORS, game_state['dead_end_cells'])
                draw_ui(screen, game_state, buttons)
                pygame.display.flip()
                draw_final_path(screen, game_state['path_found'], BUTTON_PANEL_HEIGHT, True)
            
            game_state['solving'] = False

        screen.fill(UI_PANEL_COLOR)
        draw_maze(screen, maze_grid, game_state['visited_cells'], set(), BUTTON_PANEL_HEIGHT, 
                  game_state['distance_map'], GRADIENT_COLORS, game_state['dead_end_cells'])
        
        if game_state['path_found']:
            draw_final_path(screen, game_state['path_found'], BUTTON_PANEL_HEIGHT, False)
        
        draw_ui(screen, game_state, buttons)
        
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

