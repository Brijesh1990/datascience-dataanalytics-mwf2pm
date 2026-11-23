# comma seperated values
# just like a structured data 
# read start 5 data by default 
# import pandas as pd 
# res=pd.read_excel('user_data_100.xlsx')
# print(res) 


# give or view first row of data start 5 rows data
# import pandas as pd 
# res=pd.read_excel('user_data_100.xlsx')
# df=res.head()
# print(df) 


# last 5 data read 
# import pandas as pd 
# res=pd.read_excel('user_data_100.xlsx')
# df=res.tail()
# print(df) 


# read one column data only 
# import pandas as pd 
# res=pd.read_excel('user_data_100.xlsx')
# print(res) 
# # read one column data 
# print(res["full_name"])
# print(res["full_name"][0])


import pandas as pd 
res=pd.read_excel('user_data_100.xlsx')
print(res) 
# give row and column 
print(res.shape)

# print
print(res[["user_id","full_name","username","registration_date"][2]])




