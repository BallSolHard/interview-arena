# ⚠️  THIS FILE IS DELIBERATELY INSECURE — IT IS THE CHALLENGE.
# Do NOT deploy this. Your job is to find and fix the security problems.
# See README.md in this folder for instructions.

# An S3 bucket meant to store production logs.
resource "aws_s3_bucket" "logs" {
  bucket = "company-prod-logs"
}

resource "aws_s3_bucket_acl" "logs_acl" {
  bucket = aws_s3_bucket.logs.id
  acl    = "public-read"
}

# A security group (firewall) for an application server.
resource "aws_security_group" "app_sg" {
  name        = "app-sg"
  description = "Application security group"

  ingress {
    description = "SSH from anywhere"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    description = "App traffic"
    from_port   = 8080
    to_port     = 8080
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    description = "Allow everything outbound"
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

# An IAM policy that grants permissions to the application.
resource "aws_iam_policy" "app_policy" {
  name = "app-policy"

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action   = "*"
        Effect   = "Allow"
        Resource = "*"
      }
    ]
  })
}

# An encryption key.
resource "aws_kms_key" "main" {
  description             = "Main encryption key"
  deletion_window_in_days = 7
}
