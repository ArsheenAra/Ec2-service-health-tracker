# EC2 Service Health and Incident Tracker

An automated monitoring solution deployed on AWS EC2 that tracks HTTP service availability, disk utilization, and incident recovery using Python, Linux, and MySQL.

## Technologies Used

- AWS EC2 — Cloud infrastructure
- Ubuntu Linux — Operating system
- Python 3 — Monitoring and incident management
- MySQL — Health check and incident storage
- Nginx — Monitored HTTP service
- Cron — Automated task scheduling
- SSH and SCP — Remote access and application deployment
- Git and GitHub — Version control

## Key Features

- Automated HTTP health checks every minute
- Root filesystem disk utilization monitoring
- Persistent health check history in MySQL
- Automatic incident creation upon service failure
- Duplicate incident prevention during continuous outages
- Automatic incident closure upon service recovery
- SQL-based outage duration and recovery reporting
- Environment-based configuration and restricted database permissions

## Architecture

The monitoring script runs on an Ubuntu EC2 instance at one-minute intervals using cron. It checks the availability of the Nginx web server, measures disk utilization, and stores monitoring results in MySQL.

## Database Design

| Table | Purpose |
|---|---|
| health_checks | Stores individual HTTP checks, timestamps, disk utilization and error messages |
| incidents | Stores outage opening and recovery timestamps |

## Incident Management Workflow

1. A successful HTTP response is recorded as UP.
2. The first failed check opens an incident.
3. Subsequent failed checks retain the existing open incident.
4. A successful check after an outage closes the incident.
5. The SQL report calculates the observed outage duration.

## Deployment

- Developed and tested locally using Ubuntu WSL.
- Provisioned an Ubuntu EC2 instance in the us-west-1 region.
- Configured SSH access through a restricted security group.
- Deployed project files using SCP.
- Installed Python dependencies in a virtual environment.
- Created the MySQL database using the SQL schema file.
- Configured a dedicated database user and environment variables.
- Automated monitoring using cron with a one-minute interval and file locking.

## Test Results

### Local Environment

Successfully validated incident creation, repeated failure handling, and service recovery.

Observed outage duration: 597 seconds.

### AWS EC2 Environment

Simulated an outage by stopping Nginx and subsequently restarting it. Consecutive failed checks maintained a single open incident. The automated monitor successfully recorded service recovery.

| Metric | Observed result |
|---|---|
| Incident ID | 1 |
| Opened at (UTC) | 2026-12-10 16:33:01 |
| Recovered at (UTC) | 2026-12-10 16:37:01 |
| Incident status | RECOVERED |
| Observed outage duration | 240 seconds |
| Monitoring interval | 60 seconds |

## Security Practices

- SSH access restricted to the administrator's IP address.
- MySQL accessed locally using a dedicated application account.
- Database credentials managed using environment variables.
- Sensitive configuration excluded from version control.
- Database permissions limited to SELECT, INSERT and UPDATE.

## Project Outcome

Successfully developed, deployed, automated, and validated a cloud-based service monitoring and incident tracking application with persistent database storage and SQL reporting.

## Architecture Diagram

```mermaid
graph TD
    A["Cron every 60 seconds"] --> B["Python Monitor"]
    B --> C["Nginx HTTP Health Check"]
    B --> D["Linux Disk Usage"]
    C --> E["Incident Management Logic"]
    E --> F["MySQL Database"]
    D --> F
    F --> G["SQL Incident Report"]
```
