# Banty Sahoo
import pandas as pd

#		for reading csv file
df_csv = pd.read_csv('customer.csv')
print("CSV File Data:")
print(df_csv)
#		for reading exel file
df_excel = pd.read_excel('customer.xlsx')
print("Excel File Data:")
print(df_excel)
#	dsiplay complete data frame
print("Complete DataFrame:")
print(df_csv)

#	display first five rows
print("First 5 Rows:")
print(df_csv.head())
#		last five rows
print("Last 5 Rows:")
print(df_csv.tail())
#		last 2rows
print("Last 2 Rows:")
print(df_csv.tail(2))
#	dsiplay information
print("DataFrame Info:")
print(df_csv.info())

#	display summary
print("Statistical Summary:")
print(df_csv.describe())
