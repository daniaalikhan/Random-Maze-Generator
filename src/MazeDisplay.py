
class MazeDisplay:
    BOX_CHARACTERS = {
        (1, 1, 0, 0): "━",       
        (1, 0, 1, 0): "┃",       
        (0, 1, 0, 1): "━",      
        (1, 1, 0, 1): "┎",       
        (1, 0, 0, 1): "┓",      
        (0, 1, 1, 0): "┛",      
        (1, 0, 1, 1): "┗",       
        (1, 1, 1, 0): "┠",       
        (1, 0, 1, 1): "┨",       
        (0, 1, 1, 1): "┻",      
        (1, 1, 0, 1): "┯",       
        (1, 1, 1, 1): "┿",       
        (0, 0, 1, 0): "┃",       
        (1, 0, 0, 0): "┃",       
        (0, 1, 1, 0): "━",      
    }

    def render_maze(self, maze):
        rows, cols = len(maze), len(maze[0])
        output = ""
        
        output += "┎" + "━" * (cols + 2) + "┓\n"
        
        for y in range(rows):
            output += "┃"
            for x in range(cols):
                if maze[y][x] == 1:
                    up = maze[y - 1][x] if y > 0 else 1
                    down = maze[y + 1][x] if y < rows - 1 else 1
                    left = maze[y][x - 1] if x > 0 else 1
                    right =  maze[y][x + 1] if x < cols - 1 else 1
                    output += self.BOX_CHARACTERS.get((up, right, down, left), " ")
                else:
                    output += " "
        
            output += "  ┃\n"
        
        output += "┗" + "━" * ( cols + 2) + "┛\n"
           
        return output 
                   

