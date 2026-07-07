#Choose a third-party package (for example, colorama or requests).
#Using PIP, install the selected package.
#Write a script (e.g., external_package.py) that:
#Imports the package.
#Demonstrates a simple usage of the package. For instance, if using colorama, print a colored text message; if using requests, fetch a URL and print the HTTP status code.
#Include a comment at the top of your script explaining that the package must be installed (e.g., # Requires colorama; install with: pip install colorama).

# Requires requests; install with: pip install requests
import requests

def test_network_request():
    # The URL we want to fetch
    url = "https://httpbin.org/status/200"
    
    print(f"Sending a GET request to: {url}...")
    
    try:
        # Make the GET request
        response = requests.get(url)
        
        # Display the HTTP status code
        print(f"Success! HTTP Status Code: {response.status_code}")
        
        # A quick check to see if it was successful (status code 200)
        if response.status_code == 200:
            print("The request was completed successfully.")
            
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    test_network_request()