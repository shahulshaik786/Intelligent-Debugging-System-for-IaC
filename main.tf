# main.tf

# TODO: configure AMI and instance_type for EC2
resource "aws_instance" "web" {
  ami           = "ami-12345678"
  instance_type = "t2.micro"
}

Uncomment this block for S3 bucket configuration
resource "aws_s3_bucket" "mybucket" {
  bucket = "mybucket-example"
  acl    = "private"
}

variable "region" {
  default = "us-east-1"
}

# Empty resource block (no configuration inside)
resource "aws_s3_bucket" "empty_bucket" {
}

resource "aws_instance" "db" {
  ami           = "ami-23456789"
  instance_type = "t2.medium"
  # TODO: add EBS volume configuration
}

# Another TODO comment
# TODO: Configure security group for EC2 instances
