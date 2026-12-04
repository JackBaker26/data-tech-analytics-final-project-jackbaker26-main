import pandas as pd
import numpy as np
from bokeh.plotting import figure, show, output_file
from bokeh.io import save
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from bokeh.models import NumeralTickFormatter


# Data Loading and Cleaning


data_target = pd.read_csv(r"C:\Users\Blazi\.vscode\data-tech-analytics-final-project-jackbaker26-main\target.csv", encoding="latin-1")
print('Duplicated values in data_target:', data_target.duplicated().sum())
print('Missing values in data_target:', data_target.isnull().sum().sum())
print('Length of data_target:', len(data_target))

data_grocery = pd.read_csv(r"C:\Users\Blazi\.vscode\data-tech-analytics-final-project-jackbaker26-main\Grocery Products Purchase.csv")
data_grocery = data_grocery.drop_duplicates()
print('Duplicated values in data_grocery:', data_grocery.duplicated().sum())
print('Missing values in data_grocery:', data_grocery.isnull().sum().sum())
print('Length of data_grocery:', len(data_grocery))

data_walmart = pd.read_csv(r"C:\Users\Blazi\.vscode\data-tech-analytics-final-project-jackbaker26-main\Walmart.csv")
print('Duplicated values in data_walmart:', data_walmart.duplicated().sum())
print('Missing values in data_walmart:', data_walmart.isnull().sum().sum())
print('Length of data_walmart:', len(data_walmart))

data_supermart = pd.read_csv(r"C:\Users\Blazi\.vscode\data-tech-analytics-final-project-jackbaker26-main\Supermart Grocery Sales - Retail Analytics Dataset.csv")
data_supermart = data_supermart.drop_duplicates()
print('Duplicated values in data_supermart:', data_supermart.duplicated().sum())
print('Missing values in data_supermart:', data_supermart.isnull().sum().sum())
print('Length of data_supermart:', len(data_supermart))

# In this section i did some simple data cleaning and exploration. I checked for duplicates, missing values, and the length of the dataset. This is a crucial step in any data analysis project to ensure the quality and integrity of the data before proceeding with further analysis or modeling.


# this gave me some perspective that the first two datasets aern't sufficient for this project. The first dataset is too small and the second dataset is too messy. The third dataset is the most suitable for this project as it has a good amount of data and is relatively clean.
counts = data_supermart['Region'].value_counts().reset_index()
counts.columns = ['Region', 'Count']
p = figure(
    x_range=counts['Region'].tolist(),
    x_axis_label='Region',
    y_axis_label='Count',
    width=800,
    height=400,
    title="Region Counts",
    tools="pan,wheel_zoom,box_zoom,reset,save"

)
p.vbar(x=counts['Region'], top=counts['Count'], width=0.9)
output_file("region_counts.html")
show(p)

counts2 = data_supermart['Category'].value_counts().reset_index()   
counts2.columns = ['Category', 'Count']
p2 = figure(
    x_range=counts2['Category'].tolist(),
    x_axis_label='Category',
    y_axis_label='Count',
    width=800,
    height=400,
    title="Category Counts",
    tools="pan,wheel_zoom,box_zoom,reset,save"
)
p2.vbar(x=counts2['Category'], top=counts2['Count'], width=0.9)
output_file("category_counts.html")
show(p2)

counts3 = data_supermart['City'].value_counts().reset_index()
counts3.columns = ['City', 'Count']
p3 = figure(
    x_range=counts3['City'].tolist(),
    x_axis_label='City',
    y_axis_label='Count',
    width=1400,
    height=400,
    title="City Counts",
    tools="pan,wheel_zoom,box_zoom,reset,save"
)
p3.vbar(x=counts3['City'], top=counts3['Count'], width=0.9)
p3.xaxis.major_label_orientation = 1.2
output_file("city_counts.html")
show(p3)

counts4 = data_supermart['Sub Category'].value_counts().reset_index()
counts4.columns = ['Sub Category', 'Count']
p4 = figure(
    x_range=counts4['Sub Category'].tolist(),
    x_axis_label='Sub Category',
    y_axis_label='Count',
    width=1400,
    height=400,
    title="Sub Category Counts",
    tools="pan,wheel_zoom,box_zoom,reset,save"
)
p4.vbar(x=counts4['Sub Category'], top=counts4['Count'], width=0.9)
p4.xaxis.major_label_orientation = 1.2  
output_file("sub_category_counts.html")
show(p4)

# Feedback given to me has highlighted that some of my datasets were bad. From past assignment troubles I've readjusted how i code these datasets and are a bit more proud of myself. I feel more confident in it and feel ive done better during this assignment. I think i will also need to improve some things and get more datasets in the future of this project.


# Checkpoint 3 work

unemployment = data_walmart['Unemployment'].value_counts().reset_index()
unemployment.columns = ['Unemployment', 'Weekly_Sales']
p5 = figure(
    x_axis_label='Unemployment',
    y_axis_label='Weekly Sales',
    width=800, height=400,
    title="Weekly Sales vs Unemployment",
    tools="pan,wheel_zoom,box_zoom,reset,save"
)
p5.scatter(x=data_walmart['Unemployment'], y=data_walmart['Weekly_Sales'], size=4, color="navy", alpha=0.5)
p5.yaxis[0].formatter = NumeralTickFormatter(format="0,0")
output_file("unemployment.html")
show(p5)

holidaysales = (
    data_walmart.groupby('Holiday_Flag')['Weekly_Sales']
      .mean()                     
      .reset_index()
)
p6 = figure(
    x_axis_label='Holiday_Flag',
    y_axis_label='Weekly Sales',
    width=800, height=400,
    title="Average Weekly Sales by Holiday Flag",
    tools="pan,wheel_zoom,box_zoom,reset,save"
)
p6.vbar(x='Holiday_Flag', top='Weekly_Sales', width=0.6, source=holidaysales)
p6.xaxis.major_label_overrides = {0: "No Holiday", 1: "Holiday"}  
p6.xaxis.ticker = [0, 1]
p6.yaxis[0].formatter = NumeralTickFormatter(format="0,0")
output_file("holidaysales.html")
show(p6)

p7 = figure(
    x_axis_label='Temperature',
    y_axis_label='Weekly Sales',
    width=800, height=400,
    title="Weekly Sales vs Temperature",
    tools="pan,wheel_zoom,box_zoom,reset,save"
)
p7.scatter(x=data_walmart['Temperature'], y=data_walmart['Weekly_Sales'], size=4, color="navy", alpha=0.5)
p7.yaxis[0].formatter = NumeralTickFormatter(format="0,0")
output_file("temperature.html")
show(p7)

p8 = figure(
    x_axis_label='Fuel Price',
    y_axis_label='Weekly Sales',
    width=800, height=400,
    title="Weekly Sales vs Fuel Price",
    tools="pan,wheel_zoom,box_zoom,reset,save"
)
p8.scatter(x=data_walmart['Fuel_Price'], y=data_walmart['Weekly_Sales'], size=4, color="navy", alpha=0.5)
p8.yaxis[0].formatter = NumeralTickFormatter(format="0,0")
output_file("fuel_price.html")
show(p8)

data_walmart['Date'] = pd.to_datetime(data_walmart['Date'], dayfirst=True)


X = data_walmart.drop(columns=['Weekly_Sales'])
y = data_walmart['Weekly_Sales']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

numeric_features = ['Temperature', 'Fuel_Price', 'CPI', 'Unemployment']
categorical_features = ['Holiday_Flag', 'Store']

categorical_transformer = OneHotEncoder(drop='first')
numeric_transformer = Pipeline(steps=[('scaler', StandardScaler())])
preprocessor = ColumnTransformer(
    transformers=[
        ('num', numeric_transformer, numeric_features),
        ('cat', categorical_transformer, categorical_features)
    ]
)

lr_model = Pipeline(steps=[('preprocessor', preprocessor),
                           ('regressor', LinearRegression())])

lr_model.fit(X_train, y_train)
predictions = lr_model.predict(X_test)
print("Predictions:", predictions[:10])

Mean_Squared_Error = mean_squared_error(y_test, predictions)
R_Squared = r2_score(y_test, predictions)
Root_Mean_Squared_Error = np.sqrt(Mean_Squared_Error)
Mean_Absolute_Error = mean_absolute_error(y_test, predictions)

print("Mean Absolute Error:", Mean_Absolute_Error)
print("Mean Squared Error:", Mean_Squared_Error)
print("Root Mean Squared Error:", Root_Mean_Squared_Error)
print("R-squared:", R_Squared)