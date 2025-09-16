resource "aws_instance" "web" {
  # TODO: configure AMI and instance_type
}

resource "aws_s3_bucket" "mybucket" {
  # Missing required bucket name
}

variable "region" {
  default = null
}

resource "aws_security_group" "example" {
}  # Empty resource block
