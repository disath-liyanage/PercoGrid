import prettytable

def textfile(File, Grids, Row, Status):
    textfile_table=prettytable.PrettyTable() #create a table to Align numbers properly
    textfile_table.header=False #Hiding the Table borders according to the prefered output
    textfile_table.border=False

    txt="txt"
    File=f"{File}.{txt}" #Creating the text file extension(.txt) and the Name

    with open(File,'w') as Save_file:
        for Row in Grids:
            textfile_table.add_row(Row)
        textfile_table.add_row(Status)
        Save_file.write(f'{str(textfile_table)}')
    return(textfile_table,Save_file,File)