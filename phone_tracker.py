import phonenumbers
from phonenumbers import geocoder, carrier

# Replace with any phone number (include country code)
number = "+2348033896312"

# Parse number
parsed_number = phonenumbers.parse(number)

# Get location (region)
location = geocoder.description_for_number(parsed_number, "en")

# Get carrier info
service_provider = carrier.name_for_number(parsed_number, "en")

print("Location:", location)
print("Carrier:", service_provider)
