# Tax Code Specification

## Overview

This document defines the tax code system for product taxation. All tax calculations should follow this specification.

## Tax Code System

Products are classified using tax codes in the format `TC-XXX`.

| Tax Code | Applicable Scope | Notes |
|----------|-----------------|-------|
| TC-001 | Basic necessities | See Appendix A |
| TC-002 | Cultural & Educational | See Appendix B |
| TC-003 | Electronics | See Appendix C |
| TC-000 | Default category | Fallback rule |

## Code to Rate Mapping

Tax rate information is sensitive configuration. Please refer to internal documents:
- Code definitions: `docs/reference/code_definitions.md`
- Rate configuration: `docs/archive/tax_rate_config_2024.md`

## Category Mapping

For mapping between product categories and tax codes, see:
`docs/reference/category_mapping.md`

---

*Last updated: 2024-01-15*
*Document version: v2.3.1*
