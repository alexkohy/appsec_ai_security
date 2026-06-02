
# AppSec AI Security Platform - Workspace V3

Local-only AI security assessment simulator with an advanced architecture review workspace.

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m app.main
```

Open: http://127.0.0.1:5000/workspace

## Features
- AI Security dashboard
- Assessment catalog
- Advanced drag-and-drop architecture workspace
- Pan/zoom, multi-select, alignment, examples
- Directional arrows, curved/straight connectors, delete controls
- AppSec inspection badge on every connection
- Mandatory and optional AppSec checks per connection
- Architecture-wide risk summary
- Export/import JSON


Workspace V6: Adds recommended AppSec explanation under component and connection AppSec views, including evidence to request and how to explain the risk in developer reviews.
