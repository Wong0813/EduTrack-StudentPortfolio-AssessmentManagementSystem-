"""Portfolio repository for EduTrack (CR-003 optimized)."""


def get_student_portfolios(db_conn, student_id: str) -> list:
    """Fetch student portfolios and assessments in a single joined query."""
    return db_conn.execute(
        """
        SELECT p.id, p.title, a.id AS assessment_id, a.score
        FROM portfolios p
        LEFT JOIN assessments a ON a.portfolio_id = p.id
        WHERE p.student_id = ?
        ORDER BY p.created_at DESC
        """,
        (student_id,),
    ).fetchall()
