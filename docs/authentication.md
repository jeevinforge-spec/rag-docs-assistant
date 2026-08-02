# Authentication

The TaskFlow API uses API key authentication. Include your key in the 
Authorization header of every request:

Authorization: Bearer YOUR_API_KEY

API keys can be generated from Settings > API Keys in your dashboard. 
Each key is scoped to a single workspace. Keys do not expire but can 
be revoked at any time.

## Rate Limits
- Free tier: 100 requests per hour
- Pro tier: 5,000 requests per hour
- Rate limit headers are included in every response: X-RateLimit-Remaining, X-RateLimit-Reset

## Errors
- 401 Unauthorized: missing or invalid API key
- 429 Too Many Requests: rate limit exceeded