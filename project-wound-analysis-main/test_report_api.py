"""
Test the report generation endpoint
"""
import requests
import json

# Test data
test_data = {
    'healing_time': '14 days',
    'confidence': '85.5%',
    'wound_severity': 'moderate',
    'features': {
        'size': 'Medium (5-8 cm)',
        'color': 'Pink/Red',
        'texture': 'Slightly moist'
    },
    'medicines': [
        {
            'name': 'Ibuprofen',
            'dosage': '400mg'
        },
        {
            'name': 'Neosporin',
            'dosage': 'Apply topically'
        }
    ]
}

# Test the endpoint
try:
    response = requests.post('http://localhost:9876/generate-report', json=test_data)
    print(f"Status Code: {response.status_code}")
    print(f"Content-Type: {response.headers.get('Content-Type')}")
    print(f"Content-Disposition: {response.headers.get('Content-Disposition')}")
    print(f"Content Length: {len(response.content)} bytes")
    
    if response.status_code == 200:
        # Save the PDF
        with open('test_report.pdf', 'wb') as f:
            f.write(response.content)
        print("✓ PDF generated and saved to test_report.pdf")
    else:
        print(f"✗ Error: {response.text}")
        
except Exception as e:
    print(f"✗ Connection error: {e}")
    print("Make sure Flask app is running on http://localhost:9876")
