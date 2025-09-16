# EC2 instance for web server
resource "aws_instance" "web" {
  ami           = "ami-12345678" # Replace with valid AMI ID for your region
  instance_type = "t2.micro"
}

# S3 bucket configuration
resource "aws_s3_bucket" "mybucket_example" {
  bucket = "mybucket-example"
  acl    = "private"
}

variable "region" {
  default = "us-east-1"
}

# S3 bucket with proper configuration
resource "aws_s3_bucket" "configured_bucket" {
  bucket = "configured-bucket-example"
  acl    = "private"
}

# EC2 instance for database server
resource "aws_instance" "db" {
  ami           = "ami-23456789" # Replace with valid AMI ID
  instance_type = "t2.medium"

  # EBS volume configuration
  ebs_block_device {
    device_name = "/dev/sdh"
    volume_size = 20
  }
}

# Security group for EC2 instances
resource "aws_security_group" "ec2_security_group" {
  name        = "ec2_sg"
  description = "Allow SSH and HTTP"
  vpc_id      = "vpc-xxxxxxxx" # Replace with your VPC ID

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
