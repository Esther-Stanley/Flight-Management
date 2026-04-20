import streamlit as st
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont
import io # (useful when you want to manipulate or pass data without saving it to the disk.)

st.write("""# E.R.A.S Flight :airplane:
Travel anywhere, anytime, seamlessly""")

# Initializing Cabin class value
# st.session_state['Cabin class']=="choose cabin class" 
isGenerateButtonClicked = False
# Declare session state to keep track of the form data
if 'depart' not in st.session_state:
    st.session_state['Departure Location'] = None
if 'arrive' not in st.session_state:
    st.session_state['Arrival Location'] = None
if 'total_passengers' not in st.session_state:
    st.session_state['Total Passengers'] = None   
if 'depart_date' not in st.session_state:
    st.session_state['Depart date'] = None
if 'arrive_date' not in st.session_state:
    st.session_state['Arrival date'] = None
if 'flight_image' not in st.session_state:
    st.session_state['flight_image'] = None
if 'flight_class' not in st.session_state:
    st.session_state['flight_class'] = None
if 'Cabin class' not in st.session_state:
    st.session_state['Cabin class'] = "choose cabin class"
if 'Name' not in st.session_state:
    st.session_state['Name'] = None
if 'Age' not in st.session_state:
    st.session_state['Age'] = None
if 'Contact' not in st.session_state:
    st.session_state['Contact'] = None
if 'Food' not in st.session_state:
    st.session_state['Food'] = None
if 'Beverage' not in st.session_state:
    st.session_state['Beverage'] = None
if 'Prize' not in st.session_state:
    st.session_state['Prize'] = None
 
on = st.checkbox("One way flight :left_right_arrow:")
today = datetime.today().date() 
# Form inputs 
if on:
    col1, col2 = st.columns(2) 
    with col1:
        depart = st.selectbox('Departure Location : ', ('choose location', 'Dubai', 'Sharjah', 'Trivandrum(TRV)', 'Kochi(COK)'))
    with col2:
        arrive = st.selectbox('Arrival Location : ', ('choose location', 'Dubai', 'Sharjah', 'Trivandrum(TRV)', 'Kochi(COK)'))
    depart_date = st.date_input("Depart date : ", min_value=today)
    col1, col2, col3 = st.columns(3)
    with col1:
        adults = st.number_input("Number of adults (Ages 12+):", min_value=1, step=1)
    with col2:
        child = st.number_input("Number of children (Ages 2-11):", min_value=0, step=1)
    with col3:
        infant = st.number_input("Number of infants (Ages under 2):", min_value=0, step=1)
        if infant > adults: 
            st.warning("Maximum of " + str(adults) + " infants only")
    total_passengers=adults+child+infant 
else:
    col1, col2 = st.columns(2)
    with col1:
        depart = st.selectbox('Departure Location : ', ('choose location', 'Dubai', 'Sharjah', 'Trivandrum(TRV)', 'Kochi(COK)'))
    with col2:
        arrive = st.selectbox('Arrival Location : ', ('choose location', 'Dubai', 'Sharjah', 'Trivandrum(TRV)', 'Kochi(COK)'))
    col1, col2 = st.columns(2)
    with col1:
        depart_date = st.date_input("Depart date : ", min_value=today)
    with col2:
        arrive_date = st.date_input("Arrival date : ", min_value=today)
    col1, col2, col3 = st.columns(3)
    with col1:
        adults = st.number_input("Number of adults (Ages 12+):", min_value=1, step=1)
    with col2:
        child = st.number_input("Number of children (Ages 2-11):", min_value=0, step=1)
    with col3:
        infant = st.number_input("Number of infants (Ages under 2):", min_value=0, step=1)
        if infant > adults:
            st.warning("Maximum of " + str(adults) + " infants only")
    total_passengers=adults+child+infant

# Validating locations
if depart == arrive and depart != 'choose location':
    st.warning("Please enter a valid location")
elif depart == 'Dubai' and arrive == 'Sharjah':
    st.warning("Please enter a valid location")
elif depart == 'Sharjah' and arrive == 'Dubai':
    st.warning("Please enter a valid location")

# Define flight images dictionary
dict = {
    "DXB-TRV1": "Images/One - DXB TRV.jpg", "SHJ-TRV1": "Images/One - SHJ TRV.jpg",
    "TRV-DXB1": "Images/One - TRV DXB.jpg", "TRV-SHJ1": "Images/One TRV SHJ.jpg",
    "DXB-COK1": "Images/One - DXB COK.jpg", "SHJ-COK1": "Images/One - SHJ COK.jpg",
    "COK-SHJ1": "Images/One - COK SHJ.jpg", "COK-DXB1": "Images/One - COK DXB.jpg",
    "DXB-TRV2": "Images/Both - DXB TRV.jpg", "DXB-COK2": "Images/Both - DXB COK.jpg",
    "SHJ-TRV2": "Images/Both - SHJ TRV.jpg", "SHJ-COK2": "Images/Both - SHJ COK.jpg"
} 

d = {
    "Images/One - DXB TRV.jpg": "DXB-TRV1", "Images/One - SHJ TRV.jpg": "SHJ-TRV1",
    "Images/One - TRV DXB.jpg": "TRV-DXB1", "Images/One TRV SHJ.jpg": "TRV-SHJ1",
    "Images/One - DXB COK.jpg": "DXB-COK1", "Images/One - SHJ COK.jpg": "SHJ-COK1",
    "Images/One - COK SHJ.jpg": "COK-SHJ1", "Images/One - COK DXB.jpg": "COK-DXB1",
    "Images/Both - DXB TRV.jpg": "DXB-TRV2", "Images/Both - DXB COK.jpg": "DXB-COK2",
    "Images/Both - SHJ TRV.jpg": "SHJ-TRV2", "Images/Both - SHJ COK.jpg": "SHJ-COK2"
} 

prize_dict = {
    "DXB-TRV1F": "12300", "SHJ-TRV1F": "12290",
    "DXB-TRV1B": "5390", "SHJ-TRV1B": "5120",
    "DXB-TRV1E": "1440", "SHJ-TRV1E": "1430",
    "TRV-DXB1F": "13440", "TRV-SHJ1F": "13340",
    "TRV-DXB1B": "5220", "TRV-SHJ1B": "5310",
    "TRV-DXB1E": "1390", "TRV-SHJ1E": "1430",
    "DXB-COK1F": "13340", "SHJ-COK1F": "12340",
    "DXB-COK1B": "5380", "SHJ-COK1B": "5460",
    "DXB-COK1E": "1590", "SHJ-COK1E": "1590",
    "COK-SHJ1F": "12340", "COK-DXB1F": "12300",
    "COK-SHJ1B": "5320", "COK-DXB1B": "5620",
    "COK-SHJ1E": "1490", "COK-DXB1E": "1500",
    "DXB-TRV2F": "24680", "DXB-COK2F": "24890",
    "DXB-TRV2B": "10640", "DXB-COK2B": "11970",
    "DXB-TRV2E": "2980", "DXB-COK2E": "2780",
    "SHJ-TRV2F": "24690", "SHJ-COK2F": "24680",
    "SHJ-TRV2B": "11750", "SHJ-COK2B": "10780",
    "SHJ-TRV2E": "2980", "SHJ-COK2E": "3080"
} 

# Handle form submission
if st.button('Submit'):
    if depart != 'choose location' and arrive != 'choose location':
        if on:  # One way flight 
            if depart == 'Dubai' and arrive == 'Trivandrum(TRV)':
                st.session_state['flight_image'] = dict["DXB-TRV1"] 
            elif depart == 'Sharjah' and arrive == 'Trivandrum(TRV)':
                st.session_state['flight_image'] = dict["SHJ-TRV1"]
            elif depart == 'Trivandrum(TRV)' and arrive == 'Dubai':
                st.session_state['flight_image'] = dict["TRV-DXB1"]
            elif depart == 'Trivandrum(TRV)' and arrive == 'Sharjah':
                st.session_state['flight_image'] = dict["TRV-SHJ1"]
            elif depart == 'Dubai' and arrive == 'Kochi(COK)':
                st.session_state['flight_image'] = dict["DXB-COK1"]
            elif depart == 'Sharjah' and arrive == 'Kochi(COK)':
                st.session_state['flight_image'] = dict["SHJ-COK1"]
            elif depart == 'Kochi(COK)' and arrive == 'Sharjah':
                st.session_state['flight_image'] = dict["COK-SHJ1"]
            elif depart == 'Kochi(COK)' and arrive == 'Dubai':
                st.session_state['flight_image'] = dict["COK-DXB1"]
            else:
                st.session_state['flight_image'] = "Images/No flights.jpg"
        else:  # Round trip flight
            if depart == 'Dubai' and arrive == 'Trivandrum(TRV)':
                st.session_state['flight_image'] = dict["DXB-TRV2"]
            elif depart == 'Dubai' and arrive == 'Kochi(COK)':
                st.session_state['flight_image'] = dict["DXB-COK2"]
            elif depart == 'Sharjah' and arrive == 'Trivandrum(TRV)':
                st.session_state['flight_image'] = dict["SHJ-TRV2"]
            elif depart == 'Sharjah' and arrive == 'Kochi(COK)':
                st.session_state['flight_image'] = dict["SHJ-COK2"]
            else:
                st.session_state['flight_image'] = "Images/No flights.jpg"
    else:
        st.warning("Please fill in the above details")

# Only show the cabin class dropdown and the image after submission
if st.session_state['flight_image'] is not None:
    # Display flight image after submission 
    st.image(st.session_state['flight_image'])

    # Select cabin class after submitting
    if st.session_state['flight_image'] != "Images/No flights.jpg":
        cabin_class = st.selectbox('Cabin class : ', ('choose cabin class', 'First class', 'Business class', 'Economy class'))
        st.session_state['Cabin class'] = cabin_class
    # Save selected cabin class to session state
    st.session_state['Departure Location'] = depart
    st.session_state['Arrival Location'] = arrive
    st.session_state['Total passengers'] = total_passengers
    st.session_state['Depart date'] = depart_date
    #st.session_state['Cabin class'] = cabin_class 
    
    if not on: 
        st.session_state['Arrival date']= arrive_date 

    if st.session_state['flight_image'] != "Images/No flights.jpg":
        if st.session_state['Cabin class']!="choose cabin class":
            if st.session_state['Cabin class']=='First class':
                prize=d[st.session_state['flight_image']]+str("F") 
            elif st.session_state['Cabin class']=='Business class':
                prize=d[st.session_state['flight_image']]+str("B")
            elif st.session_state['Cabin class']=='Economy class':
                prize=d[st.session_state['flight_image']]+str("E") 
    
            # Passenger details
            for i in range(total_passengers):
                name=st.text_input(f"Enter name of passenger {i+1} :")
                age=st.text_input(f"Enter age of passenger  {i+1} :")
                contact=st.text_input(f"Enter contact number of passenger {i+1} :") 
                if age<str(2):
                    continue 
                elif age>str(2): 
                    prize=prize_dict[prize] 
                    #st.session_state['Prize']=prize 

            for i in range(total_passengers):  # Loop through all passengers
                st.session_state['Name'] = name 
                st.session_state['Age'] = age
                st.session_state['Contact'] = contact

    if st.session_state['flight_image'] != "Images/No flights.jpg":
        if st.session_state['Cabin class']!="choose cabin class":    
        # Food menu
            st.write("##### RESERVE YOUR TRAY TABLES!!")
            st.write('''                       
                    ###### MEALS ON BOARD "
                        Pre book your meals from our specially curated menu
                        consisting of classics, snacks and regional favourites.
                        The revamped inflight food offering sets a new standard
                        for customer experience that ensures quicker on-board
                        service, greater customer engagement, and reduced food wastage.''')
            
            if st.session_state['Cabin class'] == 'First class':
                st.write("""
                ###### CLASSICS 
                1. Chicken/MUTTON DUM BIRYANI 
                2. Chicken/MUTTON BIRYANI 
                3. Chicken ALFREDO 
                4. PINK SAUCE PASTA
                5. WHITE SAUCE PASTA  
                6. Chicken/VEG FRIED RICE 
                7. PAV BHAJI
                8. CHOLE BHATTURE 
                9. STEAMED RICE AND MEAT GRILL 
                10. IDLY AND SAMBAR 
                11. MASALA DOSA 
                12. Chicken BUTTER MASALA AND NAAN
                13. PANEER BUTTER MASALA AND NAAN 
                14. ZINGR WRAP 
                15. BROASTED Chicken 

                ###### SIDES
                1. FRUIT BOWL 
                2. SALAD 
                3. Chicken SALAD 
                4. Chicken NUGGETS
                5. Chicken STRIPS 
                6. Chicken/VEG ROLLS 
                7. PAPDI CHAAT
                8. DAHI VADA
                9. MOMOS
                10. Chicken/VEG SPRING ROLLS

                ###### BEVERAGES
                1. HOT COFFEE
                2. BOTTLED WATER
                3. HOT TEA
                4. COLD COFFEE
                5. HOT CHOCOLATE
                6. BADAM MILK / ROSE MILK
                7. AMERICANO
                8. ESPRESSO
                9. CAPPUCINO
                10. FRAPPUCCINO
                11. ICED CARAMEL MACCHIATO 
                12. MOCHA 
                13. KARAK TEA
                14. MASALA TEA 

                ###### DESSERTS
                1. CHOCOLATE/ VANILLA / STRAWBERRY / BUTTERSCOTCH ICE CREAM 
                2. CHOCOLATE/VANILLA / BUTTERSCOTCH / STRAWBERRY
                3. BROWNIES 
                4. RED VELVET CAKE SLICE
                5. CHOCOLATE CAKE SLICE
                6. VANILLA CAKE SLICE 
                7. CAKE POPS 
                8. ROCKY ROAD
                9. LAVA CAKE 

                ###### ADDITIONALS
                1. MALTESERS CHOCOLATE BAG
                2. TWIX CANDY BAG
                3. KINDER BUENO BAR
                4. NACHOS CHIPS
                5. LAYS BLUE CHIPS 
                6. LAYS YELLOW CHIPS
                7. LAYS RED CHIPS 
                8. CHEESE BALLS
                9. CRACKERS
                """)

                first_food=("Chicken/MUTTON DUM BIRYANI", "Chicken/MUTTON BIRYANI", "Chicken ALFREDO", "PINK SAUCE PASTA", "WHITE SAUCE PASTA"  
                "Chicken/VEG FRIED RICE", "PAV BHAJI", "CHOLE BHATTURE", "STEAMED RICE AND MEAT GRILL", "IDLY AND SAMBAR", "MASALA DOSA"
                "Chicken BUTTER MASALA AND NAAN", "PANEER BUTTER MASALA AND NAAN", "ZINGR WRAP", "BROASTED Chicken", "FRUIT BOWL", "SALAD"
                "Chicken SALAD", "Chicken NUGGETS", "Chicken STRIPS", "Chicken/VEG ROLLS", "PAPDI CHAAT", "DAHI VADA", "MOMOS"
                "Chicken/VEG SPRING ROLLS", "CHOCOLATE/VANILLA/STRAWBERRY/BUTTERSCOTCH ICE CREAM",  "CHOCOLATE/VANILLA/BUTTERSCOTCH/STRAWBERRY"
                "BROWNIES",  "RED VELVET CAKE SLICE",  "CHOCOLATE CAKE SLICE",  "VANILLA CAKE SLICE",  "CAKE POPS",  "ROCKY ROAD",  "LAVA CAKE"
                "MALTESERS CHOCOLATE BAG",  "TWIX CANDY BAG",  "KINDER BUENO BAR", "NACHOS CHIPS",  "LAYS BLUE CHIPS",  "LAYS YELLOW CHIPS"
                "LAYS RED CHIPS", "CHEESE BALLS",  "CRACKERS")

                first_beverage=("HOT COFFEE", "BOTTLED WATER", "HOT TEA", "COLD COFFEE", "HOT CHOCOLATE", "BADAM MILK / ROSE MILK", "AMERICANO",  
                "ESPRESSO", "CAPPUCINO", "FRAPPUCCINO",  "ICED CARAMEL MACCHIATO", "MOCHA", "KARAK TEA",  "MASALA TEA")

            elif st.session_state['Cabin class'] == 'Business class':
                st.write("""
                ###### CLASSICS
                1. Chicken/MUTTON BIRYANI
                2. Chicken/EGG FRIED RICE
                3. PANEER BUTTER MASALA AND NAAN
                4. Chicken BUTTER MASALA AND NAAN
                5. IDLY WITH SAMBAR
                6. MASALA DOSA
                7. Chicken ALFREDO 
                8. PINK SAUCE PASTA 
                9. Chicken/VEG.CHOWMEIN 

                ###### SIDES
                1. FRUIT BOWL
                2. SALAD
                3. Chicken SALAD
                4. DAHI VADA
                5. PAPDI CHAAT
                6. Chicken/VEG ROLL
                7. Chicken TENDER

                ###### BEVERAGES
                1. BOTTLED WATER
                2. KARAK TEA
                3. MASALA TEA
                4. TEA
                5. COFFEE
                6. COLD COFFEE
                7. CHOCOLATE/VANILLA / STRAWBERRY / BUTTERSCOTCH MILKSHAKE
                8. HOT CHOCOLATE

                ###### DESSERTS
                1. CHOCOLATE/VANILLA/BUTTERSCOTCH ICE CREAM
                2. BROWNIES
                3. CHOCOLATE/VANILLA/RED VELVET COOKIES
                4. CHOCOLATE/VANILLA/RED VELVET CUPCAKE 
                5. CHOCOLATE/VANILLA CAKE SLICE 
                6. CHOCOLATE/MANGO MOUSSE 

                ###### ADDITIONALS
                1. MALTESERS CHOCOLATE 
                2. KINDER BUENO 
                3. TWIX BAR 
                4. LAYS BLUE CHIPS 
                5. LAYS YELLOW CHIPS 
                6. LAYS RED CHIPS 
                """)

                business_food=("Chicken/MUTTON BIRYANI", "Chicken/EGG FRIED RICE", "PANEER BUTTER MASALA AND NAAN", "Chicken BUTTER MASALA AND NAAN"
                "IDLY WITH SAMBAR", "MASALA DOSA", "Chicken ALFREDO", "PINK SAUCE PASTA", "Chicken/VEG.CHOWMEIN", "FRUIT BOWL", "SALAD"
                "Chicken SALAD", "DAHI VADA", "PAPDI CHAAT", "Chicken/VEG ROLL", "Chicken TENDER", "CHOCOLATE/VANILLA/BUTTERSCOTCH ICE CREAM", 
                "BROWNIES", "CHOCOLATE/VANILLA/RED VELVET COOKIES", "CHOCOLATE/VANILLA/RED VELVET CUPCAKE"
                "CHOCOLATE/VANILLA CAKE SLICE", "CHOCOLATE/MANGO MOUSSE", "MALTESERS CHOCOLATE", "KINDER BUENO", "TWIX BAR", "LAYS BLUE CHIPS"
                "LAYS YELLOW CHIPS", "LAYS RED CHIPS")

                business_beverage=("BOTTLED WATER", "KARAK TEA", "MASALA TEA", "TEA", "COFFEE", "COLD COFFEE", "CHOCOLATE/VANILLA / STRAWBERRY / BUTTERSCOTCH MILKSHAKE", "HOT CHOCOLATE")

            elif st.session_state['Cabin class'] == 'Economy class':
                st.write("""
                ###### CLASSICS
                1. CHICKEN/VEG.SANDWICH
                2. BREAD AND BUTTER
                3. CHICKEN NUGGETS
                4. CHICKEN/VEG. BURGER

                ###### SIDES
                1. FRUIT BOWL
                2. SALAD 
                3. MEDU VADA
                4. CHICKEN/VEG. SAMOSA

                ###### DESSERTS
                1. CHOCOLATE/VANILLA/RED VELVET CUPCAKE
                2. CHOCOLATE/VANILLA/RED VELVET COOKIE
                3. CHOCOLATE/VANILLA/BUTTERSCOTCH ICE CREAM 

                ###### BEVERAGES
                1. TEA
                2. COFFEE 
                3. ORANGE/MANGO/APPLE JUICE
                4. BOTTLED WATER
                """)

                economy_food=("CHICKEN/VEG.SANDWICH", "BREAD AND BUTTER", "CHICKEN NUGGETS", "CHICKEN/VEG. BURGER", "FRUIT BOWL", "SALAD"
                "MEDU VADA", "CHICKEN/VEG. SAMOSA", "CHOCOLATE/VANILLA/RED VELVET CUPCAKE", "CHOCOLATE/VANILLA/RED VELVET COOKIE", 
                "CHOCOLATE/VANILLA/BUTTERSCOTCH ICE CREAM")

                economy_beverage=("TEA", "COFFEE", "ORANGE/MANGO/APPLE JUICE", "BOTTLED WATER")

            else:
                if st.session_state['Cabin class'] != 'choose cabin class':
                    st.write("Invalid choice, try again!")

            food = st.text_input("Enter food item :").upper()
            st.session_state['Food']= food
            beverage = st.text_input("Enter beverage :").upper()
            st.session_state['Beverage']= beverage

# Define a function to get font (can use system default or a custom font)
def get_font():
    try:
        font = ImageFont.truetype("times.ttf", 20)  # Replace with custom font if needed
    except IOError:
        font = ImageFont.load_default()
    return font
   
# Function to create ticket image
def generate_ticket_image(depart, arrive, depart_date, arrive_date, total_passenger,
                        food, beverage, cabin_class, name, age, contact, booking_reference, prize):
    booking_reference = "AEJK312" 
    st.session_state['Booking reference'] = booking_reference 

    # Create a blank image (size adjusted to a standard ticket size, e.g., 800x500 px)
    width, height = 700, 600 #(y-axis length, x-axis width) of the generated image 
    img = Image.new("RGB", (width, height), color="white")
    draw = ImageDraw.Draw(img) 
    font = get_font() 

    # Adding Header: Booking Reference
    draw.text((20, 60), f"Your booking reference: {st.session_state['Booking reference']}", font=font, fill=(0, 0, 0)) 
    # Adding Departure and Arrival Locations with Images (Placeholder for now)
    draw.text((20, 90), f"Departure: {st.session_state['Departure Location']}", font=font, fill=(0, 0, 0))
    draw.text((20, 120), f"Arrival: {st.session_state['Arrival Location']}", font=font, fill=(0, 0, 0)) 

    # Placeholder Images for Departure and Arrival locations
    flight_image= Image.open(st.session_state['flight_image']).resize((600, 200)) 
    img.paste(flight_image, (1, 330)) 

    # Flight Dates and Total passenger Info
    draw.text((20, 150), f"Departure Date: {depart_date}", font=font, fill=(0, 0, 0))
    if not arrive_date:
        draw.text((20, 170), f"Arrival Date: {arrive_date}", font=font, fill=(0, 0, 0))
    draw.text((20, 180), f"Number of Passengers: {st.session_state['Total passengers']}", font=font, fill=(0, 0, 0))
    
    # Passenger details
    draw.text((20, 210), f"Passenger {i + 1}: {st.session_state['Name']}, Age: {st.session_state['Age']}, Contact: {st.session_state['Contact']}", font=font, fill=(0, 0, 0))
    
    # Food and beverage selections
    draw.text((20, 235), f"Food item: {food}", font=font, fill=(0, 0, 0))
    draw.text((20, 260), f"Beverage: {beverage}", font=font, fill=(0, 0, 0))

    # Cabin class 
    y_offset = 285
    draw.text((20, y_offset), f"Cabin Class: {st.session_state['Cabin class']}", font=font, fill=(0, 0, 0))
    y_offset += 30

    # Prize
    draw.text((20, 315), f"Total prize: {prize}", font=font, fill=(0, 0, 0))

    # Save the image as a byte stream to display in Streamlit
    byte_io = io.BytesIO()
    img.save(byte_io, format="PNG") 
    # byte_io.seek(0)
    return byte_io

def validate_food ():
    flag = True
    if st.session_state['Cabin class']=="First class":
        if st.session_state['Food'] != None:
            if st.session_state['Food'] not in first_food:
                flag = False
                st.warning("Please enter valid food item")
    elif st.session_state['Cabin class']=="Business class":
        if st.session_state['Food'] != None:
            if st.session_state['Food'] not in business_food:
                flag = False
                st.warning("Please enter valid food item")
    elif st.session_state['Cabin class']=="Economy class" : 
        if st.session_state['Food'] != None:
            if st.session_state['Food'] not in economy_food:
                flag = False 
                st.warning("Please enter valid food item")

    if st.session_state['Cabin class']=='First class':
        if st.session_state['Beverage'] != None:
            if st.session_state['Beverage'] not in first_beverage:
                flag = False
                st.warning("Please enter a valid beverage")
    elif st.session_state['Cabin class']=="Business class":
        if st.session_state['Beverage'] != None:
            if st.session_state['Beverage'] not in business_beverage:
                flag = False
                st.warning("Please enter a valid beverage")
    elif st.session_state['Cabin class']=="Economy class":
        if st.session_state['Beverage'] != None:
            if st.session_state['Beverage'] not in economy_beverage:
                flag = False
                st.warning("Please enter a valid beverage")
    return flag

# Generate ticket button:
if st.session_state['Cabin class']!="choose cabin class":
    if st.session_state['flight_image'] != "Images/No flights.jpg":
        isGenerateButtonClicked = st.button("Generate Ticket")
        if validate_food() == True:
            if on:
                ticket_image = generate_ticket_image(
                    depart,
                    arrive,
                    depart_date.strftime("%Y-%m-%d"),
                    "null",            
                    total_passengers,
                    food,
                    beverage,
                    cabin_class,
                    name,
                    age,
                    contact,
                    "booking reference",
                    prize     
                    )
            else: 
                ticket_image = generate_ticket_image(
                    depart,
                    arrive,
                    depart_date.strftime("%Y-%m-%d"),
                    arrive_date.strftime("%Y-%m-%d"),
                    total_passengers,
                    food,
                    beverage,
                    cabin_class,
                    name,
                    age,
                    contact,
                    "booking reference",
                    prize
                    )

            st.image(ticket_image, caption="Your E.R.A.S Flight Ticket", use_container_width=True)
            st.download_button("Download Ticket", ticket_image, file_name="ticket.png", mime="image/png")
    else:
        st.write("Dear Customer,")
        st.write("We are sorry to inform you that there are no available flights for the specified location and time")
