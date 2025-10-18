"""
This program calculates prices for custom house signs.
"""

# Declare and initialize variables here.
# Charge for this sign.
charge = 0.00
# Number of characters.
numChars = 8
# Color of characters.
color = "gold"
# Type of wood.
woodType = "oak"


# Write assignment and if statements here as appropriate.

# Base charge
charge = 35.00

# Add cost for extra characters beyond 5
if numChars > 5:
    extra_chars = numChars -5 
    charge += extra_chars * 4

# Add charge for oak wood 
if woodType.lower()=="oak":
    charge += 20.00

# Add charge for gold Lettering
if color.lower() == "gold":
    charge += 15.00

# Output Charge for this sign.
print("The charge for this sign is $" + str(charge))
