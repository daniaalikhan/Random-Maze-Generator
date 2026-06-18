from maze_generator import MazeGenerator 
from MazeDisplay import MazeDisplay

#maze_generator module tests

def test_MazeInitialization():#white box
    generator = MazeGenerator(10, 10)
    maze = generator.get_maze()
    assert len(maze) == 10, "height should be 10"
    assert len(maze[0]) == 10, "width should be 10"
    
def test_maze_contains_path():#black box
    generator = MazeGenerator(15, 15)
    maze = generator.get_maze()
    has_path = any(cell == 0 for row in maze for cell in row)
    assert has_path, "Maze should have atleast one path"
    
def  test_singleCell_maze():#white box
     generator = MazeGenerator(1, 1)
     maze = generator.get_maze()
     assert maze[0][0] == 0, "Single cell maze should be path"
     
#MazeDisplay module tests

def test_render_mazeType():#black box
    generator = MazeGenerator(5, 5)
    display = MazeDisplay()
    maze = generator.get_maze()
    maze_str = display.render_maze(maze)
    assert isinstance(maze_str, str), "Displayed maze should be a string"
    
def test_render_mazeEmptyPath():#black box
    generator = MazeGenerator(3, 3)
    display = MazeDisplay()
    maze = generator.get_maze()
    maze_str = display.render_maze(maze)
    assert" "in maze_str, "Maze paths should be displayed as spaces" 
    
def test_render_mazeBoundary():#black box
    generator = MazeGenerator(3, 3)
    display = MazeDisplay()
    maze = generator.get_maze()
    maze_str = display.render_maze(maze)
    assert"┎"in maze_str and"┛"in maze_str, "Boundary characters missing"
    
def test_render_simple_maze():#white box
    maze = [
      [1, 1, 1],
      [1, 0, 1],
      [1, 1, 1]
      ]
    display = MazeDisplay()
    rendered_maze = display.render_maze(maze)
    assert " " in rendered_maze, "Path cell not rendered as a space"
    assert "━" in rendered_maze or "┃" in rendered_maze, "Wall cells not rendered correctly"
         
#main module test

def test_mainSystem():#black box
    width, height = 5, 5
    generator = MazeGenerator(width, height)
    display = MazeDisplay()
    maze = generator.get_maze()
    maze_str = display.render_maze(maze)
    maze_lines = maze_str.splitlines()
    assert len(maze_lines) == height + 2, "displayed maze has incorrect boundary size"
    assert" "in  maze_str, "Maze Should contain paths represented as spaces"
     
    
if __name__  =="__main__":
    test_MazeInitialization()
    test_maze_contains_path()
    test_singleCell_maze()
    test_render_mazeType()
    test_render_mazeEmptyPath()
    test_render_mazeBoundary()
    test_render_simple_maze()
    test_mainSystem()
    
    print("All tests passed sucessfully!!")
    
