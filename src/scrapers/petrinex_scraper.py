# from .base import BaseScraper
# import requests

# class PetrinexScraper(BaseScraper):
#     def __init__(self):
#         super().__init__('petrinex')
#         self.api_url = "https://www.petrinex.gov.ab.ca"

#     def run(self):
#         print(f"Requesting Petrinex Infrastructure data...")
#         response = self.session.get(self.api_url)
#         if response.status_code == 200:
#             self.save_file(response.content, "well_infrastructure.zip")
#         else:
#             print(f"Failed to pull Petrinex data. Status: {response.status_code}")