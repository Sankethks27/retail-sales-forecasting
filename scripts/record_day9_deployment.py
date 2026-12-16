
"""Run only after checking the live Streamlit dashboard."""
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import urlparse
import hashlib, json

ROOT = Path(__file__).resolve().parents[1]
summary_path = ROOT / "reports/157_day9_summary.json"
cloud_path = ROOT / "reports/158_day9_cloud_deployment.json"
if not summary_path.is_file():
    raise SystemExit("Run every cell of Day 9 first; reports/157_day9_summary.json is missing.")
summary = json.loads(summary_path.read_text(encoding="utf-8"))
v = summary["validation"]
if not (v["total_checks"] > 0 and v["passed_checks"] == v["total_checks"] and v["failed_checks"] == 0):
    raise SystemExit("Local validations must all pass before recording cloud deployment.")
for name, expected in summary["deployment"]["file_sha256"].items():
    p = ROOT / name
    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != expected:
        raise SystemExit(f"Deployment file changed after testing: {name}. Rerun Day 9 and redeploy.")
url = input("Enter the actual Streamlit Cloud URL: ").strip()
u = urlparse(url)
if not (u.scheme == "https" and u.hostname and u.hostname.endswith(".streamlit.app") and
        not u.username and not u.password and not u.port and u.path in ("", "/") and not u.params and not u.query and not u.fragment):
    raise SystemExit("Use the actual HTTPS streamlit.app homepage URL.")
url = f"https://{u.hostname}/"
answer = input("Have you verified all six live pages, filters, downloads, and permission to publish the derived forecast outputs? (yes/no): ").strip().lower()
if answer != "yes":
    raise SystemExit("Cloud deployment not recorded. Complete the manual checks first.")
record = {"cloud_deployed": True, "application_url": url,
          "verified_at": datetime.now(timezone.utc).isoformat(), "manual_cloud_verification": True,
          "pages_verified": 6, "publication_permission_confirmed_by_user": True,
          "file_sha256": summary["deployment"]["file_sha256"]}
cloud_path.write_text(json.dumps(record, indent=4), encoding="utf-8")
summary["deployment"].update({k:record[k] for k in ["cloud_deployed","application_url","verified_at","manual_cloud_verification","publication_permission_confirmed_by_user"]})
summary["status"] = "Completed"
summary_path.write_text(json.dumps(summary, indent=4), encoding="utf-8")
print("Day 9 cloud deployment recorded.")
print("Application URL:", url)
print("Status: Completed")
