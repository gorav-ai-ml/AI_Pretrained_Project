
import requests


class InternetStatus:

    def check_connection(self):

        try:

            response = requests.get(
                "https://www.google.com",
                timeout=5
            )

            if response.status_code == 200:
                return "Internet connection active hai."

            return "Internet connection mein problem hai."

        except requests.RequestException:

            return "Internet connection available nahi hai."
