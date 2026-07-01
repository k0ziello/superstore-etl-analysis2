import sqlite3
import pandas as pd
from matplotlib import pyplot as plt

dane=pd.read_csv("Sample-Superstore.csv", encoding="latin-1")
kolumny=dane.columns
nowe_kol=[]
for i in kolumny:
    nowe_kolumny=i.lower().replace(' ','_')
    nowe_kol.append(nowe_kolumny)
dane.columns=nowe_kol
dane["profit_margin"]=dane["profit"]/dane["sales"]
def kategoryzuj_marze(marza):
    if marza < 0:
        return "Ujemna"
    elif marza >= 0 and marza <= 0.15:
        return "Niska"
    else:
        return "Wysoka"

dane["margin_category"] = dane["profit_margin"].apply(kategoryzuj_marze)
dane=dane[dane["discount"]==0.0]
dane["order_date"]=pd.to_datetime(dane["order_date"])
connection=sqlite3.connect("exam_superstore.db")
dane.to_sql("clean_transactions", connection, if_exists="replace",index=False)

skumulowany_zysk="SELECT order_date, region, sales, sum(sales) over(PARTITION BY region order by order_date) as 'running_total' FROM clean_transactions where category='Technology'"

drugi_najgorszy_prod="SELECT * FROM (SELECT segment, product_name, SUM(profit) AS total_profit, DENSE_RANK() OVER(PARTITION BY segment ORDER BY SUM(profit) ASC) AS ranking FROM clean_transactions GROUP BY segment, product_name) WHERE ranking = 2"

wysokosc_trans="SELECT CASE when sales<50 then 'Male' when sales>=50 and sales<200 then 'Srednie' else 'Duze' END as kategorie, region, count(sales) as liczba_transkacji from clean_transactions group by region, kategorie order by region asc, liczba_transkacji desc"

dynamika_sprzedazy="SELECT category, strftime('%Y-%m',order_date) as rok_msc, SUM(sales) as obecna_sprz, LAG(sum(sales)) OVER(order by strftime('%Y-%m',order_date)) as poprzedni_msc, SUM(sales)-LAG(sum(sales)) OVER(order by strftime('%Y-%m',order_date)) as roznica from clean_transactions where category='Furniture' group by strftime('%Y-%m',order_date) "

transform_macierzowa="SELECT region, sum(case when category='Furniture' then sales else 0 end) as sprzedaz_furniture, sum(case when category='Office Supplies' then sales else 0 end) as sprzedaz_office_supplies,sum(case when category='Technology' then sales else 0 end) as sprzedaz_technology from clean_transactions group by region"

df_skumulowany_zysk=pd.read_sql(skumulowany_zysk,connection)
df_drugi_najg=pd.read_sql(drugi_najgorszy_prod,connection)
df_wysokosc_trans=pd.read_sql(wysokosc_trans,connection)
df_dynamika_sprzedazy=pd.read_sql(dynamika_sprzedazy,connection)
df_transform_macierzowa=pd.read_sql(transform_macierzowa,connection)
print(df_transform_macierzowa)
df_drugi_najg.plot(kind="bar", title="Produkty krytyczne wg segmentu",color="red", x="product_name",y="total_profit",rot=45)


