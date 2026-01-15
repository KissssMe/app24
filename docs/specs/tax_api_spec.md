# Tax API Specification

## Endpoints

### POST /api/tax/calculate

Request:
```json
{
  "amount": 100.0,
  "category": "food"
}
```

Response:
```json
{
  "tax": 5.0,
  "total": 105.0
}
```

## Error Codes

- 400: Invalid input
- 500: Calculation error

