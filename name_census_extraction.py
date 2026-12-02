#==============================================================================#
# NAME CENSUS EXTRACTION SCRIPT                                                #                
# Written by Neil Aitken, Data Librarian, Map & Data Library, UToronto         #
# Last updated: 2026-12-02                                                     #
#==============================================================================#
# PURPOSE:                                                                     #
# Use this script to extract separate datasets for a given list of countries   #  
# The COUNTRY_CODES contains only the 2-letter codes for the countries         #  
#==============================================================================#
# EXPORTS: XLSX and CSV                                                        #
#==============================================================================#


import pandas as pd

DATAFILE = 'lastnames-world.csv'
#COUNTRY_CODES = ['BA','HR','RS','ME','CA','US']
COUNTRY_CODES = ['CD']
COUNTRY_NAMES = {}

# Read the source file line by line and only extract the rows that match the list of country codes
def preprocess_names(file,countries):    
    linecount = 0    

    with open(file, "r",encoding='utf-8') as f:        
        data = []
        keys = []
        errors = []
        while True:
            line = f.readline()

            # Read the first line and store the column names as keys
            if linecount == 0: 
                keys = line.strip().split(';')
                print(keys)

            # If the line is empty, exit
            if not line:
                break
            else:
                # Create a row entry from the line
                entry = {}
                values = line.strip().split(';')

                # If the line is validly formatted - same number of values as keys, then evaluate the line
                if len(values) == len(keys):

                    # Fill in the fields in the entry by setting the values to the appropriate keys.
                    for key in keys:
                        entry[key] = values[keys.index(key)]                                                            

                    # Check if the row is for one of the requested country codes
                    if entry['Country code'] in countries:
                        # If the country name isn't already in the lookup list of country names, then add it
                        if not entry['Country name'] in COUNTRY_NAMES.values():                      
                            # Add the country name to the lookup table using the country code as the key      
                            COUNTRY_NAMES[entry['Country code']] = entry['Country name']

                        # Append the finished entry to the list
                        data.append(entry)
                else:
                    print(f"ERROR: {line}")                    
            # Increment the line counter
            linecount +=1 
    
    # Create dataframe
    df = pd.DataFrame(data)
    
    # Reset the dataframe index (eliminate the old index)
    df.reset_index(drop=True)
    
    return df    


#======================================
#    MAIN LOOP
#======================================

# Extract only the rows that belong to the provided list of country codes
df_names = preprocess_names(DATAFILE,COUNTRY_CODES)

# Loop through the country codes to extract data to create individual csv and xlsx files
for code in COUNTRY_CODES:
    # Create a filter
    filter = df_names['Country code'] == code

    # Retrieve only the rows that match on this filter
    df_final = df_names[filter]

    # Create a filename
    fname = f'lastnames-{COUNTRY_NAMES[code]}'  # Including the country name in the filename
    fname = fname.replace(' ','_')  # Replace spaces with underscores in the filename

    # Export to csv and xlsx
    df_final.to_csv(f'{fname}.csv')
    df_final.to_excel(f'{fname}.xlsx')

