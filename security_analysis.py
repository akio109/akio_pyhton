import numpy as np
import pandas as pd

print("=" * 60)
print("مثال A: تحليل محاولات تسجيل الدخول الفاشلة")
print("=" * 60)

# Failed login attempts for 10 user accounts
failed_logins = np.array([2, 0, 1, 25, 3, 0, 47, 1, 2, 30])

# Basic statistics
print("Total failed attempts:", failed_logins.sum())
print("Average per account:", failed_logins.mean())
print("Maximum on one acct:", failed_logins.max())
print("Minimum on one acct:", failed_logins.min())

# Flag suspicious accounts: more than 10 failed attempts
suspicious = failed_logins > 10
print("Suspicious flags:", suspicious)
print("Suspicious accounts:", np.where(suspicious)[0])

print("\n" + "=" * 60)
print("مثال B: قراءة وتصفية سجل المصادقة")
print("=" * 60 + "\n")

# Build a small log directly in code (in real life you would read a CSV file)
log = pd.DataFrame({
    "username": ["alice", "bob", "alice", "charlie", "bob", "alice", "eve", "eve", "eve", "bob"],
    "ip": ["10.0.0.1", "10.0.0.2", "10.0.0.1", "10.0.0.3", "10.0.0.2", "10.0.0.1", "45.9.12.7", "45.9.12.7", "45.9.12.7", "10.8.8.2"],
    "time": ["08:01", "08:05", "08:07", "08:10", "08:12", "08:15", "08:20", "08:21", "08:22", "08:25"],
    "result": ["success", "success", "fail", "success", "fail", "success", "fail", "fail", "fail", "success"]
})

print("Full log:")
print(log)

print("\n" + "-" * 60)
print("Failed login attempts only:")
print("-" * 60)
failed_log = log[log["result"] == "fail"]
print(failed_log)

print("\n" + "-" * 60)
print("Failed attempts grouped by IP:")
print("-" * 60)
failed_by_ip = failed_log.groupby("ip").size()
print(failed_by_ip)

print("\n" + "-" * 60)
print("Failed attempts grouped by username:")
print("-" * 60)
failed_by_user = failed_log.groupby("username").size()
print(failed_by_user)

print("\n" + "-" * 60)
print("IP addresses with more than 1 failed attempt:")
print("-" * 60)
suspicious_ips = failed_by_ip[failed_by_ip > 1]
print(suspicious_ips)

print("\n" + "-" * 60)
print("All failed attempts from suspicious IPs:")
print("-" * 60)
suspicious_ip_list = suspicious_ips.index.tolist()
suspicious_failed_log = failed_log[failed_log["ip"].isin(suspicious_ip_list)]
print(suspicious_failed_log)
