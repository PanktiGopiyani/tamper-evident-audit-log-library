
# Design Note
## Tamper-evident Audit Log Library — EdTech

### 1. Objective
The objective is to develop a reusable Python library that records field-level changes in student records and detects modifications to audit history.

### 2. Data Model
Each field-level change contains:
- Field name
- Previous value
- New value
- Type of operation

Each audit entry contains:
- Sequence number
- Record ID
- Change details
- Previous entry hash
- Current entry hash

### 3. Algorithms

**Field-Level Diff Generation**
1. Compare the old and new records.
2. Identify added fields.
3. Identify removed fields.
4. Identify updated fields.
5. Ignore unchanged fields.

**Hash Chain Verification**
1. Generate a SHA-256 hash for each audit entry.
2. Store the previous entry's hash.
3. Link each new entry to the previous hash.
4. Recalculate hashes during verification.
5. Report whether the audit history is valid.

### 4. Edge Cases
- Empty records.
- Unchanged records.
- Added or removed fields.
- Missing fields.
- Modified audit entries.
- Invalid input data.
- Unsupported language selection.

### 5. Localization
The library supports English, Hindi and Gujarati messages. English is used as the fallback language.

### 6. Security Considerations
Hash chaining helps detect modifications to audit entries. The latest trusted hash should be protected separately to prevent undetected rewriting of the complete chain.

### 7. Testing
Automated tests are written using pytest to check field-level changes, hash-chain verification and multilingual messages.

### 8. Future Improvements
- Database integration.
- User authentication and access control.
- Secure external storage of trusted hashes.
- More comprehensive input validation.
