import mysql.connector
import random

# ----------------------------
# Connect to Database
# ----------------------------
conn = mysql.connector.connect(
    host="localhost",       
    user="root",            
    password="root@spoo",    
    database="concerts"
)
c = conn.cursor()

ADMIN_PASS = "spoodevanshivenyou"

# ----------------------------
# FUNCTIONS
# ----------------------------

# 1️⃣ View Concerts
def view_concerts():
    c.execute("SELECT * FROM concerttable")
    concerts = c.fetchall()
    print("\n🎶 Available Concerts 🎶")
    print("   ﹌﹌﹌﹌﹌﹌﹌﹌﹌")
    
    for con in concerts:
        if con[6] == 0:
            alert = (" ❌ HOUSEFULL")
        elif con[6] <= 100:
            alert =( " ⚠️ HURRY UP ! Few seats left!")
        else:
            alert = ""

        print( "ID:", con[0], "|",con[1], "by", con[2], "|",con[3], "|", con[4], "| Rs.", con[5],"| Seats:", con[6], alert)

           
# 2️⃣ Add Concert (Admin)
def add_concert():
    password = input("Enter Admin Password: ")
    if password != ADMIN_PASS:
        print("❌ Access Denied!")
        return
    try:
        concert_id = int(input("Concert ID: "))
        name = input("Concert Name: ")
        artist = input("Artist: ")
        date = input("Date (YYYY-MM-DD): ")
        venue = input("Venue: ")
        price = float(input("Ticket Price: "))
        seats = int(input("Available Seats: "))
    except ValueError:
        print("❌ Invalid input!")
        return
    c.execute("INSERT INTO concerttable VALUES (%s,%s,%s,%s,%s,%s,%s)",
              (concert_id, name, artist, date, venue, price, seats))
    conn.commit()
    print("✅ Concert Added Succesfully!")

# 3️⃣ Edit Concert (Admin)
def edit_concert():
    password = input("Enter Admin Password: ")
    if password != ADMIN_PASS:
        print("❌ Access Denied!")
        return
    try:
        cid = int(input("Enter Concert ID to edit: "))
    except ValueError:
        print("❌ Invalid ID!")
        return
    c.execute("SELECT * FROM concerttable WHERE concert_id=%s", (cid,))
    row= c.fetchone()
    if row == None:
        print("❌ Concert not found!")
        return
    else:
        name = input("New Concert Name: ")
        artist = input("New Artist: ")
        date = input("New Date (YYYY-MM-DD): ")
        venue = input("New Venue: ")
        price = float(input("New Ticket Price: "))
        seats = int(input("New Available Seats: "))
        c.execute("""UPDATE concerttable SET concert_name=%s, artist=%s, concert_date=%s, venue=%s,
                 ticket_price=%s, available_seats=%s WHERE concert_id=%s""",
              (name, artist, date, venue, price, seats, cid))
        conn.commit()
        print("✅ Concert Updated Successfully !")

# 4️⃣ Delete Concert (Admin)
def delete_concert():
    password = input("Enter Admin Password: ")
    if password != ADMIN_PASS:
        print("❌ Access Denied!")
        return
    try:
        cid = int(input("Enter Concert ID to delete: "))
    except ValueError:
        print("❌ Invalid ID!")
        return
    c.execute("DELETE FROM concerttable WHERE concert_id=%s", (cid,))
    conn.commit()
    print("✅ Concert Deleted!")

# 5️⃣ Book Ticket (User)
def book_ticket():
    view_concerts()
    try:
        cid = int(input("\nEnter the Concert ID to book: "))
        user = input("Please enter your Name: ")
        tickets = int(input("please enter number of Tickets you wish to book: "))
    except ValueError:
        print("❌ Invalid input!")
        return
    c.execute("SELECT available_seats, ticket_price FROM concerttable WHERE concert_id=%s", (cid,))
    row = c.fetchone()
    if row:
        available, price = row
        if tickets <= available:
            ticket_id = random.randint(10000,99999)
            total = tickets * price
            c.execute("INSERT INTO bookings (ticket_id, user_name, concert_id, tickets_booked) VALUES (%s,%s,%s,%s)",
                      (ticket_id, user, cid, tickets))
            c.execute("UPDATE concerttable SET available_seats=available_seats-%s WHERE concert_id=%s", (tickets, cid))
            conn.commit()
            print("✅  Ticket Booked successfully !")
            print("       Ticket ID:", ticket_id)
            print( "       Total amount paid: ₹",(total))
            print(" \n       We hope you enjoy your show !! ")
        else:
            print("❌ Not enough seats!")
    else:
        print("❌ Concert not found!")

# 6️⃣ Cancel Booking
def cancel_booking():
    try:
        tid = int(input("Enter Ticket ID to cancel: "))
    except ValueError:
        print("❌ Invalid Ticket ID!")
        return
    c.execute("SELECT concert_id, tickets_booked FROM bookings WHERE ticket_id=%s", (tid,))
    row = c.fetchone()
    if row:
        cid, booked = row
        c.execute("DELETE FROM bookings WHERE ticket_id=%s", (tid,))
        c.execute("UPDATE concerttable SET available_seats=available_seats+%s WHERE concert_id=%s", (booked, cid))
        conn.commit()
        print("✅ Booking Cancelled!")
    else:
        print("❌ Ticket not found!")

# 7️⃣ View All Bookings (Admin)
def view_bookings():
    password = input("Enter Admin Password: ")
    if password != ADMIN_PASS:
        print("❌ Access Denied!")
        return
    c.execute("""SELECT b.ticket_id, b.user_name, c.concert_name, b.tickets_booked
                 FROM bookings b
                 JOIN concerttable c ON b.concert_id=c.concert_id""")
    rows = c.fetchall()
    if rows:
        print("\n📋 All Bookings:")
        for r in rows:
            print("Ticket ID:",(r[0])," | User:",(r[1])," | Concert:",(r[2])," | Tickets:",(r[3]))
    else:
        print("No bookings yet ...")

# ----------------------------
# MAIN MENU
# ----------------------------
while True:
    print("\n   ️    ˚⊹ ✿ VENYOU TICKET BOOKING SYSTEM ✿ ˚⊹")
    print("                                              WELCOME  ")
    print("                                           ────۶۟ৎ────            " )
    print("\n")
    print("1. View Concerts")
    print("2. Book Ticket")
    print("3. Cancel Ticket")
    print("4. Add Concert (Admin)")
    print("5. Edit Concert (Admin)")
    print("6. Delete Concert (Admin)")
    print("7. View All Bookings (Admin)")
    print("8. Exit")

    choice = input("\n Please enter your choice: ")

    if choice=="1":
        view_concerts()
    elif choice=="2":
        book_ticket()
    elif choice=="3":
        cancel_booking()
    elif choice=="4":
        add_concert()
    elif choice=="5":
        edit_concert()
    elif choice=="6":
        delete_concert()
    elif choice=="7":
        view_bookings()
    elif choice=="8":
        print("👋 Exiting system.")
        break
    else:
        print("❌ Invalid choice!")

        
