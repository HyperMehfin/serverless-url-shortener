\## Project Description

This project is a cloud-based URL shortening service (similar to Bit.ly) built entirely on a serverless architecture. It allows users to input long, cumbersome web addresses and generates a unique, condensed short ID. When the short link is accessed, the system instantly queries the database and routes the user to the original destination via an HTTP 301 redirect. 



\## Tech Stack

For a cloud project, it is important to clearly list the languages and tools used to build the application.

\* \*\*Backend Compute:\*\* AWS Lambda (Python 3.12)

\* \*\*Database:\*\* Amazon DynamoDB (NoSQL key-value store)

\* \*\*API Routing:\*\* Amazon API Gateway (REST API)

\* \*\*Frontend:\*\* HTML, CSS, Vanilla JavaScript (Fetch API)



\## Cloud Architecture





1\. \*\*Creation (POST):\*\* The user pastes a long URL into the web interface. JavaScript sends this payload to the API Gateway `/shorten` endpoint. The `CreateShortUrl` Lambda function receives the request, generates a random 6-character alphanumeric ID, and stores the mapping in DynamoDB.

2\. \*\*Redirection (GET):\*\* When a user navigates to the `{short\_id}` path, API Gateway routes the request to the `RedirectUrl` Lambda function. The function performs a DynamoDB lookup and returns an HTTP 301 Location header to force the browser to redirect.



\*Implementation Note: Because this is a student project deployed on the default AWS testing environment, the base domain utilizes the standard Amazon API Gateway execute-api URL rather than a custom vanity domain.\*



\## How to Run the Project

To make it easy for others to test your application, always include the commands or steps required to run the project.

1\. Clone this repository to your local machine using `git clone`.

2\. Navigate to the `frontend` directory.

3\. Open the `index.html` file in any modern web browser.

4\. Paste a long web address (e.g., `https://www.youtube.com/@MegaTickerVideos`) into the input field and click "Shorten URL".

5\. Click the generated AWS link in the green success box to test the redirection.



\## Author

\* Mehfin

