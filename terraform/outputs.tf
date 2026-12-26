output "table_name" {
  value = aws_dynamodb_table.prestamos.name
}

output "function_name" {
  value = aws_lambda_function.api.function_name
}

output "api_id" {
  value = aws_api_gateway_rest_api.api.id
}

output "stage_name" {
  value = aws_api_gateway_stage.dev.stage_name
}

output "api_base_url" {
  value = "${var.aws_endpoint}/restapis/${aws_api_gateway_rest_api.api.id}/${aws_api_gateway_stage.dev.stage_name}/_user_request_"
}

output "api_base_url_internal" {
  value = "${var.internal_endpoint}/restapis/${aws_api_gateway_rest_api.api.id}/${aws_api_gateway_stage.dev.stage_name}/_user_request_"
}