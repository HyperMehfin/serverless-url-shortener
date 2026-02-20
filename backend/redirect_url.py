import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('UrlMappings')

def lambda_handler(event, context):
    try:
        # Extract the short_id from the API Gateway path parameters
        path_parameters = event.get('pathParameters') or {}
        short_id = path_parameters.get('short_id')
        
        if not short_id:
            return {
                'statusCode': 400,
                'body': json.dumps({'error': 'Missing short_id in URL path'})
            }
            
        # Fetch the corresponding long_url from DynamoDB
        response = table.get_item(Key={'short_id': short_id})
        item = response.get('Item')
        
        if item and 'long_url' in item:
            # Send an HTTP 301 Redirect to the browser
            return {
                'statusCode': 301,
                'headers': {
                    'Location': item['long_url']
                }
            }
        else:
            # Handle the case where someone types in a broken or expired link
            return {
                'statusCode': 404,
                'body': json.dumps({'error': 'URL not found'})
            }
            
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }