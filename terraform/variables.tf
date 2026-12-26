variable "aws_endpoint" {
  description = "FLOCI visto desde Windows"
  type        = string
  default     = "http://localhost:4566"
}

variable "internal_endpoint" {
  description = "FLOCI visto desde los contenedores"
  type        = string
  default     = "http://floci:4566"
}