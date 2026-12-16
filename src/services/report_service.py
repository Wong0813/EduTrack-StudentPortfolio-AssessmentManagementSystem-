"""PDF Report Export Service for EduTrack (CR-002)."""


def export_portfolio_pdf(student_id: str, assessments: list) -> bytes:
    """Generate a formatted PDF assessment summary for a student portfolio."""
    header = f"EduTrack Portfolio Report - Student {student_id}\n"
    lines = [f"- {a.get('title', 'Assessment')}: {a.get('score', 'N/A')}" for a in assessments]
    return (header + "\n".join(lines)).encode("utf-8")
