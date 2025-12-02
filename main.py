import pandas as pd
import csv
from datetime import datetime
from data_entry import get_date,get_amount,get_category,get_description
from matplotlib import pyplot as plt

class CSV:
    CSV_FILE ="finance_data.csv"
    FORMAT = "%d-%m-%Y"
    COLUMNS = ["date","amount","category","description"]

    @classmethod
    def intialise_csv(cls):
            try:
                df=pd.read_csv(cls.CSV_FILE)
            except FileNotFoundError:
                df=pd.DataFrame(columns=["date","amount","category","description"])
           
                df.to_csv(cls.CSV_FILE,index=False)

    
    @classmethod
    def add_entry(cls,date,amount,category,description):  
            new_entry={
                "date":date,
                "amount":amount,
                "category":category,
                "description":description
            } 
            with open(cls.CSV_FILE,"a",newline="") as csvfile:
                writer=csv.DictWriter(csvfile,fieldnames=cls.COLUMNS)
                writer.writerow(new_entry)
                print("Entry added Sucessfully")
            
    @classmethod
    def get_transaction(cls,start_date,end_date):
            df=pd.read_csv(cls.CSV_FILE)
            df["date"]=pd.to_datetime(df["date"],format=cls.FORMAT)
            start_date=datetime.strptime(start_date,cls.FORMAT)
            end_date=datetime.strptime(end_date,cls.FORMAT)
            mask =(df["date"]>=start_date) & (df["date"]<=end_date)
            filtered_df=df.loc[mask]
            if filtered_df.empty:
                print("No Transaction Found in the given date range")
            else:
                print(f"Transactions between {start_date.strftime(cls.FORMAT)} to {end_date.strftime(cls.FORMAT)}:")
                print(
                    filtered_df.to_string(index=False,formatters={"date":lambda x:x.strftime(cls.FORMAT)})
                )
                total_income=filtered_df[filtered_df["category"]=="I"]["amount"].sum()
                total_expense=filtered_df[filtered_df["category"]=="E"]["amount"].sum()
                print("\nSummary:")
                print(f"Total Income: ${total_income:.2f}")
                print(f"Total Expense: ${total_expense:.2f}")
                print(f"Netsavings =${total_income-total_expense:.2f}")


def add():
    CSV.intialise_csv()
    date=get_date("Enter the date of transaction or enter for todays date ", allow_default=True)
    amount=get_amount()
    category=get_category()
    description=get_description()
    CSV.add_entry(date,amount,category,description)

def main():
    while True:
        print("\n1. Add Transaction")
        print("2. View Transactions")
        print("3. Exit")
        choice=input("Enter your choice:")
        if choice=="1":
            add()
        elif choice=="2":
            start_date=input("Enter start date (dd-mm-yyyy): ")
            end_date=input("Enter end date (dd-mm-yyyy): ")
            CSV.get_transaction(start_date,end_date)
        elif choice=="3":
            break

if __name__=="__main__":
    main()  


CSV.get_transaction("20-07-2024","20-07-2024")
CSV.intialise_csv()
CSV.add_entry("20-07-2024",100,"Income","Salary")        