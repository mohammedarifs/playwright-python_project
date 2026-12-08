
import base64

test_data = "secret_sauce"

# Encode: String -> Bytes -> Base64 Bytes -> String
# encoded_bytes = base64.b64encode(test_data.encode("utf-8"))
# encoded_str = encoded_bytes.decode("utf-8")

# Decode: Base64 String -> Base64 Bytes -> Original Bytes -> String
decoded_bytes = base64.b64decode(test_data.encode("utf-8"))
decoded_str = decoded_bytes.decode("utf-8")

print(f"Original: {test_data}")
# print(f"Encoded:  {encoded_str}")
print(f"Decoded:  {decoded_str}")
