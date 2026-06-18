from maze_generator import MazeGenerator
from MazeDisplay import MazeDisplay

def main():
    width, height = 15, 15
    generator = MazeGenerator(width, height)
    maze = generator.get_maze()
    
    display = MazeDisplay()
    maze_str = display.render_maze(maze)
    print(maze_str)
     
if __name__ =="__main__":
    main()

