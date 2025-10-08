# NYC Weather Lambda Function

Automated deployment of AWS Lambda function to fetch NYC weather data.

## Architecture
- AWS Lambda (Python 3.9)
- API Gateway
- CodePipeline CI/CD
- OpenWeatherMap API
- CloudShell Development Environment

## Deployment
Automated via AWS CodePipeline when code is pushed to main branch.

## Endpoints
- GET /weather - Returns current NYC temperature

## Development
Developed in AWS CloudShell as per project requirements (Cloud9 deprecated for new accounts as of July 2024).
