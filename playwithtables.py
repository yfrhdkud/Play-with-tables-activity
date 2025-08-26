import sqlite3 as sql
import pandas as pd

database = "database.sqlite"
conn =  sql.connect(database)
print("Opened data successfully")

tables = pd.read_sql("""
  SELECT * FROM sqlite_master WHERE type = 'tables';        
                    """,conn)

print(tables)

matches = pd.read_sql("""
SELECT * FROM Match;
                      """,conn)

print(matches)

MI_wins = pd.read_sql("""
SELECT * FROM Match WHERE Match_winner == 7;
                      """,conn)

print(MI_wins)

MI_S8_S9_wins = pd.read_sql("""
SELECT * FROM Match WHERE Match_winner == 7 AND Season_Id IN (8,9);
                      """,conn)

print(MI_S8_S9_wins)

new_teams = pd.read_sql("""
SELECT * FROM Team WHERE Team_Name LIKE 'De%';
                        """,conn)

print(new_teams)

minmax_margin = pd.read_sql("""
SELECT MIN(Win_Margin), MAX(Win_Margin) FROM Match;
                        """,conn)

print(minmax_margin)