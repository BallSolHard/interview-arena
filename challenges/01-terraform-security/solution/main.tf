# ✅ REFERENCE SOLUTION for Challenge 1.
# This is ONE good answer — not the only one. See SOLUTION.md for the reasoning.
# Note: this uses an input variable for the trusted SSH CIDR so no real IP is hard-coded.

variable "trusted_ssh_cidr" {
  description = "CIDR range allowed to reach SSH (e.g. your office/VPN). Never 0.0.0.0/0."
  type        = string
  default     = "10.0.0.0/16" # placeholder — set to your real trusted range
}

# ---------------------------------------------------------------------------
# S3 bucket for production logs — private + encrypted + public access blocked
# ---------------------------------------------------------------------------
resource "aws_s3_bucket" "logs" {
  bucket = "company-prod-logs"
}

# FIX: private, not public-read.
resource "aws_s3_bucket_acl" "logs_acl" {
  bucket = aws_s3_bucket.logs.id
  acl    = "private"
}

# FIX: belt-and-braces — block ALL public access, even if an ACL/policy tries to allow it.
resource "aws_s3_bucket_public_access_block" "logs" {
  bucket                  = aws_s3_bucket.logs.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# FIX: encrypt data at rest using our KMS key.
resource "aws_s3_bucket_server_side_encryption_configuration" "logs" {
  bucket = aws_s3_bucket.logs.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm     = "aws:kms"
      kms_master_key_id = aws_kms_key.main.arn
    }
    bucket_key_enabled = true
  }
}

# ---------------------------------------------------------------------------
# Security group — least-privilege ingress, scoped egress
# ---------------------------------------------------------------------------
resource "aws_security_group" "app_sg" {
  name        = "app-sg"
  description = "Application security group"
}

# FIX: SSH only from a trusted range, not the whole internet.
# (Even better in production: no SSH ingress at all — use SSM Session Manager.)
resource "aws_security_group_rule" "ssh_from_trusted" {
  type              = "ingress"
  description       = "SSH from trusted admin range only"
  from_port         = 22
  to_port           = 22
  protocol          = "tcp"
  cidr_blocks       = [var.trusted_ssh_cidr]
  security_group_id = aws_security_group.app_sg.id
}

# FIX: app traffic only from the load balancer's security group, not 0.0.0.0/0.
resource "aws_security_group_rule" "app_from_lb" {
  type                     = "ingress"
  description              = "App traffic from the load balancer only"
  from_port                = 8080
  to_port                  = 8080
  protocol                 = "tcp"
  source_security_group_id = aws_security_group.lb_sg.id
  security_group_id        = aws_security_group.app_sg.id
}

# FIX: scoped egress — only HTTPS outbound instead of "everything."
resource "aws_security_group_rule" "egress_https" {
  type              = "egress"
  description       = "Allow HTTPS outbound only"
  from_port         = 443
  to_port           = 443
  protocol          = "tcp"
  cidr_blocks       = ["0.0.0.0/0"]
  security_group_id = aws_security_group.app_sg.id
}

# The load balancer SG referenced above. This is what's actually public-facing.
resource "aws_security_group" "lb_sg" {
  name        = "lb-sg"
  description = "Public load balancer security group"
}

resource "aws_security_group_rule" "lb_https_in" {
  type              = "ingress"
  description       = "HTTPS from the internet to the load balancer"
  from_port         = 443
  to_port           = 443
  protocol          = "tcp"
  cidr_blocks       = ["0.0.0.0/0"]
  security_group_id = aws_security_group.lb_sg.id
}

# ---------------------------------------------------------------------------
# IAM policy — least privilege, scoped to the logs bucket only
# ---------------------------------------------------------------------------
resource "aws_iam_policy" "app_policy" {
  name = "app-policy"

  # FIX: specific actions on specific resources, not "*" on "*".
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Sid    = "ReadWriteLogsBucket"
        Effect = "Allow"
        Action = [
          "s3:GetObject",
          "s3:PutObject"
        ]
        Resource = "${aws_s3_bucket.logs.arn}/*"
      },
      {
        Sid      = "ListLogsBucket"
        Effect   = "Allow"
        Action   = ["s3:ListBucket"]
        Resource = aws_s3_bucket.logs.arn
      }
    ]
  })
}

# ---------------------------------------------------------------------------
# KMS key — rotation enabled, longer deletion window
# ---------------------------------------------------------------------------
resource "aws_kms_key" "main" {
  description             = "Main encryption key"
  deletion_window_in_days = 30   # FIX: more time to recover from an accidental delete
  enable_key_rotation     = true # FIX: automatic annual key rotation
}
