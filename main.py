import tkinter as tk
import random as r
import string
import pandas
LETTERS=['a','b','c','d','e','f','g','h','i','j','k','l','i','n','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
SPECIAL=['!','@','#','$','%','^','&','*']
NUMBERS=[1,2,3,4,5,6,7,8,9,0]

#------------writing to a file code-------------
website_list=[]
email_list=[]
password_list=[]
def write_file():


    a=website_entry.get()
    b=email_entry.get()
    c=password_entry.get()

    website_list.append(a)
    email_list.append(b)
    password_list.append(c)

    data={"Website":website_list,
          "Email":email_list,
          "Passwords":password_list}
    global df
    df=pandas.DataFrame(data)
    print(df)


#------------Password generation-----------------------------

def generate_password():
    num = r.randint(6, 20)  # total password length
    while True:
        l_num = r.randint(0, num)
        s_num = r.randint(0, num)
        n_num = r.randint(0, num)
        if (l_num + s_num + n_num) <= num:
            break

    # Fill password with characters
    password_temp = []
    for _ in range(l_num):
        password_temp.append(r.choice(LETTERS))
    for _ in range(s_num):
        password_temp.append(r.choice(SPECIAL))
    for _ in range(n_num):
        password_temp.append(r.choice(NUMBERS))

    # If total characters < num, fill remaining with letters (or any category)
    while len(password_temp) < num:
        password_temp.append(r.choice(LETTERS))

    # Shuffle to mix characters
    r.shuffle(password_temp)

    # Return as string
    return(password_temp)

def enter_password(password):
    password_entry.insert(password)


#--------UI SETUP -----------

window=tk.Tk()
window.title("Password Manager")
window.config(padx=20,pady=20)
logo_img=tk.PhotoImage(file="logo.png")
canvas=tk.Canvas(width=200,height=200)
canvas.create_image(100,100,image=logo_img,)
canvas.grid(row=0,column=1)

#adding of the widgets
website_label=tk.Label(text="Website")
website_label.grid(row=1,column=0)

website_entry=tk.Entry(width=60)
website_entry.grid(row=1,column=1,columnspan=2)

email_username_label=tk.Label(text="Email/Username")
email_username_label.grid(row=2,column=0)

email_entry=tk.Entry(width=60)
email_entry.grid(row=2,column=1,columnspan=2)
email_entry.insert(index=0,string="xyz@gmail.com")

password_label=tk.Label(text="Password:")
password_label.grid(row=3,column=0)
password_entry=tk.Entry(width=21)
password_entry.grid(row=3,column=1,columnspan=1)

generate_password_button=tk.Button(text="Generate Password",width=36,command=generate_password)
generate_password_button.grid(row=3,column=2)


add_button=tk.Button(text="Add Password",command=write_file)
add_button.grid(row=4,column=1)



window.mainloop()


