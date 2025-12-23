# -------------------------------------------------------------------------------------
# Unified Cinema Ticket Booking & Management System
# Sections kept: Customer, Clerk, Manager, Technician, Main
# All files lowercase, comma-separated, unified indexes and ID formats:
# movie.txt: MovieID,MovieName,Genre,Date,Time,Price
# showtime.txt: ShowtimeID,MovieID,Screen,Time,Seats
# booking.txt: BookingID,CustomerName,ShowtimeID,Seats,TotalPrice,Status
# customer.txt: CustomerID,Name,Phone,Email
# equipment_logs.txt: HallID,Status,Issue
# setting.txt: ticket_price,discount_rate
# -------------------------------------------------------------------------------------

# -------------------------
# File initialization
# -------------------------
def create_files_if_missing():
    # Creates files with sample data if they do not exist.
    try:
        # customer.txt
        try:
            with open("customer.txt", "r") as f:
                pass
        except FileNotFoundError:
            with open("customer.txt", "w") as f:
                f.write("C001,Ali Ahmed,0123456789,ali@example.com\n")

        # movie.txt (MovieID,MovieName,Genre,Date,Time,Price)
        try:
            with open("movie.txt", "r") as f:
                pass
        except FileNotFoundError:
            with open("movie.txt", "w") as f:
                f.write("M001,Spider-Man,Action,2025-10-15,07:00PM,15\n")
                f.write("M002,Romance Movie,Romance,2025-10-16,03:00PM,12\n")

        # showtime.txt (ShowtimeID,MovieID,Screen,Time,Seats)
        try:
            with open("showtime.txt", "r") as f:
                pass
        except FileNotFoundError:
            with open("showtime.txt", "w") as f:
                f.write("S001,M001,Aud1,07:00PM,50\n")
                f.write("S002,M002,Aud2,03:00PM,40\n")

        # booking.txt (BookingID,CustomerName,ShowtimeID,Seats,TotalPrice,Status)
        try:
            with open("booking.txt", "r") as f:
                pass
        except FileNotFoundError:
            with open("booking.txt", "w") as f:
                # empty initially
                pass

        # equipment_logs.txt (HallID,Status,Issue)
        try:
            with open("equipment_logs.txt", "r") as f:
                pass
        except FileNotFoundError:
            with open("equipment_logs.txt", "w") as f:
                f.write("A001,Ready,none\n")

        # setting.txt (ticket_price,discount_rate)
        try:
            with open("setting.txt", "r") as f:
                pass
        except FileNotFoundError:
            with open("setting.txt", "w") as f:
                f.write("10,0\n")

    except Exception as e:
        print("Error creating initial files:", e)

# Call initializer so files exist before functions use them
create_files_if_missing()

# -------------------------------------------------------------------------------------
# --- Customer ---
# -------------------------------------------------------------------------------------
# save a new customer, use it in the register
def save_customer(customer):
    with open("customer.txt", "a", encoding="utf-8") as file:
        line = ",".join(customer) + "\n"
        file.write(line)

# make a new ID, use it in register to print unique number represent ID for customer
def new_id():
    try:
        with open("customer.txt", "r", encoding="utf-8") as file:
            lines = file.readlines()
        next_num = len(lines) + 1
    except FileNotFoundError:
        next_num = 1
    cust_id = "C" + str(next_num).zfill(3)     # Example: C001, C002...
    return cust_id

# Save customer's ID, I use it if i want to check about the customer is he registered or not
def customer_exists(cust_id):
    try:
        with open("customer.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) >= 1 and parts[0].upper() == cust_id.upper():
                    return True
    except FileNotFoundError:
        return False
    return False

# update a customer
def update_customer():
    while True:
        cust_id = input("Enter the customer ID to update (e.g., C001): ").strip().upper()
        try:
            with open("customer.txt", "r", encoding="utf-8") as file:
                lines = file.readlines()
        except FileNotFoundError:
            print("No customers found.")
            return

        found = False
        new_lines = []

        for line in lines:
            parts = line.strip().split(",")
            if len(parts) >= 1 and parts[0].upper() == cust_id.upper():
                print("Old data:", parts)

                while True:
                    name = input("Enter new name: ").strip().capitalize()
                    if name.replace(" ", "").isalpha():
                        break
                    else:
                        print("Invalid name. Please enter only letters and spaces.")

                while True:
                    phone = input("Enter new phone: ").strip()
                    if phone.isdigit() and 7 <= len(phone) <= 15:
                        break
                    else:
                        print("Invalid phone number. Use digits only (7–15 digits).")

                while True:
                    email = input("Enter new email: ").strip()
                    if "@" in email and "." in email.split("@")[-1]:
                        break
                    else:
                        print("Invalid email format. Example: user@example.com")

                new_line = cust_id + "," + name + "," + phone + "," + email + "\n"
                new_lines.append(new_line)
                found = True
            else:
                new_lines.append(line)

        if found:
            with open("customer.txt", "w", encoding="utf-8") as file:
                file.writelines(new_lines)
            print("Customer updated successfully")
            break
        else:
            print("Customer not found. Try again.")
            retry = input("Try again? (yes/no): ").strip().lower()
            if retry != "yes":
                break

# Delete customer
def delete_customer(cust_id):
    try:
        with open("customer.txt", "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("No customers found.")
        return

    with open("customer.txt", "w", encoding="utf-8") as file:
        found = False
        for line in lines:
            parts = line.strip().split(",")
            if len(parts) >= 1 and parts[0].upper() != cust_id.upper():
                file.write(line)
            else:
                found = True
        if found:
            print("Customer deleted successfully")
        else:
            print("Customer ID not found")

# read all customers, use it in Manager>show all customers
def read_customers():
    try:
        with open("customer.txt", "r", encoding="utf-8") as file:
            data = file.read()
        print("\n--- All Customers ---")
        print(data)
    except FileNotFoundError:
        print("No customers yet.")

# register (small helper to create a customer record)

def show_movies():
    try:
        with open("movie.txt", "r") as file:
            lines = file.readlines()
            if not lines:
                print(" The file is empty.")
                return []
    except FileNotFoundError:
        print(" No movies found (file not found).")
        return []

    print("\n🎬 --- Movies ---")
    print("ID | Name | Time | Price")
    print("-" * 30) 
    movies = []
    for line in lines:
        parts = line.strip().split(",") # we use strip() to clean whitespace
          
        if len(parts) < 5:   # to check if the information is missing about the movie, avoid it
            continue  
        movie_id = parts[0]
        movie_name = parts[1]
        movie_time = parts[3]
        date_movie = parts[4]
        movie_price = parts[4]
        print(f"{movie_id} | {movie_name} | {movie_time} | {movie_price}") #{date_movie}
        movies.append(movie_id)

    return movies

# get auditoriums under maintenance, use it while the customer is booking to check if the audit empty, booked  or etc.....
def get_maintenance_auditoriums():
    try:
        with open("equipment_logs.txt", "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        return []

    bad_auditoriums = []
    for line in lines:
        parts = line.strip().split(",")
        if len(parts) < 2:
            continue
        aud_id = parts[0]
        status = parts[1]
        if status.lower() == "under maintenance":
            bad_auditoriums.append(aud_id)
    return bad_auditoriums

# show showtimes for one movie 
def show_showtimes(movie_id):
    try:
        with open("movie.txt", "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("No showtimes found.")
        return

    bad_auditoriums = get_maintenance_auditoriums()

    print("\n--- Showtimes ---")
    for line in lines:
        parts = line.strip().split(",")
        if len(parts) < 5:
            continue

        movie_id_in_file = parts[0]
        movie_name = parts[1]
        aud_id = parts[2]
        time = parts[3]
        date_movie = parts[4]
        price = parts[5]

        if movie_id_in_file.strip() == movie_id.strip():
            if aud_id.strip() in bad_auditoriums:
                print(f"{movie_name} - {time} - Auditorium: {aud_id} (Not Available)")
            else:
                print(f"{movie_name} - {time} - Auditorium: {aud_id} - Price: {price}")

# Save movie's ID, that's help us to check faster if the customer registered or not 
def movie_exists(movie_id):
    try:
        with open("movie.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if parts[0].upper() == movie_id.upper():  # compare with ID
                    return True
    except FileNotFoundError:
        return False
    return False

def new_booking_id():
    try:
        with open("booking.txt", "r") as file:
            lines = file.readlines()
        next_num = len(lines) + 1
    except FileNotFoundError:
        next_num = 1
    return "B" + str(next_num).zfill(3)   # Example: B001, B002...

# book tickets, the proccess of booking 
def book_ticket():
    print("\n--- Ticket Booking ---")

    # here we will check if the customer's ID is known 
    while True:
        cust_id = input("Enter your Customer ID: ").strip().upper()
        if not customer_exists(cust_id):
            print(" Customer ID not found. Please register first.")
            continue
        else:
            break

    # We ask the customer the movie's id and the name if they are not same the q will repeat agian 
    while True:
        input("Press Enter to see available movies...")
        show_movies()
        movie_id = input("Enter Movie ID (e.g., M001): ").strip().upper()
        movie_name = input("Enter Movie Name: ").strip().title()
        found_match = False

        try:
            with open("movie.txt", "r", encoding="utf-8") as file:
                for line in file:
                    parts = [p.strip() for p in line.split(",")]
                    if len(parts) >= 2:
                        file_movie_id = parts[0].upper()
                        file_movie_name = parts[1].title()
                        if file_movie_id == movie_id and file_movie_name == movie_name:
                            found_match = True
                            break
        except FileNotFoundError:
            print(" No movies file found.")
            continue

        if not found_match:
            print(" Movie ID and Name do not match.")
            continue
        else:
            break

    #     # we check if the time same with movie's id and name
    while True:
        showtime = input("Enter showtime (e.g., 7:00PM): ").strip().upper()
        available_times = []
        try:
            with open("movie.txt", "r", encoding="utf-8") as file:
                for line in file:
                    parts = [p.strip() for p in line.split(",")]
                    if len(parts) >= 4 and parts[0].upper() == movie_id:
                        # Collect all unique times for this movie (no early break)
                        time = "".join(parts[4].split()).upper()  # e.g., "7:00PM" -> "7:00PM"
                        if time not in available_times:
                            available_times.append(time)
        except FileNotFoundError:
            print("⚠️ No movies file found.")
            continue

        if not available_times:
            print(" No showtimes available for this movie.")
            continue

        if showtime not in available_times:
            print(f" This showtime is not available for that movie. Available: {', '.join(available_times)}")
            continue
        else:
            break

    # The proccess of booking seats
    seats_file = "booking.txt"  # Each time single file for ALL seats across all movies/showtimes
    all_seats = ["A1", "A2", "A3", "A4", "A5", "B1", "B2", "B3", "B4", "B5"]

    # double check about the index for the data 
    booked = []
    try:
        with open(seats_file, "r", encoding="utf-8") as file:
            for line in file:
                parts = [p.strip() for p in line.split(",")]
                if len(parts) == 7 and parts[0].upper() == movie_id and parts[4].upper() == showtime:
                    booked.append(parts[2].upper())  
        
        booked = list(set([s for s in booked if s]))  #/*/*/*/*/
    except FileNotFoundError:
        booked = []  
    except Exception as e:  # for catching other read errors
        print(f"⚠️ Error reading seats file: {e}. Starting fresh.")
        booked = []

    # Display seating map (filter for current movie/showtime)
    print("\n--- Seating Map ---")
    for seat in all_seats:
        if seat in booked:
            print("X", end=" ")
        else:
            print("O", end=" ")
        if seat.endswith("5"):
            print()  
    print("\nO = Available | X = Booked")

    # Ask for seats 
    while True:
     seats_input = input("Enter seat numbers (e.g., A1,A2 OR B1,B2): ").strip().upper()
     seats = [s.strip() for s in seats_input.split(",") if s.strip()]

    # duble check  about customes chosen 
     invalid_or_booked = False
     for s in seats:
        if s not in all_seats:
            print(f" Invalid seat number: {s}. Please choose only from the shown seats.")
            invalid_or_booked = True
            
        if s in booked:
            print(f" Seat {s} is already booked.")
            invalid_or_booked = True
     if invalid_or_booked:
            print("Please re-enter valid available seats.\n")
            continue
     else:   
        print(" Seats confirmed!")
        break  
         



    #  Price calculation 
    seat_price = 10  # RM10 per seat
    subtotal = len(seats) * seat_price
       

    # Discount calculation (CHANGE: Ask if student) 20% discount for students
    while True:
        student = input("Are you a student? (yes/no): ").strip().lower()
        if student == "yes":
            discount = subtotal * 0.2
            break
        elif student == "no":
            discount = 0
            break
        else:
            print(" Invalid input. Please enter 'yes' or 'no'.")
            continue

    # Tax calculation (unchanged)
    tax_rate = 0.06
    tax = (subtotal - discount) * tax_rate

    # Final total (unchanged)
    total = subtotal - discount + tax

    # Payment  (unchanged)
    while True:
        payment = input("Payment method (Cash/Card): ").strip().capitalize()
        if payment in ["Cash", "Card"]:
            break
        else:
            print(" Invalid payment method. Choose 'Cash' or 'Card'.")

    # Save booking (unchanged) in the file booking.txt
    booking_id = new_booking_id()
    booking = [booking_id, cust_id, movie_id, movie_name, showtime, "|".join(seats), f"{total:.2f}", payment]

    with open("booking.txt", "a", encoding="utf-8") as file:
        file.write(",".join(booking) + "\n")


    # SPrint receipt 
    print("\n--- Receipt ---")
    print("Booking ID:", booking_id)
    print("Customer ID:", cust_id)
    print("Movie ID:", movie_id)
    print("Movie Name:", movie_name)
    print("Showtime:", showtime)
    print("Seats:", ", ".join(seats))
    print("Subtotal: RM", subtotal)
    print("Discount: RM", f"{discount:.2f}")
    print("Tax: RM", f"{tax:.2f}")
    print("Total Price: RM", f"{total:.2f}")
    print("Payment Method:", payment)
    print("Thank you for your booking! Enjoy the movie 🎬")
    print("-" * 30)
    exit()
def cancel_booking():
    print("\n--- Cancel Booking ---")
    booking_id = input("Enter your Booking ID (e.g., B001): ").strip().upper()

    try:
        with open("booking.txt", "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print(" No bookings found.")
        return

    found = False
    new_lines = []

    for line in lines:
        parts = line.strip().split(",")
        if len(parts) < 8:
            continue
        
        b_id = parts[0]
        cust_id = parts[1]
        movie_id = parts[2]
        movie_name = parts[3]
        showtime = parts[4]
        seats = parts[5].split("|")
        total = parts[6]
        payment = parts[7]

 

        if b_id == booking_id:
            found = True
            print(f"Booking found: {b_id} for Movie {movie_id}: {movie_name} at {showtime}")
            confirm = input("Do you really want to cancel this booking? (yes/no): ").strip().lower()
            if confirm != "yes":
                print(" Cancellation aborted.")
                new_lines.append(line)
                continue
                # print(f"{booking_id:<10}{movie_id:<10}{movie_name:<20}{showtime:<15}{seats:<15}{payment}")
                # continue
             
            # Free seats 
            seats_file = f"seats-{movie_id}.txt"
            try:
                with open(seats_file, "r") as seat_file:
                    booked = seat_file.read().strip().split(",")
            except FileNotFoundError:
                booked = []

            for s in seats:
                if s in booked:
                    booked.remove(s)

            with open(seats_file, "w") as seat_file:
                seat_file.write(",".join(booked))

            # Mark as cancelled 
            print(f" Booking {b_id} deleted successfully. Freed seats: {', '.join(seats)}")
        else:
            new_lines.append(line)

    if not found:
        print(" Booking ID not found.")
        return

    # Save updates
    with open("booking.txt", "w") as file:
        file.writelines(new_lines)
    print("Booking updated.")

def view_bookings():
    cust_id = input("Enter your Customer ID: ").strip().upper()
    found = False

    try:
        with open("booking.txt", "r") as file:
            lines = file.readlines()
            if not lines:
                print(" No bookings found.")
                return
    except FileNotFoundError:
        print(" booking.txt not found.")
        return

    print(f"\n📖 Bookings for Customer ID: {cust_id}")
    print("-" * 90)
    print(f"{'Booking ID':<10}{'Movie ID':<10}{'Movie Name':<20}{'Showtime':<15}{'Seats':<15}{'Payment'}")
    print("-" * 90)

    for line in lines:
        parts = line.strip().split(",")
        if len(parts) < 8:
            continue  # skip malformed lines

        booking_id, customer_id, movie_id, movie_name, showtime, seats, total, payment = parts

        if customer_id.upper() == cust_id:
            found = True
            print(f"{booking_id:<10}{movie_id:<10}{movie_name:<20}{showtime:<15}{seats:<15}{payment}")
            print("-" * 90)
            exit()

    if not found:
        print(" No bookings found for this customer.")
#--------------------------------------------------------------------------------------
# --- Main Program ---
#--------------------------------------------------------------------------------------
def customer_menu_flow():
    while True:
        print("------Welcome to the Movie Ticket Booking System------")
        print("1 - Customer")
        print("2 - Manager")
        print("3 - Exit")
        Job = input("Choose (1 / 2 / 3): ").strip()

        if Job == "1":
            # Customer menu loop
            while True:
                print("\nCustomer Menu")
                print("1 - Register New Customer")
                print("2 - Update Customer Account")
                print("3 - Show all the movies")
                print("4 - Book Ticket for a movie")
                print("5 - Cancel Booked Ticket")
                print("6 - View My Bookings")
                print("7 - Back to main menu")
                choice = input("Choose an option: ").strip()

                if choice == "1":
                    cust_id = new_id()

                    # Name input
                    while True:
                        name = input("What's your name: ").strip().capitalize()
                        if name.replace(" ", "").isalpha():
                            break
                        else:
                            print(" Invalid name. Please enter only letters and spaces.")

                    # Phone input
                    while True:
                        phone = input("What's your phone number: ").strip()
                        if phone.isdigit() and 7 <= len(phone) <= 15:
                            break
                        else:
                            print(" Invalid phone number. Use digits only (7–15 digits).")

                    # Email input
                    while True:
                        email = input("What's your email: ").strip()
                        if "@" in email and "." in email.split("@")[-1]:
                            break
                        else:
                            print(" Invalid email format. Example: name@gmail.com")

                    # Save customer
                    customer = [cust_id, name, phone, email]
                    save_customer(customer)
                    print("\n✅ Customer saved successfully!")
                    print(f"Welcome {name}, Your ID is: {cust_id}")

                elif choice == "2":
                    update_customer()

                elif choice == "3":
                    movies = show_movies()
                            
                    if movies:
                        movie_id = input("Enter a movie ID to view showtimes: ").strip().upper()
                        if movie_id in movies:
                            show_showtimes(movie_id)

                            # Ask if the user wants to book
                            book_now = input("Do you want to book tickets for this movie? (yes/no): ").strip().lower()
                            if book_now == "yes":
                                book_ticket()
                            elif book_now == "no":
                                print("Returning to customer menu.")
                        else:
                            print(" Movie ID not found.")
                    else:
                        print(" No movies found.")

                elif choice == "4":
                    input("To book a ticket, you must first view the movies and showtimes. Press Enter to continue...")
                    show_movies()
                
                elif choice == "5":
                    cancel_booking()
            
                elif choice == "6":
                  view_bookings()

                elif choice == "7":
                    break  # Back to main menu

                else:
                   print(" Invalid choice. Try again.")

        elif Job == "2":
            # Manager menu loop
            while True:
                print("\nManager Menu")
                print("1 - Show All Customers")
                print("2 - Delete Customer")
                print("3 - Back to main menu")
                Chosen = input("Choose an option: ").strip()

                if Chosen == "1":
                    read_customers()

                elif Chosen == "2":
                    cust_id = input("Enter the customer ID to delete: ").strip().upper()
                    delete_customer(cust_id)

                elif Chosen == "3":
                    break  # Back to main menu

                else:
                    print(" Invalid choice. Try again.")

        elif Job == "3":
            print("Thank you for using the system. Goodbye!")
            break # stop the program

        else:
            print(" Invalid choice. Please select 1, 2, or 3.")

#--------------------------------------------------------------------------------------
# --- Customer Menu ---
#--------------------------------------------------------------------------------------
def customer_menu_flow():
    while True:
        print("\n===== CUSTOMER MENU =====")
        print("1. Register New Customer")
        print("2. Update Customer Account")
        print("3. View Available Movies")
        print("4. Book Ticket")
        print("5. View My Bookings")
        print("6. Cancel Booking")
        print("7. Logout")

        choice = input("\nChoose an option (1–7): ").strip()

        if choice == "1":
            cust_id = new_id()

            # Name input
            while True:
                name = input("Enter your name: ").strip().capitalize()
                if name.replace(" ", "").isalpha():
                    break
                else:
                    print(" Invalid name. Please enter only letters and spaces.")

            # Phone input
            while True:
                phone = input("Enter your phone number: ").strip()
                if phone.isdigit() and 7 <= len(phone) <= 15:
                    break
                else:
                    print(" Invalid phone number. Use digits only (7–15 digits).")

            # Email input
            while True:
                email = input("Enter your email: ").strip()
                if "@" in email and "." in email.split("@")[-1]:
                    break
                else:
                    print(" Invalid email format. Example: name@gmail.com")

            # Save customer
            customer = [cust_id, name, phone, email]
            save_customer(customer)
            print("\n✅ Customer saved successfully!")
            print(f"Welcome {name}, Your ID is: {cust_id}")

        elif choice == "2":
            update_customer()

        elif choice == "3":
            show_movies()
    
        elif choice == "4":
            book_ticket()

        elif choice == "5":
           modify_booking()

        elif choice == "6":
            cancel_booking()

        elif choice == "7":
            print("Logging out...")
            break

        else:
            print(" Invalid choice. Please enter a number between 1 and 7.")


# -----------------------------------------------------------------------------------------
# --- Clerk ---
# -----------------------------------------------------------------------------------------
# Create initial data files (kept as clerk helper but already handled by initializer)
def create_files():
    # This function kept for compatibility but initializer already creates files
    create_files_if_missing()
    print("Files created or already present.")

# Load movies from file into list
def load_movies():
    movies = []
    try:
        with open("movie.txt", "r", encoding="utf-8") as movies_file:
            lines = movies_file.readlines()
    except FileNotFoundError:
        return movies

    for line in lines:
        parts = [p.strip() for p in line.strip().split(",")]
        # Expecting 6 parts: MovieID,MovieName,Genre,Date,Time,Price
        if len(parts) >= 6:
            movies.append(parts[:6])
    return movies

# Load showtimes from file into list
def load_showtimes():
    showtimes = []
    try:
        with open("showtime.txt", "r", encoding="utf-8") as showtimes_file:
            lines = showtimes_file.readlines()
    except FileNotFoundError:
        return showtimes

    for line in lines:
        parts = [p.strip() for p in line.strip().split(",")]
        # Expecting 5 parts: ShowtimeID,MovieID,Screen,Time,Seats
        if len(parts) >= 5:
            showtimes.append(parts[:5])
    return showtimes

# Load bookings from file into list
def load_bookings():
    bookings = []
    try:
        with open("booking.txt", "r", encoding="utf-8") as bookings_file:
            lines = bookings_file.readlines()
    except FileNotFoundError:
        return bookings

    for line in lines:
        if line.strip():
            parts = [p.strip() for p in line.strip().split(",")]
            # Expecting 6 parts: BookingID,CustomerName,ShowtimeID,Seats,TotalPrice,Status
            if len(parts) >= 6:
                bookings.append(parts[:6])
    return bookings

# Save showtimes list to file
def save_showtimes(showtimes):
    try:
        with open("showtime.txt", "w", encoding="utf-8") as showtimes_file:
            for show in showtimes:
                line = ",".join([str(x).strip() for x in show]) + "\n"
                showtimes_file.write(line)
    except Exception as e:
        print("Error saving showtimes:", e)

# Save bookings list to file
def save_bookings(bookings):
    try:
        with open("booking.txt", "w", encoding="utf-8") as bookings_file:
            for booking in bookings:
                line = ",".join([str(x).strip() for x in booking]) + "\n"
                bookings_file.write(line)
    except Exception as e:
        print("Error saving bookings:", e)

# generate new booking ID, use it when the customer wants to book a ticket
def new_booking_id():
    try:
        with open("booking.txt", "r", encoding="utf-8") as file:
            lines = file.readlines()
        # count existing proper bookings to generate next index
        valid_lines = [l for l in lines if l.strip()]
        next_num = len(valid_lines) + 1
    except FileNotFoundError:
        next_num = 1
    return "B" + str(next_num).zfill(3)   # Example: B001, B002...

# show all movies, use it in show all movies and the customer can book a movie.
def show_movies():
    movies = load_movies()
    if not movies:
        print("No movies found.")
        return []
    print("\n--- Movies ---")
    print("ID | Name | Time | Price")
    print("-" * 30)
    movie_ids = []
    for parts in movies:
        movie_id = parts[0]
        movie_name = parts[1]
        time = parts[4]  # Time index per unified format
        price = parts[5]
        print(f"{movie_id} | {movie_name} | {time} | {price}")
        movie_ids.append(movie_id)
    return movie_ids

# show showtimes for one movie
def show_showtimes(movie_id):
    showtimes = load_showtimes()
    if not showtimes:
        print("No showtimes found.")
        return
    print("\n--- Showtimes ---")
    for parts in showtimes:
        sid = parts[0]
        mid = parts[1]
        screen = parts[2]
        time = parts[3]
        seats = parts[4]
        if mid.strip().upper() == movie_id.strip().upper():
            print(f"{sid} - {screen} - {time} - Seats: {seats}")

# Book tickets (clerk flow)
def book_tickets():
    print("\n--- BOOK TICKETS ---")
    movies = load_movies()
    showtimes = load_showtimes()
    bookings = load_bookings()

    if not movies:
        print("No movies available.")
        return

    # Show movies
    print("\nMovies:")
    for movie in movies:
        movie_id = movie[0]
        movie_name = movie[1]
        movie_price = movie[5]
        print(f"{movie_id} - {movie_name} (${movie_price})")

    movie_id = input("\nMovie ID: ").strip().upper()
    available_showtimes = [s for s in showtimes if s[1].upper() == movie_id]

    if not available_showtimes:
        print("No showtimes for that movie.")
        return

    # Show showtimes for selected movie
    print("\nShowtimes:")
    for show in available_showtimes:
        show_id = show[0]
        screen = show[2]
        time = show[3]
        seats = show[4]
        print(f"{show_id} - {screen} - {time} - {seats} seats")

    showtime_id = input("\nShowtime ID: ").strip().upper()
    customer = input("Customer Name: ").strip().capitalize()
    try:
        num_seats = int(input("Number of seats: ").strip())
        if num_seats <= 0:
            print("Number of seats must be positive.")
            return
    except:
        print("Invalid number of seats.")
        return

    # Get seat numbers (free-form)
    seats_list = []
    for i in range(num_seats):
        seat = input(f"Seat {i+1}: ").strip()
        seats_list.append(seat)

    # Find price from movie list
    price = 0
    for movie in movies:
        if movie[0].upper() == movie_id.upper():
            try:
                price = float(movie[5]) * num_seats
            except:
                price = 0.0
            break

    # Update seats in showtimes
    updated = False
    for s in showtimes:
        if s[0].upper() == showtime_id.upper():
            try:
                s[4] = str(int(s[4]) - num_seats)
            except:
                s[4] = "0"
            updated = True
            break
    if not updated:
        print("Showtime ID not found.")
        return

    # Save booking
    booking_id = new_booking_id()
    seats_string = ";".join(seats_list)
    bookings.append([booking_id, customer, showtime_id, seats_string, f"{price:.2f}", "Confirmed"])

    # Save to files
    save_showtimes(showtimes)
    save_bookings(bookings)

    print(f"\nBooking Success! ID: {booking_id}")
    print(f"Total: ${price:.2f}")
    input("\nPress Enter to continue...")

# Cancel Booking (clerk)
def cancel_booking():
    print("\n--- CANCEL BOOKING ---")
    bookings = load_bookings()
    showtimes = load_showtimes()

    if not bookings:
        print("No bookings!")
        input("Press Enter...")
        return

    # Show bookings
    print("\nBookings:")
    for b in bookings:
        booking_id = b[0]
        customer = b[1]
        status = b[5]
        print(f"{booking_id} - {customer} - {status}")

    booking_id = input("\nBooking ID: ").strip().upper()

    found = False
    for b in bookings:
        if b[0].upper() == booking_id.upper():
            found = True
            b[5] = "Cancelled"
            # Return seats to showtime count
            showtime_id = b[2]
            seats_string = b[3]
            seats = seats_string.split(";") if seats_string else []
            # increment seats count
            for s in showtimes:
                if s[0].upper() == showtime_id.upper():
                    try:
                        s[4] = str(int(s[4]) + len(seats))
                    except:
                        s[4] = str(len(seats))
                    break
            # Save
            save_bookings(bookings)
            save_showtimes(showtimes)
            print(f"\nCancelled! Refund: ${b[4]}")
            break

    if not found:
        print("Booking ID not found.")
    input("Press Enter...")

# Modify Booking (clerk)
def modify_booking():
    print("\n--- MODIFY BOOKING ---")
    bookings = load_bookings()
    if not bookings:
        print("No bookings!")
        input("Press Enter...")
        return

    print("\nBookings:")
    for b in bookings:
        print(f"{b[0]} - {b[1]} - {b[5]}")

    booking_id = input("\nBooking ID: ").strip().upper()
    for b in bookings:
        if b[0].upper() == booking_id.upper():
            seats_string = b[3]
            seats = seats_string.split(";") if seats_string else []
            print(f"\nCustomer: {b[1]}")
            print(f"Seats: {seats}")
            print("\n1. Change Name")
            print("2. Change Seats")
            choice = input("Choice: ").strip()
            if choice == "1":
                new_name = input("New name: ").strip().capitalize()
                if new_name:
                    b[1] = new_name
                    print("Updated!")
            elif choice == "2":
                new_seats = []
                for i in range(len(seats)):
                    seat = input(f"Seat {i+1}: ").strip()
                    new_seats.append(seat)
                b[3] = ";".join(new_seats)
                print("Updated!")
            save_bookings(bookings)
            break
    input("Press Enter...")

# View Seating (clerk)
def view_seating():
    print("\n--- SEATING AVAILABILITY ---")
    showtimes = load_showtimes()
    print(f"\n{'ID':<8} {'Screen':<12} {'Time':<10} {'Seats'}")
    for show in showtimes:
        show_id = show[0]
        screen = show[2]
        time = show[3]
        seats = show[4]
        print(f"{show_id:<8} {screen:<12} {time:<10} {seats}")
    input("\nPress Enter...")

# View Screening (clerk)
def view_screening():
    print("\n--- SCREENING DETAILS ---")
    movies = load_movies()
    showtimes = load_showtimes()
    showtime_id = input("\nShowtime ID: ").strip().upper()
    for show in showtimes:
        if show[0].upper() == showtime_id.upper():
            movie_id = show[1]
            movie_name = "Deleted"
            price = "0"
            for movie in movies:
                if movie[0].upper() == movie_id.upper():
                    movie_name = movie[1]
                    price = movie[5]
                    break
            screen = show[2]
            time = show[3]
            seats = show[4]
            print(f"\nMovie: {movie_name}")
            print(f"Price: ${price}")
            print(f"Screen: {screen}")
            print(f"Time: {time}")
            print(f"Seats: {seats}")
            break
    input("\nPress Enter...")

# Process Payment (clerk)
def process_payment():
    print("\n--- PROCESS PAYMENT ---")
    bookings = load_bookings()
    if not bookings:
        print("No bookings!")
        input("Press Enter...")
        return
    print("\nBookings:")
    for b in bookings:
        if b[5].lower() == "confirmed":
            booking_id = b[0]
            customer = b[1]
            price = b[4]
            print(f"{booking_id} - {customer} - ${price}")
    booking_id = input("\nBooking ID: ").strip().upper()
    for b in bookings:
        if b[0].upper() == booking_id.upper():
            customer = b[1]
            seats_string = b[3]
            price = b[4]
            print(f"\nCustomer: {customer}")
            print(f"Amount: ${price}")
            print("\nPayment:")
            print("1. Cash")
            print("2. Card")
            payment = input("Choice: ").strip()
            method = "Cash" if payment == "1" else "Card"
            # Print receipt
            print("\n===== RECEIPT =====")
            print(f"Booking: {booking_id}")
            print(f"Customer: {customer}")
            print(f"Seats: {seats_string}")
            print(f"Amount: ${price}")
            print(f"Payment: {method}")
            print("===================")
            print("Thank you!")
            # Save receipt to receipts.txt
            try:
                with open("receipts.txt", "a", encoding="utf-8") as receipt_file:
                    receipt_file.write("===== RECEIPT =====\n")
                    receipt_file.write(f"Booking: {booking_id}\n")
                    receipt_file.write(f"Customer: {customer}\n")
                    receipt_file.write(f"Seats: {seats_string}\n")
                    receipt_file.write(f"Amount: ${price}\n")
                    receipt_file.write(f"Payment: {method}\n")
                    receipt_file.write("===================\n")
            except Exception as e:
                print("Error saving receipt:", e)
            break
    input("\nPress Enter...")

# Clerk menu flow
def clerk_menu_flow():
    while True:
        print("\n===== CINEMA TICKETING SYSTEM (Clerk) =====")
        print("1. Book Tickets")
        print("2. Cancel Booking")
        print("3. Modify Booking")
        print("4. View Seating")
        print("5. View Screening Details")
        print("6. Process Payment")
        print("7. Back")
        choice = input("\nChoice: ").strip()
        if choice == "1":
            book_tickets()
        elif choice == "2":
            cancel_booking()
        elif choice == "3":
            modify_booking()
        elif choice == "4":
            view_seating()
        elif choice == "5":
            view_screening()
        elif choice == "6":
            process_payment()
        elif choice == "7":
            break
        else:
            print("Invalid choice.")

# -----------------------------------------------------------------------------------------
# --- Manager ---
# -----------------------------------------------------------------------------------------
movies = {}
showtimes = {}
bookings_manager = []  # to keep manager's in-memory view separate variable name
ticket_price = 10.0
discount_rate = 0.0

def save_data(): # this is function to save data in file as .txt
    try:
        # movies -> movie.txt (MovieID,MovieName,Genre,Date,Time,Price)
        with open("movie.txt", "w", encoding="utf-8") as f:
            for mid, data in movies.items():
                f.write(f"{mid},{data['title']},{data['genre']},{data['date']},{data['time']},{data['price']}\n")
        # showtimes -> showtime.txt (ShowtimeID,MovieID,Screen,Time,Seats)
        with open("showtime.txt", "w", encoding="utf-8") as f:
            for sid, data in showtimes.items():
                f.write(f"{sid},{data['movie_id']},{data['auditorium']},{data['time']},{data['seats']}\n")
        # bookings -> booking.txt (BookingID,CustomerName,ShowtimeID,Seats,TotalPrice,Status)
        with open("booking.txt", "w", encoding="utf-8") as f:
            for b in bookings_manager:
                f.write(f"{b['booking_id']},{b['customer']},{b['showtime_id']},{b['seats']},{b['price']},{b['status']}\n")
        # settings
        with open("setting.txt", "w", encoding="utf-8") as f:
            f.write(f"{ticket_price},{discount_rate}\n")
        print("Data saved successfully!")
    except Exception as e:
        print("Error: Could not save data!", e)

def load_data(): # Loading data from text files into variables within the program
    global movies, showtimes, bookings_manager, ticket_price, discount_rate
    movies = {}
    showtimes = {}
    bookings_manager = []
    # load movies
    try:
        with open("movie.txt", "r", encoding="utf-8") as f:
            for line in f:
                parts = [p.strip() for p in line.strip().split(",")]
                if len(parts) >= 6:
                    mid = parts[0]
                    movies[mid] = {"title": parts[1], "genre": parts[2], "date": parts[3], "time": parts[4], "price": parts[5]}
    except FileNotFoundError:
        pass
    # load showtimes
    try:
        with open("showtime.txt", "r", encoding="utf-8") as f:
            for line in f:
                parts = [p.strip() for p in line.strip().split(",")]
                if len(parts) >= 5:
                    sid = parts[0]
                    # Parse seats to integer when possible so comparisons work later
                    seats_raw = parts[4]
                    try:
                        seats_val = int(seats_raw)
                    except Exception:
                        try:
                            seats_val = int(float(seats_raw))
                        except Exception:
                            seats_val = 0
                    showtimes[sid] = {"movie_id": parts[1], "auditorium": parts[2], "time": parts[3], "seats": seats_val}
    except FileNotFoundError:
        pass
    # load bookings
    try:
        with open("booking.txt", "r", encoding="utf-8") as f:
            for line in f:
                parts = [p.strip() for p in line.strip().split(",")]
                if len(parts) >= 6:
                    # parts expected: BookingID,CustomerName,ShowtimeID,Seats,TotalPrice,Status
                    booking_id = parts[0]
                    customer = parts[1]
                    showtime_id = parts[2]
                    seats = parts[3]
                    # Parse price to float if possible; fallback to 0.0 on parse error
                    price_raw = parts[4] if len(parts) > 4 else "0"
                    try:
                        price_val = float(price_raw)
                    except Exception:
                        price_val = 0.0
                    status = parts[5] if len(parts) > 5 else ""
                    bookings_manager.append({"booking_id": booking_id, "customer": customer, "showtime_id": showtime_id, "seats": seats, "price": price_val, "status": status})
    except FileNotFoundError:
        pass
    # load settings
    try:
        with open("setting.txt", "r", encoding="utf-8") as f:
            parts = f.readline().strip().split(",")
            if len(parts) >= 2:
                ticket_price = float(parts[0])
                discount_rate = float(parts[1])
    except FileNotFoundError:
        pass
    print("Data loaded successfully!")

def validate_text(text, field, min_len=1): # function for check if the input is correct in text
    if not text or not text.strip():
        print(f"Error: {field} is required!"); return False
    if len(text.strip()) < min_len:
        print(f"Error: {field} too short!"); return False
    for char in text.strip():
        if not (char.isalnum() or char.isspace()):
            print(f"Error: {field} contains invalid characters!"); return False
    return True

def validate_time(time_str):  # function for check if the input is correct in time
    if not time_str or not time_str.strip():
        print("Error: Time is required!"); return False
    time_str = time_str.strip()
    # Allow HH:MM and also formats like 07:00PM - basic check for colon
    if ":" not in time_str:
        print("Error: Invalid time format! Use HH:MM or H:MMAM/PM (e.g., 14:30 or 07:00PM)"); return False
    return True

def validate_number(num_str, field, min_val=1, max_val=None):
    if not num_str or not num_str.strip():
        print(f"Error: {field} is required!"); return None
    try:
        num = int(num_str.strip())
        if num < min_val:
            print(f"Error: {field} must be at least {min_val}!"); return None
        if max_val and num > max_val:
            print(f"Error: {field} cannot exceed {max_val}!"); return None
        return num
    except:
        print(f"Error: {field} must be a valid number!"); return None

def validate_price(price_str, field):
    if not price_str or not price_str.strip():
        print(f"Error: {field} is required!"); return None
    try:
        price = float(price_str.strip())
        if price < 0:
            print(f"Error: {field} cannot be negative!"); return None
        return price
    except:
        print(f"Error: {field} must be a valid number!"); return None

def get_next_id(data_dict, prefix):
    # Used to generate a new sequence number (ID) based on values in a dictionary
    # prefix e.g. 'M' or 'S'
    if not data_dict:
        return prefix + "001"
    numeric_ids = []
    for k in data_dict.keys():
        # accept keys like M001 or just numeric '1'
        s = ''.join([c for c in k if c.isdigit()])
        if s:
            numeric_ids.append(int(s))
    next_num = max(numeric_ids) + 1 if numeric_ids else 1
    return prefix + str(next_num).zfill(3)

def reindex_ids(data_dict, prefix):
    # Used to renumber , re-index keys in a dictionary sequentially
    if not data_dict:
        return {}
    new = {}
    i = 1
    for k, v in data_dict.items():
        new_id = prefix + str(i).zfill(3)
        new[new_id] = v
        i += 1
    return new

def add_movie(title, genre, duration, time, date, price): # to add movies and verify the input
    if not validate_text(title, "Title", 1): return
    if not validate_text(genre, "Genre", 1): return
    duration_val = validate_number(duration, "Duration", 1, 500)
    if duration_val is None: return
    price_val = validate_price(price, "Price")
    if price_val is None: return
    movie_id = get_next_id(movies, "M")
    movies[movie_id] = {"title": title.strip(), "genre": genre.strip(), "duration": duration_val, "time": time.strip(),"date": date.strip(),  "price": f"{price_val:.2f}"}
    print(f"Movie '{title.strip()}' added! (ID: {movie_id})")
    save_data()

def update_movie(movie_id, title=None, genre=None, duration=None, date=None, time=None, price=None):
    if not movie_id or movie_id not in movies:
        print("Error: Movie not found!"); return
    updated = False
    if title and title.strip() and validate_text(title, "Title", 1):
        movies[movie_id]["title"] = title.strip(); updated = True
    if genre and genre.strip() and validate_text(genre, "Genre", 1):
        movies[movie_id]["genre"] = genre.strip(); updated = True
    if duration and duration.strip():
        duration_val = validate_number(duration, "Duration", 1, 500)
        if duration_val is not None:
            movies[movie_id]["duration"] = duration_val; updated = True
    if date and date.strip():
        movies[movie_id]["date"] = date.strip(); updated = True
    if time and time.strip() and validate_time(time):
        movies[movie_id]["time"] = time.strip(); updated = True
    if price and price.strip():
        price_val = validate_price(price, "Price")
        if price_val is not None:
            movies[movie_id]["price"] = f"{price_val:.2f}"; updated = True
    if updated:
        print(f"Movie {movie_id} updated!")
        save_data()
    else:
        print("No updates made")

def remove_movie(movie_id):
    global movies, showtimes
    if not movie_id or movie_id not in movies:
        print("Error: Movie not found!"); return
    del movies[movie_id]
    for k in list(showtimes.keys()):
        if showtimes[k]["movie_id"] == movie_id:
            del showtimes[k]
    movies = reindex_ids(movies, "M")
    showtimes = reindex_ids(showtimes, "S")
    print(f"Movie removed and IDs reindexed!")
    save_data()

def view_movies_manager():
    if not movies:
        print("No movies available.")
    else:
        print("\n--- MOVIES ---")
        for mid, d in movies.items():
            print(f"ID: {mid} | {d['title']} | {d['genre']} | {d.get('duration','')}min | Time: {d.get('time','')} | Date: {d.get('date','')} | Price: {d.get('price','')}")

def movies_menu():
    while True:
        print("\n=== MOVIES (Manager) ===\n1. Add  2. Update  3. Remove  4. View  5. Back")
        c = input("Option: ").strip()
        if c == "1":
            add_movie(input("Title: ").strip().capitalize(),
                       input("Genre: ").strip().capitalize(),
                         input("Duration (min): ").strip(),
                           input("Time: ").strip(),
                            input("Date (YYYY-MM-DD): ").strip(),
                            input("Price: ").strip())
        elif c == "2":
            view_movies_manager()
            update_movie(input("ID: ").strip().upper(), input("New Title (skip): ").strip().upper() or None,
                        input("New Genre (skip): ").strip() or None, input("New Duration (skip): ").strip() or None, 
                        input("New Time (skip): ").strip() or None,
                        input("New Date (skip): ").strip() or None,
                        input("New Price (skip): ").strip() or None)
        elif c == "3":
            view_movies_manager()
            remove_movie(input("Movie ID: ").strip().upper())
        elif c == "4":
            view_movies_manager()
        elif c == "5":
            break
        else:
            print("Error: Invalid option!")

def add_showtime(mid, auditorium, time):
    if not mid or mid not in movies:
        print("Error: Movie not found!"); return
    if not validate_text(auditorium, "Auditorium", 1): return
    if not validate_time(time): return
    sid = get_next_id(showtimes, "S")
    showtimes[sid] = {"movie_id": mid, "auditorium": auditorium.strip(), "time": time.strip(), "seats": 50}
    print(f"Showtime added for '{movies[mid]['title']}' at {time.strip()} (ID: {sid})")
    save_data()

def update_showtime(sid, mid=None, auditorium=None, time=None):
    if not sid or sid not in showtimes:
        print("Error: Showtime not found!"); return
    updated = False
    if mid and mid.strip():
        if mid not in movies:
            print("Error: Movie not found!")
        else:
            showtimes[sid]["movie_id"] = mid
            updated = True
    if auditorium and auditorium.strip() and validate_text(auditorium, "Auditorium", 1):
        showtimes[sid]["auditorium"] = auditorium.strip(); updated = True
    if time and time.strip() and validate_time(time):
        showtimes[sid]["time"] = time.strip(); updated = True
    if updated:
        print(f"Showtime {sid} updated!"); save_data()
    else:
        print("No updates made")

def remove_showtime(sid):
    global showtimes
    if not sid or sid not in showtimes:
        print("Error: Showtime not found!"); return
    del showtimes[sid]
    showtimes = reindex_ids(showtimes, "S")
    print(f"Showtime removed and IDs reindexed!")
    save_data()

def view_showtimes_manager():
    if not showtimes:
        print("No showtimes available.")
    else:
        print("\n--- SHOWTIMES ---")
        for sid, d in showtimes.items():
            movie_title = movies[d['movie_id']]['title'] if d['movie_id'] in movies else "Deleted"
            print(f"ID: {sid} | {movie_title} | {d['auditorium']} | {d['time']} | Seats: {d['seats']}")

def showtimes_menu():
    while True:
        print("\n=== SHOWTIMES (Manager) ===\n1. Add  2. Update  3. Remove  4. View  5. Back")
        c = input("Option: ").strip()
        if c == "1":
            view_movies_manager()
            add_showtime(input("Movie ID: ").strip().upper()
            , input("Auditorium (A001): ").strip().upper()
            , input("Time (HH:MM or 7:00PM): ").strip().upper())
        elif c == "2":
            view_showtimes_manager()
            update_showtime(input("ID: ").strip().upper(),
                           input("Movie ID (skip): ").strip().upper() or None,
                           input("Auditorium (skip): ").strip().upper() or None,
                           input("Time (skip): ").strip().upper() or None)
        elif c == "3":
            view_showtimes_manager()
            remove_showtime(input("Showtime ID: ").strip().upper())
        elif c == "4":
            view_showtimes_manager()
        elif c == "5":
            break
        else:
            print("Error: Invalid option!")

def set_ticket_price(price):
    price_val = validate_price(price, "Ticket Price")
    if price_val is not None:
        global ticket_price
        ticket_price = price_val
        print(f"Ticket price set to ${price_val:.2f}")
        save_data()

def set_discount(discount):
    discount_val = validate_price(discount, "Discount")
    if discount_val is not None:
        if discount_val > 100:
            print("Error: Discount cannot exceed 100%!"); return
        global discount_rate
        discount_rate = discount_val
        print(f"Discount set to {discount_val}%")
        save_data()

def manager_book_ticket(sid, customer, num):
    if not sid or sid not in showtimes:
        print("Error: Showtime not found!"); return
    if not validate_text(customer, "Customer Name", 2): return
    num_val = validate_number(num, "Number of Tickets", 1, 20)
    if num_val is None: return
    if showtimes[sid]["seats"] >= num_val:
        showtimes[sid]["seats"] -= num_val
        price = ticket_price * num_val * (1 - discount_rate / 100)
        # generate booking id
        # ensure unique booking ids in manager bookings_manager list
        existing = [int(''.join([c for c in b['booking_id'] if c.isdigit()])) for b in bookings_manager] if bookings_manager else []
        next_num = max(existing) + 1 if existing else 1
        booking_id = "B" + str(next_num).zfill(3)
        bookings_manager.append({"booking_id": booking_id, "customer": customer.strip(), "showtime_id": sid, "seats": str(num_val), "price": price, "status": "Confirmed"})
        print(f"Booking confirmed for {customer.strip()}! Total: ${price:.2f}")
        save_data()
    else:
        print(f"Error: Not enough seats! Available: {showtimes[sid]['seats']}")

def view_bookings_manager():
    if not bookings_manager:
        print("No bookings yet.")
    else:
        print("\n--- BOOKINGS ---")
        total = 0
        for b in bookings_manager:
            if b["showtime_id"] in showtimes and showtimes[b["showtime_id"]]["movie_id"] in movies:
                movie = movies[showtimes[b["showtime_id"]]["movie_id"]]["title"]
            else:
                movie = "Deleted"
            # Ensure price is numeric for display and total aggregation
            try:
                price_val = float(b.get('price', 0))
            except Exception:
                price_val = 0.0
            print(f"{b['booking_id']} | {b['customer']} | {movie} | {b['seats']} Ztickets | ${price_val:.2f} | {b['status']}")
            total += price_val
        print(f"\nTotal Revenue: ${total:.2f}")

def tickets_menu():
    while True:
        print("\n=== TICKETS (Manager) ===\n1. Set Price  2. Set Discount  3. Book  4. Reports  5. Back")
        c = input("Option: ").strip()
        if c == "1":
            set_ticket_price(input("Price: $").strip())
        elif c == "2":
            set_discount(input("Discount %: ").strip())
        elif c == "3":
            view_showtimes_manager()
            manager_book_ticket(input("Showtime ID: ").strip().upper(),
                                input("Customer: ").strip().capitalize(),
                                input("Tickets: ").strip())
        elif c == "4":
            view_bookings_manager()
        elif c == "5":
            break
        else:
            print("Error: Invalid option!")

def manager_menu_flow():
    load_data()
    while True:
        print("\n========== CINEMA MANAGER ==========")
        print("1. Movies  2. Showtimes  3. Tickets  4. Customers  5. Back")
        c = input("Section: ").strip()
        if c == "1":
            movies_menu()
        elif c == "2":
            showtimes_menu()
        elif c == "3":
            tickets_menu()
        elif c == "4":
            read_customers()
        elif c == "5":
            break
        else:
            print("Error: Invalid option!")

# --------------------------------------------------------------------------------------
# --- Technician ---
# --------------------------------------------------------------------------------------
# ===========================================
# Cinema Ticket Booking and Management System (CTBMS)
# Simplified Version for Year 1 Computer Science Students
# Files used: movie.txt and equipment_logs.txt
# ===========================================

# Function 1: View Movie List
def view_movies_technician():
    try:
        with open("movie.txt", "r", encoding="utf-8") as file:
            print("\n=== Movie List ===")
            for line in file:
                line = line.strip()
                if line == "" or line.startswith("#"):
                    continue
                parts = [p.strip() for p in line.split(",")]
                # Expect 6 parts per unified format
                if len(parts) >= 6:
                    movie_id, name, genre, date, time, price = parts[:6]
                    print(f"{movie_id} | {name} | {time} | {date} | {price}")
                else:
                    print("Invalid data format in movie.txt.")
    except FileNotFoundError:
        print("Error: movie.txt not found!")

# Function 2: View Equipment Log Records
def view_equipment_logs():
    try:
        with open("equipment_logs.txt", "r", encoding="utf-8") as file:
            print("\n=== Equipment Logs ===")
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = [p.strip() for p in line.split(",")]
                if len(parts) >= 3:
                    auditorium, status, issue = parts[:3]
                    print(f"Auditorium: {auditorium} | Status: {status} | Issue: {issue}")
                else:
                    print("Invalid data format in equipment_logs.txt.")
    except FileNotFoundError:
        print("Error: equipment_logs.txt not found!")

# Function 3: Report a New Technical Issue
def report_technical_issue():
    hall_input = input("Enter hall number (1–20): ").strip()
    if hall_input.isdigit():
        hall_number = int(hall_input)
        if 1 <= hall_number <= 20:
            hall = "A" + str(hall_number).zfill(3)  # A001, A002, ...
        else:
            print("Hall number must be between 1 and 20.")
            return
    else:
        print("Invalid input! Please enter a number between 1 and 20.")
        return

    issues = ["projector", "sound", "air conditioner"]
    issue = input("Enter issue type (projector / sound / air conditioner): ").strip().lower()

    if issue not in issues:
        print("Invalid issue type! Please enter projector, sound, or air conditioner.")
        return

    status = "Pending"

    # Append the issue report to equipment_logs.txt
    try:
        with open("equipment_logs.txt", "a", encoding="utf-8") as file:
            file.write(f"{hall},{status},{issue}\n")
        print(f"Issue reported successfully for {hall} ({issue}, {status}).")
    except:
        print("Error writing to equipment_logs.txt!")


# Function 4: Confirm Equipment Readiness
def confirm_equipment_readiness():
    hall_input = input("Enter hall number (1–20): ").strip()
    if hall_input.isdigit():
        hall_number = int(hall_input)
        if 1 <= hall_number <= 20:
            hall = "A" + str(hall_number).zfill(3)
        else:
            print("Hall number must be between 1 and 20.")
            return
    else:
        print("Invalid input! Please enter a number between 1 and 20.")
        return

    status = "Ready"
    issue = "none"

    try:
        with open("equipment_logs.txt", "a", encoding="utf-8") as file:
            file.write(f"{hall},{status},{issue}\n")
        print(f"Equipment for {hall} marked as ready.")
    except:
        print("Error writing to equipment_logs.txt!")


# Function 5: Update Equipment Status
def update_equipment_status():
    hall_input = input("Enter hall number (1–20): ").strip()
    if hall_input.isdigit():
        hall_number = int(hall_input)
        if 1 <= hall_number <= 20:
            hall = "A" + str(hall_number).zfill(3)
        else:
            print("Hall number must be between 1 and 20.")
            return
    else:
        print("Invalid input! Please enter a number between 1 and 20.")
        return

    status_options = ["Under Maintenance", "Resolved"]
    new_status = input("Enter new status (Under Maintenance / Resolved): ").strip().capitalize()

    if new_status not in status_options:
        print("Invalid status! Please enter Under Maintenance or Resolved.")
        return

    try:
        with open("equipment_logs.txt", "r", encoding="utf-8") as file:
            lines = file.readlines()

        updated = False
        with open("equipment_logs.txt", "w", encoding="utf-8") as file:
            for line in lines:
                parts = [p.strip() for p in line.strip().split(",")]
                if len(parts) >= 3 and parts[0] == hall:
                    file.write(f"{hall},{new_status},{parts[2]}\n")
                    updated = True
                else:
                    file.write(line)
            if not updated:
                file.write(f"{hall},{new_status},none\n")
                print("No existing record found for this hall; new record added.")

        print(f"Status updated successfully for {hall} ({new_status}).")

    except FileNotFoundError:
        print("Error: equipment_logs.txt not found!")
    except:
        print("Error updating equipment_logs.txt!")


# Technician Issue Report
def technician_issue_report():
    print("\n=== TECHNICIAN ISSUE REPORT ===")
    try:
        with open("equipment_logs.txt", "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]
            if not lines:
                print("No records found.")
                return

            total_issues = 0
            pending = 0
            resolved = 0

            for line in lines:
                parts = [p.strip() for p in line.split(",")]
                if len(parts) >= 3:
                    _, status, issue = parts[:3]
                    if issue.lower() != "none":
                        total_issues += 1
                    if status.lower() in ["pending", "under maintenance"]:
                        pending += 1
                    elif status.lower() in ["ready", "resolved"]:
                        resolved += 1

            print(f"Total Equipment Records: {len(lines)}")
            print(f"Total Issues Reported: {total_issues}")
            print(f"Pending / Under Maintenance: {pending}")
            print(f"Resolved / Ready: {resolved}")

    except FileNotFoundError:
        print("Error: equipment_logs.txt not found!")

# Technician Main Menu
def technician_menu_flow():
    while True:
        print("\n=== CINEMA TECHNICIAN MENU ===")
        print("1. View Movies")
        print("2. View Equipment Logs")
        print("3. Report Technical Issue")
        print("4. Confirm Equipment Readiness")
        print("5. Update Equipment Status")
        print("6. View Issue Report") 
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            view_movies_technician()
        elif choice == "2":
            view_equipment_logs()
        elif choice == "3":
            report_technical_issue()
        elif choice == "4":
            confirm_equipment_readiness()
        elif choice == "5":
            update_equipment_status()
        elif choice == "6":
            technician_issue_report()
        elif choice == "7":
            print("Exiting technician menu...")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")

# --------------------------------------------------------------------------------------
# --- File Initialization Function ---
# --------------------------------------------------------------------------------------

def create_files_if_missing():
    # 1. Movie file
    try:
        open("movie.txt", "r", encoding="utf-8").close()
    except FileNotFoundError:
        with open("movie.txt", "w", encoding="utf-8") as f:
            f.write("M001,Spider-Man,Action,2025-10-15,07:00PM,15\n")
            f.write("M002,The Notebook,Romance,2025-10-16,06:00PM,12\n")
            f.write("M003,Inception,Sci-Fi,2025-10-17,09:00PM,18\n")

    # 2. Showtime file
    try:
        open("showtime.txt", "r", encoding="utf-8").close()
    except FileNotFoundError:
        with open("showtime.txt", "w", encoding="utf-8") as f:
            f.write("S001,M001,Aud1,07:00PM,50\n")
            f.write("S002,M002,Aud2,06:00PM,45\n")
            f.write("S003,M003,Aud3,09:00PM,60\n")

    # 3. Booking file
    try:
        open("booking.txt", "r", encoding="utf-8").close()
    except FileNotFoundError:
        with open("booking.txt", "w", encoding="utf-8") as f:
            pass  # empty initially

    # 4. Customer file
    try:
        open("customer.txt", "r", encoding="utf-8").close()
    except FileNotFoundError:
        with open("customer.txt", "w", encoding="utf-8") as f:
            f.write("C001,Ali Ahmed,0123456789,ali@example.com\n")

    # 5. Equipment logs file
    try:
        open("equipment_logs.txt", "r", encoding="utf-8").close()
    except FileNotFoundError:
        with open("equipment_logs.txt", "w", encoding="utf-8") as f:
            f.write("A001,Ready,none\n")

    # 6. Settings file (ticket price and discount)
    try:
        open("setting.txt", "r", encoding="utf-8").close()
    except FileNotFoundError:
        with open("setting.txt", "w", encoding="utf-8") as f:
            f.write("10,0\n")  # Default ticket price and discount

    print("All necessary files are ready.")


# --------------------------------------------------------------------------------------
# --- Main Program ---
# --------------------------------------------------------------------------------------

def main():
    create_files_if_missing()
    while True:
        print("\n" + "="*60)
        print("       CINEMA MANAGEMENT SYSTEM - MAIN MENU")
        print("="*60)
        print("1. Customer")
        print("2. Clerk")
        print("3. Manager")
        print("4. Technician")
        print("5. Exit")

        choice = input("Choose role (1-5): ").strip()

        if choice == "1":
            customer_menu_flow()
        elif choice == "2":
            clerk_menu_flow()
        elif choice == "3":
            manager_menu_flow()
        elif choice == "4":
            technician_menu_flow()
        elif choice == "5":
            print("Goodbye! System closing...")
            break
        else:
            print("Invalid choice! Please enter 1–5.")

# Run the main program
if __name__ == "__main__":
        main()
