import json
import urllib3
import os

def lambda_handler(event, context):
    """
    Fetch current temperature for New York City
    """
    
    # Get API key from environment variable
    api_key = os.environ.get('WEATHER_API_KEY', '')
    
    if not api_key:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': 'Weather API key not configured'})
        }
    
    # OpenWeatherMap API endpoint
    city = "New York"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=imperial"
    
    # Make HTTP request
    http = urllib3.PoolManager()
    
    try:
        response = http.request('GET', url)
        weather_data = json.loads(response.data.decode('utf-8'))
        
        # Extract temperature data
        if response.status == 200:
            temperature = weather_data['main']['temp']
            feels_like = weather_data['main']['feels_like']
            description = weather_data['weather'][0]['description']
            
            result = {
                'city': city,
                'temperature': f"{temperature}°F",
                'feels_like': f"{feels_like}°F", 
                'description': description,
                'timestamp': context.aws_request_id
            }
            
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps(result)
            }
        else:
            return {
                'statusCode': response.status,
                'body': json.dumps({'error': 'Failed to fetch weather data', 'details': weather_data})
            }
            
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
