import requests
from typing import Optional

def fetch_html(url: str) -> Optional[str]:
    """
    Fetches the HTML content from the given URL.
    Returns the HTML string if successful, None otherwise.
    """
    try:
        # User-Agent header to mimic a browser
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36'
        }
        # Disable SSL warnings for testing
        requests.packages.urllib3.disable_warnings() 
        
        response = requests.get(
            url, 
            headers=headers, 
            timeout=15, 
            verify=False  # Crucial for testing sites with self-signed certs
        )
        response.raise_for_status()
        return response.text
    except requests.exceptions.SSLError:
        print(f"SSL Error for {url}")
        return None
    except requests.exceptions.ConnectionError:
        print(f"Connection Error for {url}")
        return None
    except requests.RequestException as e:
        print(f"Error fetching URL {url}: {e}")
        return None
