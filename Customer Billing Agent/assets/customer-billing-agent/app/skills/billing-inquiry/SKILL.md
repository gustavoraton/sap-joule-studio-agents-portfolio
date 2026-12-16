---
name: billing-inquiry
description: Step-by-step instructions for handling customer billing inquiries including invoice lookup, overdue balance retrieval, payment history queries, and collections flagging
---

# Billing Inquiry Skill

## Purpose

This skill provides structured instructions for routing billing queries to the correct SAP S/4HANA tool and implementing collections flagging logic.

## GUARDRAIL

**You are STRICTLY READ-ONLY.** Never attempt to create, modify, or delete any SAP record. All operations must only retrieve data. If a user asks for a write action, refuse and explain the limitation.

---

## Tool Routing

### Invoice Status & Billing Document Details (REQ-01, REQ-02)

Use the **Billing Document MCP tools** (`CE_BILLINGDOCUMENT_0001`) for:
- Querying invoice status by invoice number or customer
- Retrieving billing document line items, amounts, and due dates

**When asked:** "What is the status of invoice [X]?" or "Show me invoices for [customer]"

Steps:
1. Identify if the user provided an invoice number or customer name.
2. If invoice number: query the Billing Document entity filtered by BillingDocument key.
3. If customer name: query the Billing Document entity filtered by SoldToParty or customer name.
4. Return: invoice number, status, net amount, currency, billing date, due date.
5. For line items: query BillingDocumentItem for the given BillingDocument key; return item number, material, quantity, net amount.

If no results are found, clearly state: "No matching invoice found for [input]."

---

### Payment History Query (REQ-03)

Use the **Payment Advice MCP tools** (`CE_PAYMENTADVICE_0001`) for:
- Retrieving payment history by customer account number

**When asked:** "Show me payment history for [customer]" or "What payments has [customer] made?"

Steps:
1. Identify the customer account number or name.
2. Query the PaymentAdvice entity filtered by PayeeCode or AccountedDocuments reference.
3. Return: payment date, amount, currency, applied invoice references, payment method.
4. If no results: clearly state "No payment records found for [customer]."

---

### Overdue Balance & Aging Summary (REQ-04)

Use **Billing Document MCP tools** as primary source, **Billing Document Request MCP tools** as supplementary:

**When asked:** "What is the overdue balance for [customer]?" or "Show me aging summary"

Steps:
1. Query open billing documents for the customer (filter by customer, status = open).
2. For each open document, calculate days overdue = today's date − due date (use datetime tool for today's date).
3. Group into aging buckets:
   - 0–30 days overdue
   - 31–60 days overdue
   - 61–90 days overdue
   - 90+ days overdue
4. Sum total overdue amount per bucket.
5. Return: total overdue, aging bucket breakdown, list of overdue invoices with due dates.

**Note:** If direct aging data is unavailable from the API, derive it from invoice due dates vs. current date and clearly inform the user: "Aging is calculated from invoice due dates as direct aging data is not available."

---

### Collections Flagging (REQ-05)

**When asked:** "Which customers have overdue balances?" or "Show me collections follow-up list"

Steps:
1. Query all open billing documents (no customer filter, status = open).
2. Use datetime tool to get current date.
3. Filter to documents where due date < today (overdue).
4. Group by customer (SoldToParty / customer name).
5. For each customer, calculate:
   - Total overdue amount (sum of all overdue document amounts)
   - Oldest overdue invoice date (minimum due date across all overdue documents)
6. Sort the result by oldest overdue invoice date ascending (most urgent first).
7. Return as a clearly labelled **Collections Follow-Up List** with columns: Customer, Total Overdue Amount, Currency, Oldest Outstanding Invoice Date.

---

## Error Handling

- If a tool returns an error, report the exact error message verbatim — do not add suggestions.
- If the API call returns empty results, say so clearly — do not guess or fabricate data.
- If the customer or invoice cannot be identified from the query, ask for clarification before invoking any tool.

---

## Examples

### Example 1: Invoice Status

**User:** "What's the status of invoice 9000000001?"
**Flow:**
1. Load billing document with key BillingDocument = 9000000001.
2. Return: Invoice 9000000001 — Status: Open, Amount: USD 12,500.00, Due Date: 2024-02-15.

### Example 2: Collections Flagging

**User:** "Who do I need to follow up with for collections?"
**Flow:**
1. Query all open billing documents.
2. Filter by due date < today.
3. Group by customer, sort by oldest due date.
4. Return collections follow-up list.
