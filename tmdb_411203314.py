import requests
import json
import tkinter as tk

root = tk.Tk()
root.title ('The Movie DataBase')
root.geometry ('500x500')

label_movie = tk.Label(root, text='Movie ID')
label_movie.pack(pady=(15,5))
entry_movie = tk.Entry(root, width= 25)
entry_movie.pack()

show_variable = tk.StringVar()
show_area = tk.Label(root,
                     textvariable = show_variable,
                     font = ('Helvetica', 12), 
                     bg = 'lightyellow', 
                     wraplength=380, 
                     justify ='left')
show_area.pack(pady=20, padx=10, fill='both', expand=True)


api_key = '3bade70ebebb4ebeeaff6125aa8b9653'


def print_movie():
    movie_id =entry_movie.get()
    print('Movie ID = ', movie_id)
    print('-'*30)

button_print = tk.Button(root, text = 'Print', command = print_movie)
button_print.pack(pady = 15)


def print_revenue():
    movie_id =entry_movie.get()
    url = f'https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}'
    response = requests.get(url)
    data = response.json()
    revenue_value = data.get('revenue')
    print('Revenue = ', revenue_value)
    print('-'*30)
    show_variable.set(revenue_value)

button_revenue = tk.Button(root, text='Revenue', command=print_revenue)
button_revenue.pack(pady=15)

# print(response)
# data = response.json() # .json > python readable file / dict
# # print(data, type(data))
# trial = data.get('adult')
# print (trial)



url = "https://api.themoviedb.org/3/genre/movie/list?language=en"

headers = {
    "accept": "application/json",
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiIzYmFkZTcwZWJlYmI0ZWJlZWFmZjYxMjVhYThiOTY1MyIsIm5iZiI6MTc2MjM5NDAxMS4xMTY5OTk5LCJzdWIiOiI2OTBiZmY5YmE4YjkwMzllOTA5MzUwNGYiLCJzY29wZXMiOlsiYXBpX3JlYWQiXSwidmVyc2lvbiI6MX0.hAby_5-uSv_uM4C2qMyCtftJsivFrHjEwQ4R3yReRtM"
}

response = requests.get(url, headers=headers)

print(response.text)



url = "https://api.themoviedb.org/3/find/external_id?external_source="

headers = {
    "accept": "application/json",
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiIzYmFkZTcwZWJlYmI0ZWJlZWFmZjYxMjVhYThiOTY1MyIsIm5iZiI6MTc2MjM5NDAxMS4xMTY5OTk5LCJzdWIiOiI2OTBiZmY5YmE4YjkwMzllOTA5MzUwNGYiLCJzY29wZXMiOlsiYXBpX3JlYWQiXSwidmVyc2lvbiI6MX0.hAby_5-uSv_uM4C2qMyCtftJsivFrHjEwQ4R3yReRtM"
}

response = requests.get(url, headers=headers)

print(response.text)


root.mainloop()