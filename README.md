# Resume Parser – Serverless

A serverless application that extracts text from PDF/DOCX resumes using **AWS Textract** and stores the parsed content in **DynamoDB**.  

## Features
- Upload resumes to **S3** and automatically trigger **Lambda** to parse them.
- Store parsed text in a **DynamoDB table** for easy retrieval.
- Designed to be fully serverless with minimal AWS infrastructure.

## AWS Services Used
- **S3** – Storage for uploaded resumes.
- **Lambda** – Parses resumes and writes to DynamoDB.
- **Textract** – Extracts text from PDF/DOCX files.
- **DynamoDB** – Stores parsed resume text.
- **IAM** – Role with permissions for Lambda to access S3, Textract, and DynamoDB.

## Getting Started
1. Clone the repository.
2. Configure AWS credentials locally with `aws configure`.
3. Deploy the Lambda function and link it to your S3 bucket.
4. Create a DynamoDB table named `ParsedResumes` with `ResumeID` as the partition key.
5. Upload resumes to S3 and check the parsed results in DynamoDB.

## Notes
- Ensure your Lambda IAM role has permissions for `textract:AnalyzeDocument`, `s3:GetObject`, `dynamodb:PutItem`.
- Supports PDF and DOCX resume files.
