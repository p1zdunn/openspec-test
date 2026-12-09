# Design: Task Tags Architecture
## Data Model
- Task dict extended with key 'tags': list[str] (default empty list).
## API Endpoints
- POST /tasks: accepts optional query param 'tags' (comma-separated string, e.g. 'work,urgent').
- GET /tasks: accepts optional query param 'tag' to filter tasks containing this tag.
## Edge Cases
- Empty tags string results in [].
- Filtering is case-insensitive.
