# MA719 Project

This repository implements a data analysis using fetching data from https://infranode.dev about business registrations and deregistrations in the 84 biggest german cities.

## Project file structure

```text
├── all_cities.json         # fetched api data: all available cities 
├── my_functions.py         # the two functions I used during the analysis
├── project.ipynb           # the Jupyter notebook containing the project code
├── raw_api_data.json       # fetched api data: economic information about the available cities 
├── README.md               # this readme file
└── test_my_functions.py    # pytest file with tests for the used functions
```

## Research question and conclusion

Research question: Are the German federal states of the former GDR (East Germany / formerly Soviet-controlled) still economically weaker than the West German
federal states?

If you only consider business registrations and deregistrations then yes! While West German federal states have both more business registrations and deregistrations the balance (delta between both) is also bigger. This means in West Germany more of the registered businesses survive / the amount of healthy businesses is growing faster then in the former GDR. 