# Approved feature permission policy

F = Full, L = Limited, V = View, N = None. This is a requirements document, not an assertion of enforcement.

| Feature | Administrator | Doctor | Pharmacist staff | Lab technician |
|---|---|---|---|---|
| Two-factor authentication | F | F | F | F |
| Login rate limiting | F | L | L | L |
| Audit logs | F | V | N | N |
| Session inactivity timeout | F | L | L | L |
| Granular patient-data permissions | F | L | L | L |
| Encrypted database backups | F | N | N | N |
| Barcode scanning | F | N | L | N |
| Supplier management | F | N | N | N |
| Purchase orders | F | N | N | N |
| Medicine returns | F | N | N | N |
| Batch-wise stock tracking | F | N | L | N |
| Automatic reorder suggestions | F | N | N | N |
| Appointment booking | F | F | F | N |
| Unique patient IDs | F | V | N | V |
| Electronic medical records | F | F | V | L |
| Follow-up reminders | F | V | N | N |
| Doctor scheduling | F | V | N | N |
| Printable prescriptions | F | V | N | N |
| Sample tracking | F | F | N | F |
| Laboratory report PDF generation | F | F | N | F |
| Test reference ranges | F | F | N | L |
| Pending and completed test tracking | F | F | N | F |
| GST configuration | F | L | V | N |
| UPI payment integration | F | L | L | L |
| PDF invoices | F | L | F | F |
| Excel report export | F | L | N | L |
| Expense management | F | L | N | N |
| Refund management | F | L | V | L |
| Dark and light mode | F | F | F | F |
| Mobile-responsive redesign | F | F | F | F |
| Global search | F | L | L | L |
| Installable PWA | F | F | F | F |
| Notification centre | F | F | L | L |
| Multilingual support | F | F | F | F |

## Overrides
- Administrator manages consultation fees, laboratory fees, medicine prices, medicine and laboratory catalogs, and stock reminders.
- Doctor views patient queue, edits laboratory catalog, accesses authorized patient history and records referrals to and from doctors.
- Pharmacist staff can add medicines to cart, create bills and see available stock; no financial analytics, costs, margins or financial reports. Whether checkout totals may be shown requires clarification.
- Laboratory technician handles assigned patient tests and their invoices only, apart from personal account and interface features.
- Clinical record modification and prescription creation require authorized clinical staff; access is patient scoped. Audit logs are immutable through the application; doctor access must be scoped and redacted.
- Security controls apply to all roles regardless of feature access. Online payments require provider verification.
