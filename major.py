"""
TripMate - Travel Planner Toolkit 
Tools: 1) Season finder  2) Fuel cost  3) Currency exchange  4) Temperature
Run with:  python major.py
"""

# ---------------- CONSTANTS ----------------
KELVIN_OFFSET = 273.15      # K = C + 273.15
F_MULTIPLIER = 9 / 5        # F = C * 9/5 + 32
F_OFFSET = 32
ABSOLUTE_ZERO_C = -273.15   # nothing can be colder than this
TANK_RANGE_KM = 500         # distance one full tank can cover
AVG_SPEED_KMPH = 60         # average road speed used to estimate drive time


# ---------------- TOOL 1: SEASON FINDER ----------------

MONTH_NAMES = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]

PLACES = [
    "Rann of Kutch, Gujarat",          # Jan
    "Puducherry",                      # Feb
    "Darjeeling, West Bengal",         # Mar
    "Shimla and Manali, Himachal",     # Apr
    "Leh-Ladakh",                      # May
    "Spiti Valley, Himachal",          # Jun
    "Valley of Flowers, Uttarakhand",  # Jul
    "Munnar and Kerala backwaters",    # Aug
    "Meghalaya (Cherrapunji)",         # Sep
    "Udaipur and Jaipur, Rajasthan",   # Oct
    "Goa",                             # Nov
    "Kashmir (Gulmarg and Srinagar)",  # Dec
]

REASONS = [
    "White salt desert glows under the moon during the Rann Utsav festival.",
    "Pleasant weather, French-quarter streets and calm beaches.",
    "Spring tea gardens and clear views of the Kanchenjunga peaks.",
    "Cool hills and blooming valleys before the summer rush.",
    "Roads open and the weather is perfect for a Himalayan road trip.",
    "Cold desert with dry, rain-free weather and amazing monasteries.",
    "Hills turn green and the valley is full of wild flowers.",
    "Lush greenery, waterfalls and Ayurveda season in Kerala.",
    "Waterfalls are at full flow and clouds touch the hills.",
    "Post-monsoon weather is mild; festivals and palaces look great.",
    "Beach season begins, with sunny days and a lively nightlife.",
    "Snow, skiing at Gulmarg and Dal Lake shikara rides.",
]


# Approximate road distance in km from Mumbai to each destination above
DISTANCES_KM = [
    920,    # Jan  - Rann of Kutch
    1500,   # Feb  - Puducherry
    2400,   # Mar  - Darjeeling
    2000,   # Apr  - Shimla and Manali
    2900,   # May  - Leh-Ladakh
    2300,   # Jun  - Spiti Valley
    1950,   # Jul  - Valley of Flowers
    1400,   # Aug  - Munnar
    3100,   # Sep  - Meghalaya
    770,    # Oct  - Udaipur
    590,    # Nov  - Goa
    2350,   # Dec  - Kashmir
]


def get_season(month):
    """Return the season name for a month number (1-12)."""
    if month == 12 or month <= 2:
        return "Winter"
    elif month <= 5:
        return "Summer"
    elif month <= 9:
        return "Monsoon"
    else:
        return "Post-Monsoon (Autumn)"


def ask_month():
    """Ask for a month. Returns the month, or 0 if the input is invalid."""
    month = int(input("Which month are you travelling in? (1-12): "))
    if month < 1 or month > 12:
        print("Error: month must be between 1 and 12!")
        return 0
    return month


def season_tool():
    print("\n--- Season Finder ---")
    month = int(input("Enter month number (1-12): "))

    # Validation: month must be between 1 and 12
    if month < 1 or month > 12:
        print("Error: month must be between 1 and 12!")
        return

    season = get_season(month)
    if season == "Winter":
        tip = "Pleasant weather in most of India; warm clothes for the hills."
    elif season == "Summer":
        tip = "Very hot in the plains. Prefer hills and carry water."
    elif season == "Monsoon":
        tip = "Heavy rain. Best for greenery, but expect travel delays."
    else:
        tip = "Mild and clear. Good time for most destinations."

    print("Month      :", MONTH_NAMES[month - 1])
    print("Season     :", season)
    print("Season tip :", tip)
    print("Go to      :", PLACES[month - 1])
    print("Why        :", REASONS[month - 1])

    distance = DISTANCES_KM[month - 1]
    hours = distance / AVG_SPEED_KMPH        # float division
    print("Distance   : about", distance, "km from Mumbai by road")
    print("Drive time : about", round(hours, 1), "hours at", AVG_SPEED_KMPH, "km/h")
    print("Tip        : use", distance, "km in the Fuel Cost Estimator to plan your trip!")


# ---------------- TOOL: TEMPERATURE CONVERTER ----------------
def to_celsius(value, unit):
    """Convert C, F or K into Celsius using the constants."""
    if unit == "C":
        return value
    elif unit == "F":
        return (value - F_OFFSET) / F_MULTIPLIER
    else:   # Kelvin
        return value - KELVIN_OFFSET


def from_celsius(celsius, unit):
    """Convert Celsius into C, F or K using the constants."""
    if unit == "C":
        return celsius
    elif unit == "F":
        return celsius * F_MULTIPLIER + F_OFFSET
    else:   # Kelvin
        return celsius + KELVIN_OFFSET


def temperature_tool():
    print("\n--- Temperature Converter ---")
    print("Units: C = Celsius, F = Fahrenheit, K = Kelvin")
    from_unit = input("Convert FROM (C/F/K): ").upper()
    to_unit = input("Convert TO   (C/F/K): ").upper()

    if from_unit not in ["C", "F", "K"] or to_unit not in ["C", "F", "K"]:
        print("Error: units must be C, F or K!")
        return

    value = float(input("Enter temperature: "))

    # Zero and negative are valid temperatures (0 C is fine).
    # Only values below absolute zero are rejected.
    celsius = to_celsius(value, from_unit)
    if round(celsius, 2) < ABSOLUTE_ZERO_C:
        print("Error: temperature is below absolute zero (-273.15 C)!")
        return

    result = from_celsius(celsius, to_unit)
    print("Result:", value, from_unit, "=", round(result, 2), to_unit)

#
# ---------------- TOOL 2: FUEL COST ----------------
def fuel_tool():
    print("\n--- Fuel Cost Estimator ---")
    distance = float(input("Distance (km): "))
    mileage = float(input("Mileage (km per litre): "))
    price = float(input("Fuel price per litre: "))

    # Validation: reject zero or negative
    if distance <= 0 or mileage <= 0 or price <= 0:
        print("Error: all values must be greater than zero!")
        return

    litres = distance / mileage                    # float division
    cost = litres * price
    full_tanks = int(distance) // TANK_RANGE_KM    # integer division
    last_leg = distance % TANK_RANGE_KM            # modulus (remainder)

    print("Fuel needed:", round(litres, 2), "litres")
    print("Total cost :", round(cost, 2))
    print("Trip plan  :", full_tanks, "full tank(s) +", round(last_leg, 2), "km on the last leg")

    # Seasonal recommendation
    month = ask_month()
    if month == 0:
        return
    season = get_season(month)
    print("Season     :", season)
    if season == "Winter":
        print("Fuel tip   : Cold engines use more fuel at start. Warm up for a minute and check tyre pressure.")
        print("             On hill roads with fog or snow, drive slowly and keep the tank above half.")
    elif season == "Summer":
        print("Fuel tip   : Using the AC can reduce mileage by 10-15%, so budget a little extra fuel.")
        print("             Start early morning, check coolant and tyre pressure (heat raises it).")
    elif season == "Monsoon":
        print("Fuel tip   : Wet roads and slow traffic lower mileage. Check wipers, brakes and tyre tread.")
        print("             Avoid waterlogged roads and keep a margin for detours.")
    else:
        print("Fuel tip   : Best season for mileage and road trips. Roads are clear and the weather is mild.")
        print("             Good time for long drives; just plan for festival traffic.")


# ---------------- TOOL 3: CURRENCY EXCHANGE ----------------
def currency_tool():
    print("\n--- Currency Exchange ---")
    amount = float(input("Amount to exchange: "))
    rate = float(input("Exchange rate (foreign per 1 home): "))
    commission_pct = float(input("Commission (%): "))
    note_value = float(input("Note denomination (e.g. 10): "))

    # Validation
    if amount <= 0 or rate <= 0 or note_value <= 0:
        print("Error: amount, rate and note value must be greater than zero!")
        return
    if commission_pct < 0 or commission_pct >= 100:
        print("Error: commission must be from 0 to less than 100!")
        return

    commission = amount * commission_pct / 100
    after_commission = amount - commission
    foreign_money = after_commission * rate

    notes = int(foreign_money // note_value)   # integer division = ROUND DOWN to whole notes
    payout = notes * note_value
    leftover = foreign_money % note_value      # modulus = money that cannot be paid in notes

    print("Commission charged:", round(commission, 2))
    print("Foreign money     :", round(foreign_money, 2))
    print("Notes you get     :", notes, "(total", payout, ")")
    print("Leftover (change) :", round(leftover, 2))

    # Seasonal recommendation
    month = ask_month()
    if month == 0:
        return
    season = get_season(month)
    print("Season            :", season)
    if season == "Winter":
        print("Money tip : Peak tourist season. Rates are high and forex counters get busy,")
        print("            so exchange early and compare commissions at 2-3 counters.")
    elif season == "Summer":
        print("Money tip : Hill stations are crowded. Carry extra cash because many small")
        print("            shops and taxis there do not accept cards.")
    elif season == "Monsoon":
        print("Money tip : Off-season means cheaper hotels and flights. Keep cash in a waterproof")
        print("            pouch and use UPI or cards where possible.")
    else:
        print("Money tip : Festival season, so spending rises. Set a daily budget and keep")
        print("            some small notes for local transport and tips.")


# ---------------- MAIN MENU ----------------
def main():
    while True:
        print("\n===== TripMate =====")
        print("1. Season Finder")
        print("2. Fuel Cost Estimator")
        print("3. Currency Exchange")
        print("4. Temperature Converter")
        print("5. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            season_tool()
        elif choice == "2":
            fuel_tool()
        elif choice == "3":
            currency_tool()
        elif choice == "4":
            temperature_tool()
        elif choice == "5":
            print("Thank you for using TripMate1!")
            break
        else:
            print("Invalid choice, try again.")


main()




