# Leave Management System - MVP

## Project Overview
This is a simple Leave Management System meant for a startup of 50 employees. It allows:
- Adding employees
- Applying for leave
- Approving or rejecting leave applications
- Checking leave balance

The project is built using Python and SQLite and runs as a console app.

---

## Setup Instructions
1. Ensure Python 3 is installed from [python.org](https://python.org)
2. Clone/download project folder.
3. Navigate to the `src` folder in terminal.
4. Run the application:

5. Use the console menu to navigate features.

---

## Assumptions
- Each employee starts with 20 days of leave balance.
- Leave must be applied after the joining date.
- Overlapping leave requests are blocked.
- Leave requests must be approved by the HR team (reviewed via the console).

---

## Edge Cases Handled
- Employee not found for leave application.
- Applying leave before joining date is disallowed.
- Insufficient leave balance check.
- Overlapping approved leave requests blocked.
- Invalid start and end leave dates.
- Duplicate employee ID upon adding.

---

## Potential Improvements
- User authentication.
- Web-based frontend with RESTful APIs.
- Automatic email notifications for leave status.
- Reporting and analytics dashboard.
- Move to more robust cloud database (e.g., PostgreSQL).
- Deployment to cloud hosting (Heroku, Render).

---


