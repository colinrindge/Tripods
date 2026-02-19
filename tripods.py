"""
CSAPX Lab 3: Tripods

A program that finds the optimal placement of a number of tripods in a grid
of numbers.  A tripod can touch three adjacent cells, based on orientation,
e.g. a north facing tripod touches the east, south and west cells.

The goal is to find the placement of a number of tripods, such that the
total sums of the cells that all combined tripods touch is maximum.

Usage: python3 tripods.py filename

author: Colin Rindge
"""
import sys
from dataclasses import dataclass
import combi_sort

@dataclass(frozen = True)
class Tripod:
    row_num: int
    column_num: int
    orientation: str
    total: int

def read_file(filename: str) -> list[list[int]]:
    """
    Reads a grid from a file and converts it to a matrix
    :param filename: name of file with grid
    :return: grid converted to matrix
    """
    with open(filename) as f:
        first_line = f.readline().split()
        for s in first_line:
            s.strip()
        num_rows = int(first_line[0])
        print('Number of Rows: ' + str(num_rows))
        num_columns = int(first_line[1])
        print('Number of Columns: ' + str(num_columns))
        newlines = f.readlines()
        grid = []
        for line in newlines:
            newline = line.split()
            templine = []
            for num in newline:
                templine.append(int(num))
            grid.append(templine)
        if num_rows > 50 or num_columns > 30:
            print('Too large to print!')
        else:
            print_grid(grid)
        return grid

def print_grid(grid: list[list[int]]) -> None:
    """
    Prints a matrix in a proper grid
    :param grid: matrix
    :return: None
    """
    for row in grid:
        print(row)

def list_tripods(grid: list[list[int]]) -> list[Tripod]:
    """
    Finds all possible tripod locations in a grid and returns as list
    :param grid: Matrix of grid
    :return: list of all possible tripod locations
    """
    tripods = []
    max_x_index = len(grid)-1
    max_y_index = len(grid[0])-1
    for x in range(max_x_index+1):
        for y in range(max_y_index+1):
            if x == 0:
                if y != 0 and y != max_y_index:
                    total = grid[x][y-1]+grid[x][y+1]+grid[x+1][y]
                    tripods.append(Tripod(x,y,'down',total))
            elif x == max_x_index:
                if y != 0 and y != max_y_index:
                    total = grid[x][y-1]+grid[x][y+1]+grid[x-1][y]
                    tripods.append(Tripod(x,y,'up',total))
            elif y == 0:
                if x != 0 and x != max_x_index:
                    total = grid[x - 1][y] + grid[x + 1][y] + grid[x][y + 1]
                    tripods.append(Tripod(x, y, 'right', total))
            elif y == max_y_index:
                if x != 0 and x != max_x_index:
                    total = grid[x - 1][y] + grid[x + 1][y] + grid[x][y - 1]
                    tripods.append(Tripod(x, y, 'left', total))
            else:
                total = grid[x][y - 1] + grid[x][y + 1] + grid[x + 1][y]
                tripods.append(Tripod(x, y, 'down', total))
                total = grid[x][y - 1] + grid[x][y + 1] + grid[x - 1][y]
                tripods.append(Tripod(x, y, 'up', total))
                total = grid[x - 1][y] + grid[x + 1][y] + grid[x][y + 1]
                tripods.append(Tripod(x, y, 'right', total))
                total = grid[x - 1][y] + grid[x + 1][y] + grid[x][y - 1]
                tripods.append(Tripod(x, y, 'left', total))
    return tripods

def find_tripods(tripods: list[Tripod], num_tripods: int) -> list[Tripod]:
    """
    Finds the optimal placement for the inputted number of tripods
    :param tripods: list of tripods sorted from lowest total to highest total
    :param num_tripods: number of tripods to find
    :return: list of num_tripods length containing the tripods with the highest totals
    """
    best_positions = []
    for i in range(num_tripods):
        current_highest = Tripod(0,0,'If you see this print something is wrong',-1)
        for k in range(len(tripods)-1, -1, -1):
            if tripods[k].total > current_highest.total:
                this_code_sucks = False
                for best_tripod in best_positions:
                    if best_tripod.row_num == tripods[k].row_num and best_tripod.column_num == tripods[k].column_num:
                        this_code_sucks = True
                if not this_code_sucks:
                    current_highest = tripods[k]
                    pass
        best_positions.append(current_highest)
    return best_positions

def print_it_real_nice(tripods: list[Tripod]) -> None:
    """
    Prints location, orientation, and sum of all tripods in list + total sum at end
    :param tripods: list of tripods
    :return: None
    """
    print('Optimal Locations: ')
    total_sum = 0
    for tripod in tripods:
        print('location: (' + str(tripod.row_num) + ', ' + str(tripod.column_num) + '), orientation: ' + tripod.orientation + ', Sum:', tripod.total)
        total_sum += tripod.total
    print('Total sum: ', total_sum)

def main() -> None:
    grid = read_file(sys.argv[1])
    num_tripods = int(input('Input number of tripods to be located: '))
    if num_tripods > len(grid)*len(grid[0])-4:
        print(len(grid)*len(grid[0])-4)
        print("Too many Tripods!")
        pass
    else:
        tripods = list_tripods(grid)
        tripods = combi_sort.combi_sort(tripods)
        best_tripods = find_tripods(tripods, num_tripods)
        print_it_real_nice(best_tripods)





if __name__ == '__main__':
    main()
