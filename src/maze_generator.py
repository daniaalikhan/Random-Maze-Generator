import random 

class MazeGenerator:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.maze = [[1 for _ in range(width)] for _ in range(height)]
        self.create_maze()
        
    def create_maze(self):
        self.BuildPath(0, 0)

    def BuildPath(self, x, y):
        self.maze[y][x] = 0
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        random.shuffle(directions)
        
        for dx, dy in directions:
            nx, ny = x + dx * 2, y + dy * 2
            if 0 <= nx < self.width and 0 <= ny < self.height and self. maze[ny][nx] == 1:
                self.maze[y + dy][x + dx] = 0
                self.BuildPath(nx, ny)
                
    def get_maze(self):
        return self.maze
    
