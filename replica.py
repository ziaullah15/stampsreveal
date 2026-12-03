import shutil
import os

# define the path to your original file
path = '1'

# loop through the range of numbers from 1 to 550
for i in range(2, 401):
    # make a copy of the original file with the new name
    new_file_name = f'{i}_copy '
    shutil.copyfile(path, new_file_name)
    
    # check if the file with the new name already exists
    if os.path.exists(f'{i} '):
        os.remove(f'{i} ')
        
    # rename the new file with the sequential number
    os.rename(new_file_name, f'{i} ')
