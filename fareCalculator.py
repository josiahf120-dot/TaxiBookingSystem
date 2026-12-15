import requests
import time
from decimal import Decimal, ROUND_HALF_UP


class FareCalculator:

    BASE_FARE = Decimal("15.00")
    RATE_PER_KM = Decimal("3.00")

    GEOCODING_URL = "https://nominatim.openstreetmap.org/search"
    ROUTING_URL = "https://router.project-osrm.org/route/v1/driving"

    _location_cache = {}
    _last_request = 0.0

    def __init__(self):

        self.headers = {
            "User-Agent": "TaxiBookingSystem-StudentProject/1.0"
        }

    # Convert location into geographical coordinates
    def get_coordinates(self, location):

        location = location.strip()

        if not location:
            raise ValueError("Please enter a location.")

        cache_key = location.casefold()

        if cache_key in self._location_cache:
            return self._location_cache[cache_key]

        parameters = {
            "q": location,
            "format": "json",
            "countrycodes": "tt",
            "limit": 1
        }

        # Respect Nominatim's request rate limit
        elapsed = time.monotonic() - FareCalculator._last_request

        if elapsed < 1:
            time.sleep(1 - elapsed)

        FareCalculator._last_request = time.monotonic()

        response = requests.get(
            self.GEOCODING_URL,
            params=parameters,
            headers=self.headers,
            timeout=15
        )

        response.raise_for_status()

        results = response.json()

        if not results:
            raise ValueError(
                f"Location not found: {location}"
            )

        longitude = float(results[0]["lon"])
        latitude = float(results[0]["lat"])

        coordinates = (longitude, latitude)

        self._location_cache[cache_key] = coordinates

        return coordinates

    # Automatically calculate driving distance
    def calculate_distance(self, pickup_location, destination):

        pickup = self.get_coordinates(pickup_location)

        dropoff = self.get_coordinates(destination)

        if pickup == dropoff:
            raise ValueError(
                "Pickup location and destination must be different."
            )

        coordinates = (
            f"{pickup[0]},{pickup[1]};"
            f"{dropoff[0]},{dropoff[1]}"
        )

        url = f"{self.ROUTING_URL}/{coordinates}"

        response = requests.get(
            url,
            params={"overview": "false"},
            headers=self.headers,
            timeout=15
        )

        response.raise_for_status()

        route = response.json()

        if route.get("code") != "Ok" or not route.get("routes"):
            raise ValueError(
                "Unable to find a driving route."
            )

        distance_metres = route["routes"][0]["distance"]

        distance_km = (
            Decimal(str(distance_metres)) / Decimal("1000")
        )

        if distance_km <= 0:
            raise ValueError("Invalid driving distance.")

        return distance_km

    # Automatically calculate taxi fare
    def calculate_fare(self, pickup_location, destination):

        try:

            distance_km = self.calculate_distance(
                pickup_location,
                destination
            )

            distance_charge = distance_km * self.RATE_PER_KM

            total_fare = self.BASE_FARE + distance_charge

            return True, {

                "distanceKM": float(distance_km.quantize(
                    Decimal("0.001"),
                    rounding=ROUND_HALF_UP
                )),

                "baseFare": float(self.BASE_FARE),

                "ratePerKM": float(self.RATE_PER_KM),

                "distanceCharge": float(distance_charge.quantize(
                    Decimal("0.01"),
                    rounding=ROUND_HALF_UP
                )),

                "totalFare": float(total_fare.quantize(
                    Decimal("0.01"),
                    rounding=ROUND_HALF_UP
                ))
            }

        except Exception as error:

            return False, f"Unable to calculate fare: {error}"