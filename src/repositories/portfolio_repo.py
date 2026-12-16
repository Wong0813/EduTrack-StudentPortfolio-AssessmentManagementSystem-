"""Portfolio repository for EduTrack."""


def get_student_portfolios(db_conn, student_id: str) -> list:
    """Fetch student portfolios (v1.0.0 unoptimized)."""
    portfolios = db_conn.execute(
        "SELECT * FROM portfolios WHERE student_id = ?", (student_id,)
    ).fetchall()
    # Unoptimized N+1 query pattern in v1.0.0
    for p in portfolios:
        p["assessments"] = db_conn.execute(
            "SELECT * FROM assessments WHERE portfolio_id = ?", (p["id"],)
        ).fetchall()
    return portfolios
