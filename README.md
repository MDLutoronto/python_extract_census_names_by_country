# Extracting Last Names Data from Census.Name 

The last names dataset from Census.Name is very large and will not open using Excel. If you need only the data pertaining to a particular country or a set of countries, you can use this Python script to extract and save out each requested country.

## Datafile Format

The data file contains the following columns:

| Name | Name ASCII | Country code | Country name | Continent | Official | Gender | Country Rank | Frequency | Frequency source | Quality | Script | Cumulative percentage |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|

## File
The dataset can be downloaded from Borealis [here](https://borealisdata.ca/dataset.xhtml?persistentId=doi:10.5683/SP4/V11M20)

## Scripts
[name_census_extraction.py](https://github.com/MDLutoronto/python_extract_census_names_by_country/blob/main/name_census_extraction.py) - Used to extract name data of a country or list of countries from lastname-world.csv

