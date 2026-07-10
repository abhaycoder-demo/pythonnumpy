import pandas as pd 

                                #   series
# data = [10,20,30,40,50]
# s = pd.Series(data,index=["a","b","c","d","e"])
# print(s) 
# # series is used to find data in form of columns on the axis of index

#                                           dataframe 


# data = {
#     "name": ["abhay","akshay","sachin","saurabh"],
#     "age": [20,21,22,23],
#     "city": ["pune","mumbai","delhi","banglore"]
    
#     }
# df = pd.DataFrame(data)
# print(df)

#                                 read data from csv file
df = pd.read_csv("student_performance.csv")
# print(df.head()) used to print first 5 row in the csv  file
# print(df.tail()) used to print last 5 line in the csv file
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.info)
print(df.describe())
print(df.iloc[30,1])
print(df.isnull().sum())