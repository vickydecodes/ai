# Agent run

## 1. Human message

Order 1000 reached the customer, please close it out.

## 2. Ai message

**Tool call:** `mark_delivered`

```json
{
  "order_id": "1000"
}
```

## 3. Tool message

{"status": "delivered", "total": 499, "customer": "Asha"}

## 4. Ai message

Order 1000 has been marked as **delivered** and is now closed out (customer: Asha).
