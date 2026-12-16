#BAC = (Alcohol over Weight in Grams x gender distribution (.68 for males, .55 females)
#...multiply this result by 100 - (metabolic elimination rate typically .015% per hour per 100 mL
#(metabolic rate) multiplied by time elapsed by first drink.

def calculate_bac():
    print("--- Scientific BAC Calculator (Widmark Formula) ---")

    # 1. Get User Physiology Details
    try:
        weight_lbs = float(input("Enter your weight in pounds (lbs): "))
        gender = input("Enter your biological sex (male/female): ").strip().lower()
        hours = float(input("Enter hours elapsed since the first drink: "))
    except ValueError:
        print("Invalid input. Please enter numbers for weight and hours.")
        return

    # Determine gender distribution ratio (r)
    if gender == 'male':
        r = 0.68
    elif gender == 'female':
        r = 0.55
    else:
        print("Invalid sex entered. Defaulting to average (0.615).")
        r = 0.615

    # Convert body weight to grams (W)
    weight_grams = weight_lbs * 453.592

    # 2. Get Drink Details
    try:
        num_drinks = int(input("\nHow many different types of drinks did you have? "))
    except ValueError:
        print("Invalid number of drinks.")
        return

    total_alcohol_grams = 0.0

    for i in range(num_drinks):
        print(f"\n--- Drink #{i + 1} ---")
        try:
            quantity = int(input("Quantity of this drink: "))
            size_fl_oz = float(input("Size of this drink in fluid ounces (fl. oz.): "))
            abv = float(input("Alcohol by volume percentage (e.g., 5 for 5%): ")) / 100.0

            # Calculate pure alcohol volume in fluid ounces
            pure_alc_oz = quantity * size_fl_oz * abv

            # Convert fluid ounces of alcohol to grams (density of ethanol is ~23.33 grams per fl. oz.)
            alcohol_grams = pure_alc_oz * 23.334
            total_alcohol_grams += alcohol_grams

        except ValueError:
            print("Invalid drink input. Skipping this drink.")
            continue

    # 3. Widmark Equation Calculation
    # BAC = (A / (W * r)) * 100 - (beta * T)
    beta = 0.015  # Metabolic elimination rate per hour

    if weight_grams > 0 and r > 0:
        raw_bac = (total_alcohol_grams / (weight_grams * r)) * 100
        remaining_bac = raw_bac - (beta * hours)

        # BAC cannot be negative
        final_bac = max(0.0, remaining_bac)

        print("\n--- Results ---")
        print(f"Total alcohol consumed: {total_alcohol_grams:.2f} grams")
        print(f"Estimated Blood Alcohol Concentration (BAC): {final_bac:.4f}%")

        if final_bac >= 0.08:
            print("⚠️ You are at or above the legal driving limit (0.08%) in most regions.")
    else:
        print("Error calculating BAC due to invalid physical inputs.")


if __name__ == "__main__":
    calculate_bac()