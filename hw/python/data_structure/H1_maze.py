def read_maze(file_name):
    with open(file_name,'r') as file:
        width =int ( file.readline().strip() )
        height = int ( file.readline().strip() )
        maze = []
        for i in range(height):
            maze.append( file.readline().strip().split() )
    return width, height ,maze
def main():
    width, height, maze = read_maze('h1_maze55.txt')
    for i in  range(width):
        for o in maze[i]:
            print(o,end=" ")
        print()

    
if __name__ == "__main__":
    main()

