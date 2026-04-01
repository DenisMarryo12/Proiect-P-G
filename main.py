from sqlalchemy import create_engine,Column,Integer,String,Sequence,text
from sqlalchemy.orm import declarative_base

engine=create_engine("mssql+pyodbc://DESKTOP-39T3Q5D/PROIECT?driver=ODBC+Driver+17+for+SQL+Server")
connection=engine.connect()
print(connection)
result=connection.execute(text("SELECT * from Countries"))
for row in result:
    print(row)



# commmmmm
