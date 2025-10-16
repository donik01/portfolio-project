from django.test import TestCase

# Create your tests here.
import requests

categories = requests.get('http://127.0.0.1:8000/api/v1/contents/').json()

print(categories)