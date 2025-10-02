from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
con1 = mysql.connector.connect(host='localhost', user='root', password='', database='flight')

w=Tk()

def aircraft():
    a=Toplevel(w)
    a.geometry('1080x720')
    a.title("AIRCRAFT DETAILS")

    def save_flight_info():
        con2 = con1.cursor()
        a1=ent1.get()
        a2=ent2.get()
        a3=ent3.get()
        a4=ent4.get()
        a5=ent5.get()
        a6=ent6.get()
        a7=ent7.get()
        a8=ent8.get()

        query = 'Insert into Flight_Info(Flight_Name,AirCraft_Name,S_Place,D_Place, Arrival_Time,Departure_Time,Capacity,TVL_Expense ) values (%s,%s,%s,%s,%s,%s,%s,%s)'
        print('SUCCESSFULLY SAVED')
        con2.execute(query, (a1,a2,a3,a4,a5,a6,a7,a8))
        con1.commit()

    def clear():
        ent1.delete(0, END)
        ent2.delete(0, END)
        ent3.delete(0, END)
        ent4.delete(0, END)
        ent5.delete(0, END)
        ent6.delete(0, END)
        ent7.delete(0, END)
        ent8.delete(0, END)

    lab11=Label(a,text='AIRCRAFT DETAILS',font=('arial',25,'bold'),bg='dark blue',fg='white',highlightbackground='dark blue')
    lab11.pack(fill='x',ipady=20)
    lab12=Label(a,text="Flight Number : ",font=('arial',15,'bold'),bg='dark blue',fg='white')
    lab12.place(x=50,y=200,width=200)
    lab13 = Label(a, text="AirCraft Name : ", font=('arial', 15, 'bold'), bg='dark blue', fg='white')
    lab13.place(x=600, y=200,width=200)
    lab14 = Label(a, text="S_Place : ", font=('arial', 15, 'bold'), bg='dark blue', fg='white')
    lab14.place(x=50, y=300,width=200)
    lab15 = Label(a, text="D_Place : ", font=('arial', 15, 'bold'), bg='dark blue', fg='white')
    lab15.place(x=600, y=300,width=200)
    lab16 = Label(a, text="Arrival Time : ", font=('arial', 15, 'bold'), bg='dark blue', fg='white')
    lab16.place(x=50, y=400,width=200)
    lab17 = Label(a, text="Departure Time : ", font=('arial', 15, 'bold'), bg='dark blue', fg='white')
    lab17.place(x=600, y=400,width=200)
    lab18 = Label(a, text="Capacity  : ", font=('arial', 15, 'bold'), bg='dark blue', fg='white')
    lab18.place(x=50, y=500,width=200)
    lab19 = Label(a, text="Tvl_Expenses : ", font=('arial', 15, 'bold'), bg='dark blue', fg='white')
    lab19.place(x=600, y=500,width=200)

    ent1=Entry(a,font=('Arial',15,'bold'),bg='white')
    ent1.place(x=300,y=200)
    ent2=Entry(a,font=('Arial',15,'bold'),bg='white')
    ent2.place(x=850, y=200)
    ent3=Entry(a,font=('Arial',15,'bold'),bg='white')
    ent3.place(x=300,y=300)
    ent4=Entry(a,font=('Arial',15,'bold'),bg='white')
    ent4.place(x=850, y=300)
    ent5=Entry(a,font=('Arial',15,'bold'),bg='white')
    ent5.place(x=300,y=400)
    ent6=Entry(a,font=('Arial',15,'bold'),bg='white')
    ent6.place(x=850, y=400)
    ent7=Entry(a,font=('Arial',15,'bold'),bg='white')
    ent7.place(x=300,y=500)
    ent8=Entry(a,font=('Arial',15,'bold'),bg='white')
    ent8.place(x=850, y=500)

    bt11=Button(a,text="SUBMIT",font=('Arial',20,'bold'),bg='Dark Green',fg='white',command=save_flight_info)
    bt11.place(x=400,y=600)
    bt12=Button(a,text="CLEAR",font=('Arial',20,'bold'),bg='Red',fg='white',command=clear)
    bt12.place(x=600,y=600)

    a.configure(background='light blue')
def search_flight():
    b=Toplevel(w)
    b.geometry('1080x720')
    b.title("SEARCH FLIGHTS")

    def sub():
        c=Toplevel(w)
        c.configure(background='light blue')

        lab31=Label(c,text="FLIGHT LIST",font=('arial',25,'bold'),bg='dark blue',fg='white')
        lab31.pack(fill='x',ipady=20)
        con3 = con1.cursor()

        b1=cb1.get()
        b2=cb2.get()

        sql = "select * from flight_info where S_Place = %s and D_Place = %s"

        con3.execute(sql, (b1, b2))

        my_result = con3.fetchall()

        cols = ("Flight_Name", "AirCraft_Name", "S_Place", "D_Place",
                "Arrival_Time", "Departure_Time", "Capacity", "TVL_Expense")

        tree = ttk.Treeview(c, columns=cols, show="headings")

        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=150, anchor=CENTER)

        style = ttk.Style()
        style.configure("Treeview.Heading", font=("Arial", 14, "bold"))
        style.configure("Treeview", font=("Arial", 13), rowheight=35)

        tree.pack(fill=BOTH, expand=True, padx=20, pady=20)
        # if my_result:
        #     for row in my_result:
        #         tree.insert("", END, values=row)
        # else:
        #     messagebox.showinfo("No Flights", "No flights found for this route!")


        check_vars = []
        if my_result:
            for i, row in enumerate(my_result):
                var = BooleanVar()
                check_vars.append(var)

                tree.insert("", END, values=("☐",) + row, tags=(f"row{i}",))

                # Toggle checkbox on click
                def toggle(event, r=i):
                    current = check_vars[r].get()
                    check_vars[r].set(not current)

                    new_value = "☑" if check_vars[r].get() else "☐"
                    vals = list(tree.item(tree.get_children()[r], "values"))
                    vals[0] = new_value
                    tree.item(tree.get_children()[r], values=vals)

                tree.tag_bind(f"row{i}", "<Button-1>", toggle)

        else:
            messagebox.showinfo("No Flights", f"No flights found for {b1} → {b2}")

        # def proceed_booking():
        #     selected = []
        #     for i, row in enumerate(my_result):
        #         if check_vars[i].get():
        #             selected.append(row)
        #
        #     if not selected:
        #         messagebox.showwarning("No Selection", "Please select at least one flight!")
        #     else:
        #         messagebox.showinfo("Booking", f"You selected: {selected}")

        def proceed_booking():
            selected = []
            for i, row in enumerate(my_result):
                if check_vars[i].get():
                    selected.append(row)

            if not selected:
                messagebox.showwarning("No Selection", "Please select at least one flight!")
            else:
                    # Passenger details form window
                p = Toplevel(w)
                p.geometry('1080x720')
                p.configure(background='light blue')
                p.title("Passenger Details")

                Label(p, text="Passenger Details", font=("arial", 25, "bold"),
                          bg="dark blue", fg="white").pack(fill="x", ipady=20)

                Label(p, text="Name : ", font=("arial", 15, "bold"),
                          bg="dark blue", fg="white").place(x=100, y=200, width=200)
                ent_name = Entry(p, font=("Arial", 15, "bold"), bg="white")
                ent_name.place(x=350, y=200)

                Label(p, text="Age : ", font=("arial", 15, "bold"),
                          bg="dark blue", fg="white").place(x=100, y=270, width=200)
                ent_age = Entry(p, font=("Arial", 15, "bold"), bg="white")
                ent_age.place(x=350, y=270)

                Label(p, text="Gender : ", font=("arial", 15, "bold"),
                          bg="dark blue", fg="white").place(x=100, y=340, width=200)
                ent_gender = Entry(p, font=("Arial", 15, "bold"), bg="white")
                ent_gender.place(x=350, y=340)

                Label(p, text="No. of Travellers : ", font=("arial", 15, "bold"),
                          bg="dark blue", fg="white").place(x=100, y=410, width=200)
                sp_travellers = Spinbox(p, from_=1, to=10, font=("Arial", 15, "bold"), width=5)
                sp_travellers.place(x=350, y=410)

                def confirm_details():
                    name = ent_name.get()
                    age = ent_age.get()
                    gender = ent_gender.get()
                    travellers = int(sp_travellers.get())
                    flight = selected[0]  # only first flight if multiple

                    # Generate seat numbers starting from 3
                    seat_numbers = ", ".join(str(i) for i in range(3, 3 + travellers))

                    # Calculate fare
                    total_fare = travellers * int(flight[7])

                    # Reservation Slip + Ticket Window
                    r = Toplevel(w)
                    r.geometry("1080x720")
                    r.configure(background="white")
                    r.title("Reservation & Ticket")

                    Label(r, text="Reservation Slip", font=("arial", 15, "bold")).pack(anchor="w", pady=5)
                    Label(r, text="Air-Goes International Airlines", font=("arial", 12)).pack(anchor="center")

                    frame1 = Frame(r, bd=2, relief="solid")
                    frame1.pack(fill="x", padx=10, pady=10)

                    info = f"""
                    PNR number : 112345        Flight Number : {flight[0]}
                    Status     : C             Aircraft      : {flight[1]}
                    Seat Number: {seat_numbers}
                    Date of journey: 12/02/98
                    From       : {flight[2]}   To            : {flight[3]}
                    Name       : {name}        Age           : {age}
                    Contact No : 556666        Fare          : Rs.{total_fare}
                    """
                    Label(frame1, text=info, font=("arial", 12), justify="left").pack(anchor="w")

                    Label(r, text="Passenger Ticket", font=("arial", 15, "bold")).pack(anchor="w", pady=5)
                    Label(r, text="Air-Goes International Airlines", font=("arial", 12)).pack(anchor="center")

                    frame2 = Frame(r, bd=2, relief="solid")
                    frame2.pack(fill="x", padx=10, pady=10)

                    info2 = f"""
                    Ticket number : 2345        Date of issue : 16/02/98
                    From : {flight[2]}          To : {flight[3]}
                    Name : {name} ({gender})    Fare : Rs.{total_fare}
                    """
                    Label(frame2, text=info2, font=("arial", 12), justify="left").pack(anchor="w")

            Button(p, text="Confirm", font=("Arial", 18, "bold"),
                           bg="green", fg="white", command=confirm_details).place(x=400, y=550)

        Button(c, text="Proceed with Booking", font=("Arial", 14, "bold"),
               bg="green", fg="white", command=proceed_booking).pack(pady=10)
        c.geometry('1080x720')
    def clear_1():
        cb1.set("")
        cb2.set("")


    lab21=Label(b,text='Search Flights',font=('arial',25,'bold'),bg='dark blue',fg='white')
    lab21.pack(fill='x',ipady=20)

    lab22=Label(b,text='FROM ?',font=('arial',20,'bold'),fg='white',bg='dark blue')
    lab22.place(x=180,y=200,width=200)
    lab23=Label(b,text='TO : ',font=('arial',20,'bold'),fg='white',bg='dark blue')
    lab23.place(x=180,y=300,width=200)



    cb1=ttk.Combobox(b,width=50,height=20,font=('arial',15),state='readonly')
    cb1.place(x=400,y=205,height=30)
    cb1['values']=('Delhi','Bangkok','Singapore','Dubai','Coimbatore','bangalore')
    cb2=ttk.Combobox(b,width=50,height=20,font=('arial',15),state='readonly')
    cb2.place(x=400,y=305,height=30)
    cb2['values']=('Delhi','Bangkok','Singapore','Dubai','Coimbatore','chennai','bangalore')


    btn21=Button(b,text='SUBMIT',font=('arial',20,'bold'),bg='dark green',fg='white',command=sub)
    btn21.place(x=400,y=600)
    btn22=Button(b,text='CLEAR',font=('arial',20,'bold'),bg='red',fg='white',command=clear_1)
    btn22.place(x=600,y=600)

    b.configure(background='light blue')

lab1=Label(w,text='AIRLINE RESERVATION',font=('italic',25,'bold'),bg='dark blue',fg='white',highlightbackground='dark blue')
lab1.pack(fill='x',ipady=20)
lab2=Label(w,text="CLICK HERE TO ENTER THE DETAILS OF THE AIRCRAFT",font=('Arial',15,'bold'),bg='white')
lab2.place(x=450, y=215)
lab3=Label(w,text="<--- CLICK HERE TO CHECK THE AVAILABILITY OF THE AIRCRAFT",font=('Arial',15,'bold'),bg='white')
lab3.place(x=450, y=315)
# lab3=Label(w,text="<--- CLICK HERE TO ENTER THE PASSENGER DETAILS",font=('Arial',15,'bold'),bg='white')
# lab3.place(x=450, y=415)
# lab4=Label(w,text="<--- CLICK HERE TO CHECK THE REPORT",font=('Arial',15,'bold'),bg='white')
# lab4.place(x=450, y=515)

btn1=Button(w,text='AIRCRAFT',font=('Arial',20,'bold'),bg='dark blue',fg='white',command=aircraft)
btn1.place(x=100,y=200,width=300)
btn2=Button(w,text='FLIGHT',font=('Arial',20,'bold'),bg='dark blue',fg='white',command=search_flight)
btn2.place(x=100,y=300,width=300)
# btn1=Button(w,text='PASSENGER',font=('Arial',20,'bold'),bg='dark blue',fg='white')
# btn1.place(x=100,y=400,width=300)
# btn2=Button(w,text='VALIDATION',font=('Arial',20,'bold'),bg='dark blue',fg='white')
# btn2.place(x=100,y=500,width=300)
w.configure(background='light blue')



w.geometry('1080x720')
w.mainloop()


# def confirm_details():
#     name = ent_name.get()
#     age = ent_age.get()
#     gender = ent_gender.get()
#     travellers = sp_travellers.get()
#     flight = selected[0]  # only first flight if multiple
#
#     # Reservation Slip + Ticket Window
#     r = Toplevel(w)
#     r.geometry("1080x720")
#     r.configure(background="white")
#     r.title("Reservation & Ticket")
#
#     Label(r, text="Reservation Slip", font=("arial", 15, "bold")).pack(anchor="w", pady=5)
#     Label(r, text="Air-Goes International Airlines", font=("arial", 12)).pack(anchor="center")
#
#     frame1 = Frame(r, bd=2, relief="solid")
#     frame1.pack(fill="x", padx=10, pady=10)
#
#     info = f"""
# PNR number : 112345        Flight Number : {flight[0]}
# Status     : C             Aircraft      : {flight[1]}
# Seat Number: 3             Date of journey: 12/02/98
# From       : {flight[2]}   To            : {flight[3]}
# Name       : {name}        Age           : {age}
# Contact No : 556666        Fare          : Rs.{flight[7]}
# """
#     Label(frame1, text=info, font=("arial", 12), justify="left").pack(anchor="w")
#
#     Label(r, text="Passenger Ticket", font=("arial", 15, "bold")).pack(anchor="w", pady=5)
#     Label(r, text="Air-Goes International Airlines", font=("arial", 12)).pack(anchor="center")
#
#     frame2 = Frame(r, bd=2, relief="solid")
#     frame2.pack(fill="x", padx=10, pady=10)
#
#     info2 = f"""
# Ticket number : 2345        Date of issue : 16/02/98
# From : {flight[2]}          To : {flight[3]}
# Name : {name} ({gender})    Fare : Rs.{flight[7]}
# """
#     Label(frame2, text=info2, font=("arial", 12), justify="left").pack(anchor="w")
