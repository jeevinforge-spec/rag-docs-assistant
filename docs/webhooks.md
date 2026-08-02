# Webhooks

TaskFlow can send real-time notifications to your server when events occur.

## Setting up a webhook
POST /v1/webhooks
{
  "url": "https://yourserver.com/webhook-endpoint",
  "events": ["task.created", "task.completed", "task.deleted"]
}

## Payload format
Every webhook sends a POST request with a JSON body:
{
  "event": "task.created",
  "timestamp": "2026-01-15T10:30:00Z",
  "data": { ...task object... }
}

## Verifying webhook signatures
Each request includes an X-TaskFlow-Signature header, an HMAC-SHA256 
hash of the payload using your webhook secret. Always verify this 
signature before trusting the payload.

## Retries
If your endpoint doesn't return a 2xx response, TaskFlow retries 
delivery up to 5 times with exponential backoff over 24 hours.