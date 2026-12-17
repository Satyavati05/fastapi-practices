
from app.token import create_access_token, verify_access_token

# Generate token
token = create_access_token({"sub": "1"})

print("Generated token:")
print(token)

# Verify token
user_id = verify_access_token(token)

print("Verified user ID:", user_id)

# Test an invalid token
invalid_result = verify_access_token("invalid.token.here")

print("Invalid token result:", invalid_result)
