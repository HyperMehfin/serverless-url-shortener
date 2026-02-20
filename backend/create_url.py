import json
import boto3
import string
import random

# Initialize the DynamoDB resource
dynamodb = boto3.resource('dynamodb')
# Make sure this matches the exact name of your DynamoDB table
table = dynamodb.Table('UrlMappings')

def generate_short_id(length=6):
    """Generates a random string of upper/lowercase letters and digits."""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def lambda_handler(event, context):
    try:
        # Parse the incoming JSON body (passed through from API Gateway)
        body = json.loads(event.get('body', '{}'))
        long_url = body.get('long_url')
        
        if not long_url:
            return {
                'statusCode': 400,
                'body': json.dumps({'error': 'Missing long_url in request body'})
            }
            
        short_id = generate_short_id()
        
        # Save the new record to DynamoDB
        table.put_item(
            Item={
                'short_id': short_id,
                'long_url': long_url
            }
        )
        
        # Return the generated short_id to your frontend
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                # This CORS header is crucial so your JS fetch() request doesn't get blocked
                'Access-Control-Allow-Origin': '*' 
            },
            'body': json.dumps({
                'short_id': short_id,
                'long_url': long_url
            })
        }
        
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }