import ast
import string
import sys


def create(tablename,columns,database):
    database[tablename]= dict()#creating nested dict
    for feature in columns:
        database[tablename][feature]= list()#keep values in list
    print("###################### CREATE #########################")
    print("Table '{0}' created with columns: {1}".format(tablename,columns))
    print("#######################################################\n")

def insert(tablename,informations,database):
    try:
        columns = database[tablename]
        for inf, column in zip(informations,columns):
            columns[column].append(inf)#adding values into associated key

        print("###################### INSERT #########################")
        print("Inserted into '{0}': {1}\n".format(tablename,tuple(informations)))
        print("Table: {}".format(tablename))

        headers = list(columns.keys())#getting keys
        column_widths = [max(len(str(item)) for item in [header] + columns[header]) for header in headers]#calculating width of table
        separator = "+".join("-" * (width + 2) for width in column_widths)#for +-----+-----+

        print("+" + separator + "+")
        print("| " + " | ".join(f"{header:<{column_widths[idx]}}" for idx, header in enumerate(headers)) + " |")
        print("+" + separator + "+")

        for row in zip(*columns.values()):
            print("| " + " | ".join(f"{str(cell):<{column_widths[idx]}}" for idx, cell in enumerate(row)) + " |")#printing values
        print("+" + separator + "+")

        print("#######################################################\n")
    except:#If an operation is performed on an undefined table
        print("###################### INSERT #########################")
        print("Table {} not found".format(tablename))
        print("Inserted into '{0}': {1}".format(tablename, tuple(informations)))
        print("#######################################################\n")

def select(tablename,informations,conditiondict,database):
    try:
        if tablename not in database:
            raise  ValueError("Table {} not found".format(tablename))

        if informations=="*":#if no columns specified
            table = database[tablename]
            numberOfRows = len(next(iter(table.values())))#calculating number of rows

            providingindices = []#providing values indices
            for i in range(numberOfRows):
                if  all(table[key][i] == value for key, value in conditiondict.items()):
                    providingindices.append(i)

            selectedrows = []
            for i in providingindices:
                selectedrow = [table[key][i] for key in table]
                if len(selectedrow) > 1:
                        selectedrows.append(tuple(selectedrow))#adding rows
                else:#I used tuple so if there is 1 element there is extra comma when I printed
                    selectedrows.append(selectedrow[0])#avoid from extra comma

            print("###################### SELECT #########################")
            print("Condition: {}".format(conditiondict))
            print("Select result from '{0}': {1}".format(tablename, selectedrows))
            print("#######################################################\n")
        else:
            table = database[tablename]
            numberOfRows = len(next(iter(table.values())))#calculating number of rows

            for inf in informations:
                if inf not in table:
                    raise KeyError("Column {} does not exist".format(inf))

            for key,value in conditiondict.items():
                if key not in table:
                    raise KeyError("Column {} does not exist".format(key))

            providingindices = []#providing values indices
            for i in range(numberOfRows):
                if all(table[key][i] == value for key, value in conditiondict.items()):
                    providingindices.append(i)

            selectedvalues = []
            for i in providingindices:
                selectedrow = [table[inf][i] for inf in informations if inf in table]
                if len(selectedrow) > 1:
                        selectedvalues.append(tuple(selectedrow))#adding rows
                else:
                        selectedvalues.append(selectedrow[0])#I used tuple so if there is 1 element there is extra comma when I printed

            print("###################### SELECT #########################")
            print("Condition: {}".format(conditiondict))
            print("Select result from '{0}': {1}".format(tablename,selectedvalues))
            print("#######################################################\n")
    except KeyError as error:#column error
        print("###################### SELECT #########################")
        print(str(error).replace("'",""))
        print("Condition: {}".format(conditiondict))
        print("Select result from '{}': None".format(tablename))
        print("#######################################################\n")
    except ValueError as error1:#tablename error
        print("###################### SELECT #########################")
        print(error1)
        print("Condition: {}".format(conditiondict))
        print("Select result from '{0}': None".format(tablename))
        print("#######################################################\n")

def update(tablename, changes, conditionDict, database):
    try:
        if tablename not in database:#undefined table
            raise  ValueError("Table {} not found".format(tablename))

        table = database[tablename]
        numberOfRows = len(next(iter(table.values())))

        providingindices = []
        changingtimes = 0

        for change in changes:#column error if given in changes
            if change not in table:
                raise KeyError("Column {} does not exist".format(change))

        for key ,value in conditionDict.items():#column error if given in condition
            if key not in table:
                raise KeyError("Column {} does not exist".format(key))

        for i in range(numberOfRows):#to calculate providing indices
            if all(table[key][i] == value for key, value in conditionDict.items()):
                changingtimes += 1
                providingindices.append(i)

        for i in providingindices:#for changing values in providing indices
            for key,value in changes.items():
                if key in table:
                    table[key][i] =value

        print("###################### UPDATE #########################")
        print("Updated '{0}' with {1} where {2}".format(tablename,changes,conditionDict))
        print("{} rows updated.".format(changingtimes))
        print("\nTable: {}".format(tablename))
        columns = database[tablename]
        headers = list(columns.keys())#getting keys
        column_widths = [max(len(str(item)) for item in [header] + columns[header]) for header in headers]
        separator = "+".join("-" * (width + 2) for width in column_widths)

        print("+" + separator + "+")
        print("| " + " | ".join(f"{header:<{column_widths[idx]}}" for idx, header in enumerate(headers)) + " |")
        print("+" + separator + "+")

        for row in zip(*columns.values()):#printing rows
            print("| " + " | ".join(f"{str(cell):<{column_widths[idx]}}" for idx, cell in enumerate(row)) + " |")
        print("+" + separator + "+")

        print("#######################################################\n")
    except KeyError as error:
        print("###################### UPDATE #########################")
        print("Updated '{0}' with {1} where {2}".format(tablename,changes,conditionDict))
        print(str(error).replace("'",""))
        print("0 rows updated.")
        print("\nTable: {}".format(tablename))
        columns = database[tablename]
        headers = list(columns.keys())
        column_widths = [max(len(str(item)) for item in [header] + columns[header]) for header in headers]
        separator = "+".join("-" * (width + 2) for width in column_widths)

        print("+" + separator + "+")
        print("| " + " | ".join(f"{header:<{column_widths[idx]}}" for idx, header in enumerate(headers)) + " |")
        print("+" + separator + "+")

        for row in zip(*columns.values()):
            print("| " + " | ".join(f"{str(cell):<{column_widths[idx]}}" for idx, cell in enumerate(row)) + " |")
        print("+" + separator + "+")

        print("#######################################################\n")
    except ValueError as error1:
        print("###################### UPDATE #########################")
        print("Updated '{0}' with {1} where {2}".format(tablename, changes, conditionDict))
        print(error1)
        print("0 rows updated.")
        print("#######################################################\n")

def delete(tablename,conditiondict,database):
    try:
        #check if table in database
        if tablename not in database:
            raise ValueError("Table {} not found".format(tablename))
        if conditiondict != 0:#deleting specified columns
            table = database[tablename]
            numberOfRows = len(next(iter(table.values())))

            providingindices = []
            numberOfDeletedRows = 0

            for key,value in conditiondict.items():#undefined columns
                if key not in table:
                    raise KeyError("Column {} does not exist".format(key))

            for i in range(numberOfRows):#getting providing indices
                if all(table[key][i] == str(value) for key, value in conditiondict.items()):
                    numberOfDeletedRows += 1
                    providingindices.append(i)

            for i in sorted(providingindices, reverse=True):#deleting desired row
                for key in table:
                    del table[key][i]

            print("###################### DELETE #########################")
            print("Deleted from '{}' where {}".format(tablename,conditiondict))
            print("{} rows deleted.".format(numberOfDeletedRows))
            print("\nTable: {}".format(tablename))
            columns = database[tablename]
            headers = list(columns.keys())
            column_widths = [max(len(str(item)) for item in [header] + columns[header]) for header in headers]
            separator = "+".join("-" * (width + 2) for width in column_widths)

            print("+" + separator + "+")
            print("| " + " | ".join(f"{header:<{column_widths[idx]}}" for idx, header in enumerate(headers)) + " |")
            print("+" + separator + "+")

            for row in zip(*columns.values()):
                print("| " + " | ".join(f"{str(cell):<{column_widths[idx]}}" for idx, cell in enumerate(row)) + " |")
            print("+" + separator + "+")

            print("#######################################################\n")
        else:# If no condition is specified, delete all rows
            table = database[tablename]
            numberOfRows = len(next(iter(table.values())))

            for i in sorted(range(numberOfRows),reverse=True):#deleting all rows
                for key in table:#take it in reverse in case of index problem
                    del table[key][i]

            #just printing headers row because variables deleted by table
            print("###################### DELETE #########################")
            print("Deleted '{}'".format(tablename))
            print("All rows deleted.")
            print("\nTable: {}".format(tablename))
            columns = database[tablename]
            headers = list(columns.keys())
            column_widths = [max(len(str(item)) for item in [header] + columns[header]) for header in headers]
            separator = "+".join("-" * (width + 2) for width in column_widths)

            print("+" + separator + "+")
            print("| " + " | ".join(f"{header:<{column_widths[idx]}}" for idx, header in enumerate(headers)) + " |")
            print("+" + separator + "+")

            print("#######################################################\n")
    except ValueError as error1:#undefined table
        print("###################### DELETE #########################")
        print("Deleted from '{}' where {}".format(tablename,conditiondict))
        print(str(error1).replace("'",""))
        print("0 rows deleted.")
        print("#######################################################\n")
    except KeyError as error:#columns error,undefined column
        print("###################### DELETE #########################")
        print("Deleted from '{}' where {}".format(tablename,conditiondict))
        print(str(error).replace("'",""))
        print("0 rows deleted.")
        print("\nTable: {}".format(tablename))
        columns = database[tablename]
        headers = list(columns.keys())
        column_widths = [max(len(str(item)) for item in [header] + columns[header]) for header in headers]
        separator = "+".join("-" * (width + 2) for width in column_widths)

        print("+" + separator + "+")
        print("| " + " | ".join(f"{header:<{column_widths[idx]}}" for idx, header in enumerate(headers)) + " |")#printing headers row
        print("+" + separator + "+")

        for row in zip(*columns.values()):
            print("| " + " | ".join(f"{str(cell):<{column_widths[idx]}}" for idx, cell in enumerate(row)) + " |")
        print("+" + separator + "+")#printing rows

        print("#######################################################\n")



def count(tablename,conditiondict,database):
    try:
        # Check if the table in database
        if tablename not in database:
            raise ValueError("Table {} not found".format(tablename))

        table = database[tablename]
        numberOfRows = len(next(iter(table.values())))

        countnumber = 0#variable to keep iteration number

        for key,value in conditiondict.items():## Check if all condition columns exist in the table
            if key not in table:
                raise KeyError("Column {} does not exist".format(key))

        for i in range(numberOfRows):# Iterate through each row and check if it matches the conditions
            if all(table[key][i] == str(value) for key, value in conditiondict.items()):
                countnumber += 1

        print("###################### COUNT #########################")
        print("Count: {}".format(countnumber))
        print("Total number of entries in '{1}' is {0}".format(countnumber,tablename))
        print("#######################################################\n")
    except ValueError as error1:#undefined table error
        print("###################### COUNT #########################")
        print(str(error1).replace("'",""))
        print("Total number of entries in '{}' is 0".format(tablename))
        print("#######################################################\n")
    except KeyError as error:#columns error
        print("###################### COUNT #########################")
        print(str(error).replace("'",""))
        print("Total number of entries in '{}' is 0".format(tablename))
        print("#######################################################\n")

def join(tablename1,tablename2,condition,database):
    try:
        # Checking if both tables exist in the database
        if tablename1 not in database and tablename2 in database:
            raise ValueError("Table {} does not exist".format(tablename1))
        elif tablename2 not in database and tablename1 in database:
            raise ValueError("Table {} does not exist".format(tablename2))
        elif tablename2 not in database and tablename1 not in database:
            raise ValueError("Table {} and {} does not exist".format(tablename1,tablename2))
        else:
            pass

        #getting tables
        table1 = database[tablename1]
        table2 = database[tablename2]

        # Checking if the column specified as the join condition exists in both tables
        if condition not in table1 or condition not in table2:
            raise KeyError("Column {} does not exist".format(condition))

        newrows = []#combined new lines

        for i1 in range(len(table1[condition])):#checking firs table
            condition_value = table1[condition][i1]

            for i2 in range(len(table2[condition])):#checking second table
                if condition_value == table2[condition][i2]:#if condition is satisified combined rows
                    combinedrow = []

                    for key in table1:
                        combinedrow.append(table1[key][i1])

                    for key in table2:
                        combinedrow.append(table2[key][i2])

                    newrows.append(combinedrow)

        headers = []#creating joined table headers
        for key1,value1 in table1.items():
            headers.append(key1)#taking first table headers
        for key2,value2 in table2.items():
            headers.append(key2)#taking second table headers

        joinedtable = [headers]+newrows#creating joined table

        print("####################### JOIN ##########################")
        print("Joın tables {} and {}".format(tablename1,tablename2))
        print("Join result ({} rows):\n".format(len(newrows)))
        print("Table: Joined Table")

        max_lengths = [max(len(str(row[i])) for row in joinedtable) for i in range(len(joinedtable[0]))]

        print('+' + '+'.join('-' * (length + 2) for length in max_lengths) + '+')

        header_format = '| ' + ' | '.join(f"{{:<{length}}}" for length in max_lengths) + ' |'
        print(header_format.format(*joinedtable[0]))

        print('+' + '+'.join('-' * (length + 2) for length in max_lengths) + '+')

        row_format = '| ' + ' | '.join(f"{{:<{length}}}" for length in max_lengths) + ' |'
        for row in joinedtable[1:]:
            print(row_format.format(*row))

        print('+' + '+'.join('-' * (length + 2) for length in max_lengths) + '+')

        print("#######################################################\n")
    except ValueError as error1:
            print("####################### JOIN ##########################")
            print("Joın tables {} and {}".format(tablename1,tablename2))
            print(str(error1).replace("'",""))
            print("#######################################################\n")
    except KeyError as error:
        print("####################### JOIN ##########################")
        print("Joın tables {} and {}".format(tablename1,tablename2))
        print(str(error).replace("'",""))
        print("#######################################################\n")





def main():
    database = {} #I created a dictionary to store the tables in it.
    try:
        with open(sys.argv[1], "r") as file:
            for line in file:#I read the input line by line and divided each line according to certain rules and assigned them to variables that I would use in functions.
                if line.startswith("CREATE_TABLE"):
                    command , tableName , columns = line.split(" ",2)
                    columns = columns.replace("\n","")
                    columns = columns.split(",")
                    create(tableName,columns,database)
                elif line.startswith("INSERT"):
                    command , tableName , informaitons = line.split(" ",2)
                    informaitons = informaitons.replace("\n", "")
                    informaitons = informaitons.split(",")
                    insert(tableName,informaitons,database)
                elif line.startswith("SELECT"):
                    command , tableName , informaitons , condition =line.split(" ",3)
                    if informaitons=="*":#special case to select entire column
                        pass
                    else:
                        informaitons = informaitons.replace("\n", "")
                        informaitons = informaitons.split(",")
                    where , conditionDict = condition.split(" ",1)
                    conditionDict = ast.literal_eval(conditionDict)
                    select(tableName,informaitons,conditionDict,database)
                elif line.startswith("DELETE"):
                    try:
                        command , tableName , condition = line.split(" ",2)
                        where, conditionDict = condition.split(" ", 1)
                        conditionDict = ast.literal_eval(conditionDict)
                        delete(tableName,conditionDict,database)
                    except ValueError:#if no condition is specified
                        command, tableName = line.split(" ",1)
                        tableName = tableName[:-1]
                        conditionDict = 0
                        delete(tableName,conditionDict,database)
                elif line.startswith("UPDATE"):
                    firstpart,conditionDict = line.split(" WHERE ")
                    command , tableName , changes = firstpart.split(" ",2)
                    conditionDict = ast.literal_eval(conditionDict)
                    changes = ast.literal_eval(changes)
                    update(tableName,changes, conditionDict, database)
                elif line.startswith("JOIN"):
                    command , tableNames, on , condition = line.split(" ",3)
                    tablename1,tablename2 = tableNames.split(",")
                    condition = condition.replace("\n","")
                    join(tablename1,tablename2,condition,database)
                elif line.startswith("COUNT"):
                    command , tableName , condition = line.split(" ",2)
                    where,conditionDict = condition.split(" ",1)
                    conditionDict = ast.literal_eval(conditionDict)
                    count(tableName,conditionDict,database)
                elif line=="\n":#if there is empty line in input
                    continue
                else:
                    print("Bilinmeyen komut {}".format(line))
            print("\033[F\033[K", end='', flush=True)#to avoid extra line in the end of output
    except FileNotFoundError:
        print("Dosya bulunamadı {}".format(sys.argv[1]))










if __name__ == "__main__":
    main()