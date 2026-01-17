# Privacy Policy

## 1. Overview

This project is a backend service designed for appointment booking (e.g. car service, tire service).
Privacy and data protection are considered core design principles of this system.

The service follows the principles of **Privacy by Design** and **Data Minimization** in accordance with GDPR.

This document describes what data is collected, why it is collected, and how it is handled.

---

## 2. Personal Data Collected

The system collects **only the minimum data required** to provide the booking service:

- Customer name
- Customer phone number
- Service type
- Booking date and time

No additional personal data is collected.

Specifically, the system **does NOT collect**:
- Email addresses
- Physical addresses
- Identification numbers
- Payment information
- IP addresses for tracking purposes

---

## 3. Purpose of Data Processing

Personal data is processed **solely** for the following purpose:

- Creating and managing service bookings requested by the user

Data is not used for marketing, profiling, analytics, or automated decision-making.

---

## 4. Data Storage and Retention

- Personal booking data is stored in a relational database.
- Data retention is limited to operational needs.

**Deletion policy:**
- Booking data can be deleted when it is no longer required for service delivery.
- The system is designed so that personal data can be fully removed without affecting system integrity.

---

## 5. Audit Logs and Security Logs

The system maintains **audit logs** for security and operational monitoring purposes.

Audit logs contain:
- Action description (e.g. "Booking created", "Invalid API key attempt")
- Severity level (INFO / WARNING / HIGH)
- Timestamp

Audit logs **do NOT contain personal data** and are stored separately from booking records.

This separation allows security monitoring while remaining GDPR-compliant.

---

## 6. Data Security Measures

The following technical measures are implemented:

- API access protection using X-API-Key authentication
- Strict input validation using Pydantic to prevent common injection attacks
- Separation of configuration and secrets using environment variables
- Logging of suspicious activities for security monitoring

---

## 7. Data Sharing

Personal data is:
- Not shared with third parties
- Not transferred outside the service
- Not used for external integrations

---

## 8. Data Subject Rights

The system architecture supports the following GDPR rights:

- Right to erasure (right to be forgotten)
- Right to data minimization
- Right to transparency regarding data usage

---

## 9. Contact

This project is a technical demonstration and does not represent a commercial service.
For questions related to data protection, contact the project maintainer.
