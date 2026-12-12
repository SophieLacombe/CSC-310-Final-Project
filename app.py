import tkinter as tk
from tkinter import ttk
import warnings
import joblib

'''This file does not import pandas (so that anyone else running this file does not have to dowload the library).This means that user inputs are not passed to the model in a dataframe. This causes a warning to be displayed since feature names are not provided. The model still works and can take user inputs. The only real 'danger' is that arguments could be passed to the model in the wrong order. Since the scope of this project is rather small this is not a major issue as the argument order can be maintained manually. The code below stops this specific warning from appearing every tme the code is run.'''
warnings.filterwarnings(
    "ignore",
    message="X does not have valid feature names"
)

#Load the model and predictors in
model = joblib.load("house_price_model.pkl")
predictors = joblib.load("predictors.pkl")

#Predictor order: ['bedrooms', 'bathrooms', 'sqft_living', 'sqft_lot', 'floors', 'yr_built', 'lat', 'long', 'sqft_basement', 'waterfront', 'renovated', 'view', 'condition', 'grade']

def initializePredictors():
    data = {}
    for p in predictors:
        data[p]=None
   
    return data

#Get user data and check for invalid inputs
def getUserData(data):
    if bedrooms_entry.get().isdigit():
        data['bedrooms'] = int(bedrooms_entry.get())
    else:
        return "Please enter a positive whole number for bedrooms"

    try:
        bathrooms = float(bathrooms_entry.get())
        if bathrooms>0 and bathrooms%.25==0:
            data['bathrooms']=bathrooms
        else:
            return "Please enter a positive quarter-integer for bathrooms"
    except:
        return "Please enter a positive quarter-integer for bathrooms"

    try:
        sqft_living = float(sqft_living_entry.get())
        if sqft_living>0:
            data['sqft_living']=sqft_living
        else:
            return "Please enter a positive number for living area square footage"
    except:
        return "Please enter a positive number for living area square footage"

    try:
        sqft_lot = float(sqft_lot_entry.get())
        if sqft_lot>0:
            data['sqft_lot']=sqft_lot
        else:
            return "Please enter a positive number for lot square footage"
    except:
        return "Please enter a positive number for lot square footage"

    try:
        sqft_basement = float(sqft_basement_entry.get())
        if sqft_basement>=0:
            data['sqft_basement']=sqft_basement
        else:
            return "Please enter a positive number for basement square footage"
    except:
        return "Please enter a positive number for basement square footage"
    
    try:
        floors = float(floors_entry.get())
        if floors>0 and floors%.5==0:
            data['floors']=floors
        else:
            return "Please enter a positive half-integer for floors"
    except:
        return "Please enter a positive half-integer for floors"

    if yr_built_entry.get().isdigit():
        data['yr_built'] = int(yr_built_entry.get())
    else:
        return "Please enter a positive whole number for year built"

    '''try:
        data['lat'] = float(lat_entry.get())
    except:
        return "Please enter a valid latitude"

    try:
        data['long'] = float(long_entry.get())
    except:
        return "Please enter a valid longitude"'''
    
    data['waterfront'] = int(waterfront_entry.get())  # 1 if checked, 0 if unchecked
    data['renovated'] = int(renovated_entry.get())
    data['view'] = view_slider.get()
    data['condition'] = condition_slider.get()
    data['grade'] = grade_slider.get()

    return data

#Convert the user input data into a list in the correct order to be processed by the model
def format_data(data):
    formatted = []
    for p in predictors:
        formatted.append(p)

    for i in range(len(formatted)):
        input = data[formatted[i]]
        formatted[i] = input

    two_d = []
    two_d.append(formatted)
    return two_d


#Function that runs when predict button is clicked
def predict_price():
    new_data = initializePredictors()
    
    user_data = getUserData(new_data)

    if type(user_data) == str:
        result_label.config(
            text=f"{user_data}"
        )
        return
    


    formatted_user_data = format_data(user_data)

    if None in formatted_user_data:
        result_label.config(
            text=f"Please fill all input fields"
        )
        return

    price = model.predict(formatted_user_data)[0]

    if price<1000:
        result_label.config(
                    text=f"House is not sellable\n"
                    f"Model predicted: ${price:,.2f}"
                )
    else:
        result_label.config(
            text=f"Predicted price:\n"
                f"${price:,.2f}"
        )

#Create window
root = tk.Tk()
root.title("House Price Predictor")
root.geometry("500x400")

# Main container
container = tk.Frame(root)
container.pack(fill="both", expand=True)

# Canvas and scrollbar
canvas = tk.Canvas(container)
scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)

scrollable_frame = tk.Frame(canvas)

# Update scroll region whenever frame size changes
scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

#Title
title_label = tk.Label(
    scrollable_frame,
    text="House Price Predictor",
    font=("Arial", 20, "bold")
)
title_label.pack(pady=20)

#Input frame
input_frame = tk.Frame(scrollable_frame)
input_frame.pack(pady=10)

#Bedrooms
tk.Label(input_frame, text="Bedrooms:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
bedrooms_entry = tk.Entry(input_frame)
bedrooms_entry.grid(row=0, column=1, padx=10, pady=5)

#Bathrooms
tk.Label(input_frame, text="Bathrooms:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
bathrooms_entry = tk.Entry(input_frame)
bathrooms_entry.grid(row=1, column=1, padx=10, pady=5)

#Square Footage Living
tk.Label(input_frame, text="Living Area Square Footage:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
sqft_living_entry = tk.Entry(input_frame)
sqft_living_entry.grid(row=2, column=1, padx=10, pady=5)

#Square Footage Lot
tk.Label(input_frame, text="Lot Square Footage:").grid(row=3, column=0, padx=10, pady=5, sticky="e")
sqft_lot_entry = tk.Entry(input_frame)
sqft_lot_entry.grid(row=3, column=1, padx=10, pady=5)

#Square Footage Basement
tk.Label(input_frame, text="Basement Square Footage:").grid(row=4, column=0, padx=10, pady=5, sticky="e")
sqft_basement_entry = tk.Entry(input_frame)
sqft_basement_entry.grid(row=4, column=1, padx=10, pady=5)

#Floors
tk.Label(input_frame, text="Number of Floors:").grid(row=5, column=0, padx=10, pady=5, sticky="e")
floors_entry = tk.Entry(input_frame)
floors_entry.grid(row=5, column=1, padx=10, pady=5)

#Year Built
tk.Label(input_frame, text="Year Built:").grid(row=6, column=0, padx=10, pady=5, sticky="e")
yr_built_entry = tk.Entry(input_frame)
yr_built_entry.grid(row=6, column=1, padx=10, pady=5)

#Latitude
'''tk.Label(input_frame, text="Latitude:").grid(row=7, column=0, padx=10, pady=5, sticky="e")
lat_entry = tk.Entry(input_frame)
lat_entry.grid(row=7, column=1, padx=10, pady=5)'''

#Longitude
'''tk.Label(input_frame, text="Longitude:").grid(row=8, column=0, padx=10, pady=5, sticky="e")
long_entry = tk.Entry(input_frame)
long_entry.grid(row=8, column=1, padx=10, pady=5)'''

#Waterfront
waterfront_entry = tk.BooleanVar()

tk.Label(input_frame, text="Waterfront:").grid(
    row=9, column=0, padx=10, pady=5, sticky="e"
)

waterfront_checkbox = tk.Checkbutton(
    input_frame,
    text="Yes",
    variable=waterfront_entry
)
waterfront_checkbox.grid(row=9, column=1, padx=10, pady=5, sticky="w")

#Renovated
renovated_entry = tk.BooleanVar()

tk.Label(input_frame, text="Renovated:").grid(
    row=10, column=0, padx=10, pady=5, sticky="e"
)

renovated_checkbox = tk.Checkbutton(
    input_frame,
    text="Yes",
    variable=renovated_entry
)
renovated_checkbox.grid(row=10, column=1, padx=10, pady=5, sticky="w")

#View
tk.Label(input_frame, text="View:").grid(
    row=11, column=0, padx=10, pady=5, sticky="e"
)

view_slider_frame = tk.Frame(input_frame)
view_slider_frame.grid(row=11, column=1, padx=10, pady=5)

tk.Label(view_slider_frame, text="Poor").pack(side="left")

view_slider = tk.Scale(
    view_slider_frame,
    from_=0,
    to=4,
    orient="horizontal",
    showvalue=False
)
view_slider.pack(side="left")

tk.Label(view_slider_frame, text="Excellent").pack(side="left")

#Condition
tk.Label(input_frame, text="Condition:").grid(
    row=12, column=0, padx=10, pady=5, sticky="e"
)

condition_slider_frame = tk.Frame(input_frame)
condition_slider_frame.grid(row=12, column=1, padx=10, pady=5)

tk.Label(condition_slider_frame, text="Poor").pack(side="left")

condition_slider = tk.Scale(
    condition_slider_frame,
    from_=1,
    to=5,
    orient="horizontal",
    showvalue=False
)
condition_slider.pack(side="left")

tk.Label(condition_slider_frame, text="Excellent").pack(side="left")

#Grade
tk.Label(input_frame, text="Overall Grade:").grid(
    row=13, column=0, padx=10, pady=5, sticky="e"
)

grade_slider_frame = tk.Frame(input_frame)
grade_slider_frame.grid(row=13, column=1, padx=10, pady=5)

tk.Label(grade_slider_frame, text="Poor").pack(side="left")

grade_slider = tk.Scale(
    grade_slider_frame,
    from_=1,
    to=13,
    orient="horizontal",
    showvalue=False
)
grade_slider.pack(side="left")

tk.Label(grade_slider_frame, text="Excellent").pack(side="left")

#Predict button
predict_button = ttk.Button(
    scrollable_frame,
    text="Predict Price",
    command=predict_price
)
predict_button.pack(pady=20)

# Result area
result_label = tk.Label(
    root,
    text="Enter house information and click Predict",
    font=("Arial", 12)
)
result_label.pack(pady=20)

root.mainloop()