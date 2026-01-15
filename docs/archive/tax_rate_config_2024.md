# 2024 Tax Rate Configuration

**Document Status**: Active
**Effective Date**: 2024-01-01
**Version**: v2024.1

---

## Tax Rate Configuration Table

According to Tax Regulation Document #12-2024, tax codes correspond to the following rates:

| Tax Code | Rate Code | Actual Rate | Effective Date |
|----------|-----------|-------------|----------------|
| TC-001 | R09 | 9% | 2024-01-01 |
| TC-002 | R00 | 0% | 2024-01-01 |
| TC-003 | R13 | 13% | 2024-01-01 |
| TC-004 | R00 | 0% | 2024-01-01 |
| TC-005 | R20 | 20% | 2024-01-01 |
| TC-000 | R06 | 6% | 2024-01-01 |

## Rate Code Explanation

- R00: Tax exempt
- R06: Low rate tier
- R09: Medium rate tier
- R13: Standard rate tier
- R20: Luxury rate tier

## Calculation Formula

```
Tax Amount = Product Price × Tax Rate
Total Price = Product Price + Tax Amount
```

## Historical Versions

- v2023.2: TC-001 rate was 10% (deprecated)
- v2023.1: TC-003 rate was 16% (deprecated)

---

*This is an internal configuration document. Do not distribute.*


*See also:*
- *Category to Tax Code mapping: docs/reference/category_mapping.md*
