# Software Requirements Specification (SRS)

**Project:** Broken-Project (V&V Course)  
**Version:** 1.0  
**Status:** Baseline  
**Last Updated:** February 7, 2026

---

## Document Purpose

This document is designed to be the **"Source of Truth"** for validation and verification (V&V) activities. In a real-world V&V scenario, the code is measured against this document. Any deviation in the code—even if the code "works"—is considered a failure.

---

## 1. Introduction

### 1.1 Objective

The objective of this project is to provide a stable, verifiable web interface for database connectivity status. As this is a "Safety-Critical" demonstration, all endpoints and connection logic must strictly adhere to the specifications below.

### 1.2 Scope

This SRS covers:
- Health monitoring endpoints
- Database connectivity requirements
- User feedback mechanisms
- Connection resilience and retry logic
- Security and containerization requirements

### 1.3 Intended Audience

This document is intended for:
- Students conducting V&V activities
- Developers implementing the application
- Quality assurance teams
- Project stakeholders

---

## 2. Functional Requirements

### 2.1 Requirements Table

| Req ID  | Requirement Description | Priority |
|---------|------------------------|----------|
| **REQ-01** | **Health Monitoring Endpoint:** The application shall expose a REST API endpoint at `/healthcheck`. This endpoint must return a `200 OK` status and a JSON body `{"status": "up"}`. | High |
| **REQ-02** | **Database Connectivity:** Upon accessing the root index (`/`), the application shall attempt to establish a connection to the PostgreSQL database using the provided environment credentials. | High |
| **REQ-03** | **Success Feedback:** If the database connection is successful, the index page shall display the message: `"Database Connected!"`. | Medium |
| **REQ-04** | **Connection Resilience:** The system shall implement a retry mechanism. If the database is not ready, the app should wait and retry rather than crashing (Maximum 5 attempts). | Critical |

### 2.2 Detailed Requirements

#### REQ-01: Health Monitoring Endpoint

**Description:**  
The application must provide a health check endpoint for monitoring purposes.

**Acceptance Criteria:**
- Endpoint path must be exactly `/healthcheck`
- HTTP method: `GET`
- Response status code: `200 OK`
- Response body: `{"status": "up"}`
- Response content-type: `application/json`

**Verification Method:**
- Manual testing via browser or cURL
- Automated endpoint testing

---

#### REQ-02: Database Connectivity

**Description:**  
The application must attempt database connection when the root endpoint is accessed.

**Acceptance Criteria:**
- Connection attempt triggered on `GET /`
- Database credentials must be read from environment variables
- No hardcoded credentials in source code
- Connection must use PostgreSQL protocol

**Verification Method:**
- Code review
- Integration testing with live database

---

#### REQ-03: Success Feedback

**Description:**  
Users must receive clear feedback when database connection succeeds.

**Acceptance Criteria:**
- Success message must be exactly: `"Database Connected!"`
- Message must be displayed in the browser
- Message must be visible to end users

**Verification Method:**
- Manual browser testing
- Automated UI testing

---

#### REQ-04: Connection Resilience

**Description:**  
The application must handle database unavailability gracefully.

**Acceptance Criteria:**
- Maximum of 5 connection retry attempts
- Wait period between retries (configurable)
- Application must not crash on connection failure
- Retry logic must be implemented before final failure

**Verification Method:**
- Negative testing (database down scenario)
- Log analysis
- Code review

---

## 3. Non-Functional Requirements

### 3.1 Security Requirements

| Req ID  | Requirement Description | Priority |
|---------|------------------------|----------|
| **SEC-01** | **Information Disclosure:** Under no circumstances shall the application display raw stack traces or database credentials (username/password) to the end-user in the browser. | Critical |

#### SEC-01: Information Disclosure Prevention

**Description:**  
The application must protect sensitive information from exposure.

**Acceptance Criteria:**
- No database passwords visible in browser output
- No database usernames visible in browser output
- No raw stack traces visible to end users
- Error messages must be user-friendly and generic
- Detailed error logging permitted in server logs only

**Verification Method:**
- Security code review
- Penetration testing
- Error scenario testing

---

### 3.2 Deployment Requirements

| Req ID  | Requirement Description | Priority |
|---------|------------------------|----------|
| **ENV-01** | **Containerization:** The entire application stack shall be deployable via a single `docker-compose up` command to ensure environmental parity. | High |

#### ENV-01: Containerization

**Description:**  
The application must be fully containerized for consistent deployment.

**Acceptance Criteria:**
- Single command deployment: `docker-compose up`
- All dependencies defined in `docker-compose.yml`
- No manual configuration required
- Environment parity across development and production

**Verification Method:**
- Deployment testing on clean environment
- Docker configuration review

---

## 4. Traceability Requirements

### 4.1 Traceability Goal

Students are required to map these requirements to the existing source code in `src/app.py`. Any discrepancy (e.g., misspelled routes, lack of error handling, or hardcoded credentials) must be logged in the **Requirements Traceability Matrix (RTM)**.

### 4.2 RTM Template

| Req ID | Requirement | Implementation Location | Status | Notes |
|--------|-------------|------------------------|--------|-------|
| REQ-01 | Health endpoint | `src/app.py:line_X` | Pass/Fail | |
| REQ-02 | DB connectivity | `src/app.py:line_Y` | Pass/Fail | |
| REQ-03 | Success message | `src/app.py:line_Z` | Pass/Fail | |
| REQ-04 | Retry mechanism | `src/app.py:line_W` | Pass/Fail | |
| SEC-01 | No credential exposure | `src/app.py:all` | Pass/Fail | |
| ENV-01 | Docker deployment | `docker-compose.yml` | Pass/Fail | |

---

## 5. Validation & Verification Activities

### 5.1 Lab 2 Instructions: How to Use This Document

#### Step 1: Review the Code
Open `src/app.py` and examine the implementation.

#### Step 2: Compare Against Requirements
For each requirement, verify:

**REQ-01:**
- ✅ Is there a route defined at `/healthcheck`?
- ✅ Does it return HTTP 200?
- ✅ Does it return `{"status": "up"}`?
- ⚠️ **Hint:** Check the spelling of the route carefully

**REQ-02:**
- ✅ Does the `/` route attempt database connection?
- ✅ Are credentials from environment variables?
- ✅ No hardcoded passwords?

**REQ-03:**
- ✅ Is the success message exactly `"Database Connected!"`?
- ✅ Is it displayed to the user?

**REQ-04:**
- ✅ Is there a retry loop?
- ✅ Maximum 5 attempts?
- ✅ Does the app avoid crashing?

**SEC-01:**
- ✅ Are stack traces hidden from users?
- ✅ Are credentials never printed to browser?
- ⚠️ **Hint:** Check what happens if the connection fails

**ENV-01:**
- ✅ Can the app start with just `docker-compose up`?
- ✅ Are all services defined?

#### Step 3: Audit Security
Pay special attention to SEC-01:
- What happens when database connection fails?
- Are error messages sanitized?
- Could an attacker learn sensitive information from error responses?

#### Step 4: Update the RTM
Fill out your Excel/Jira sheet indicating which requirements **"Passed"** or **"Failed"** the manual audit.

Document your findings:
- **Pass:** Requirement is fully satisfied
- **Fail:** Requirement is not met or partially met
- **N/A:** Requirement is not applicable

Include notes explaining why each requirement passed or failed.

---

## 6. Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-07 | V&V Team | Initial baseline release |

---

## 7. Approval

This document requires approval from:

- [ ] Project Lead
- [ ] Quality Assurance Lead
- [ ] Development Lead
- [ ] Course Instructor

---

## 8. References

- Docker Documentation: https://docs.docker.com/
- PostgreSQL Documentation: https://www.postgresql.org/docs/
- OWASP Security Guidelines: https://owasp.org/

---

**End of Document**