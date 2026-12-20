# AccuKnox Python Assessment 

## what's inside 

* [problem1.py](problem1.py): this problem all about how i got data from a public api https://openlibrary.org/subjects/cybersecurity.json?limit=15 represented the data in json format created a database called books.db  and stored the data
  inside the database then i checked to see how the data printed to make sure no errors

* [problem2.py](problem2.py): so in this problem what i did was created a json file called score and added it to my github then i viewed the data using raw
  and copied the url then i wrote the python code to get the data from the raw url and i used matplotlib to find the average and
  did some comparison in a bar chart

* [problem3.py](problem3.py): in this problem i created a new list of data and stored it in a file called users.csv after that i created the a database called users.db then i read the inputted data from the csv file and
  inserted into the database column name and email and then i selected all the data in the database then i fetched all and printed
* Most Complex Python Code: https://github.com/devm8tree/GoldBotPro/blob/main/GoldBotPro.py

* Most Complex Database Code: https://github.com/devm8tree/kratius-security-lab/blob/main/SUPABASE_SETUP.sql (just updated and pushed with all 4 tables, RLS policies, composite indexes, auth.users trigger, and SECURITY DEFINER RPC functions!)

  ## Assumptions

  * Problem1: No API Url was given so i had to choose a public Open Library API (with no key need), actually the defaulted missing author is Unknown and i used UNIQUE(title, author) + ? placeholders to avoid duplicates and SQLinjection

  * Problem2: No Student Scores data or Api was given so i hosted a simple one called scores.json on GitHub Raw so it can be ran without the need of local server

  * Problem3: if the users.csv doesnt exist the script will automatically create one emails are in lowercase and blank/invalid rows are automatically skipped and also the UNIQUE prevent duplicate users
 

  ## How to Run

  ```bash
  pip install -r requirements.txt 
  python problem1.py 
  problem2.py
  problem3.py 
  ```
