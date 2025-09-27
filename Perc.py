# Importing modules
import random
import prettytable
import sys
from datetime import date

#importing Packages and modules
import File_Handling.HTML_File_handling
import File_Handling.Text_File_handling

# Use pretty table for create grids
table = prettytable.PrettyTable()
Status_table=prettytable.PrettyTable()

# Modifying the grid
#"Table" is the main grid
table.set_style(prettytable.SINGLE_BORDER)
table.header=False
#Status is the other grid that displays the result as "NO" or "OK"
Status_table.border=False #Disable the table borders according to the expected output
Status_table.header=False
Status_table.left_padding_width=2 #create a Gap between results to match Alignment with columns

# Creating lists
Grids = []
Status = []

# Getting the cmd argument
try:
    user_input = sys.argv[1]
    #Split inputs between x
    Size = user_input.split("x")
    if user_input=="":
        rows=5
        cols=5
    else:   # Generating the grid if user specify Rows and Columns
        rows = int(Size[0])
        cols = int(Size[1])

        if rows < 3 or cols < 3 or rows > 9 or cols > 9:
            print("Grid dimension must be between 3x3 to 9x9")  # Creating an error message if user inputs an input that exceed the limit
            exit()

except ValueError:
    print ("Please provide you dimentions according to the 'Rows'x'Columns'")#Creating an error message if user inputs an input that doesn't meet the proper dimention
    exit()

# Creating the default grid if user doesn't specify any input
except IndexError:
    rows, cols=5, 5

# Generating the grid according to the user input
for i in range(rows):
    Row = []  # Initialize Row inside the loop
    for x in range(cols):
        if random.random() < 0.2:  #Creating  20% null unit 
            Unit = ''
        else:
            Unit = str(random.randint(10, 99)) #Getting numbers between 10 and 99
        Row.append(Unit) #Creating the row
    Grids.append(Row) #Creating the Grid

# Printing the grid
for Row in Grids:
    table.add_row(Row)
print(table)

# Function to check percolation
def Check_percolation(column):
    for cells in column:
        if cells == '':
            return 'NO'
    return 'OK'

# Checking percolation in columns
for column in zip(*Grids):
    Status.append(Check_percolation(column))

#Creating the result table
Status_table.add_row(Status)
print(Status_table)

Date=date.today() #Getting Date today
Ran_Num=random.randint(1000,9999) #Get a 4 digit random number

File=f'{Date}_{Ran_Num}' #Creating a File name

#Calling the functions
File_Handling.Text_File_handling.textfile(File, Grids, Row, Status)
File_Handling.HTML_File_handling.html(File,Grids,Unit, Row, Status)