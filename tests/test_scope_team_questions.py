from planning_poker_common.scope.team_questions import (
    days_open_between,
    manual_question_with_release_meta,
    merge_team_scope_questions_into_snapshot,
    normalize_team_scope_questions,
    register_open_jira_questions,
    resolved_question_with_release_meta,
)


def test_normalize_team_scope_questions_defaults():
    assert normalize_team_scope_questions(None) == {
        "manual_questions": [],
        "resolved_questions": [],
        "tracked_jira": {},
    }


def test_register_open_jira_questions_adds_metadata_once():
    store = normalize_team_scope_questions({})
    updated = register_open_jira_questions(
        store,
        question_ids={"ABC-1", "ABC-2"},
        release_name="iOS 2.5.0",
        registered_at="2026-06-01T10:00:00+00:00",
    )
    assert updated["tracked_jira"]["ABC-1"]["created_release_name"] == "iOS 2.5.0"
    again = register_open_jira_questions(
        updated,
        question_ids={"ABC-1"},
        release_name="iOS 2.6.0",
        registered_at="2026-06-10T10:00:00+00:00",
    )
    assert again["tracked_jira"]["ABC-1"]["created_release_name"] == "iOS 2.5.0"


def test_merge_team_scope_questions_into_snapshot_sorts_resolved_newest_first():
    snapshot = {"plan_issues": [], "unplan_issues": [], "metrics": {}, "refreshed_at": "2026-06-01"}
    team_questions = normalize_team_scope_questions(
        {
            "manual_questions": [manual_question_with_release_meta(
                text="Need rollback?",
                actor_name="PO",
                question_id="manual-1",
                release_name="Android 2.4",
                created_at="2026-05-01T10:00:00+00:00",
            )],
            "resolved_questions": [
                resolved_question_with_release_meta(
                    {"id": "manual-2", "summary": "Old", "created_at": "2026-04-01T10:00:00+00:00"},
                    question_id="manual-2",
                    comment="done",
                    actor_name="PO",
                    release_name="Android 2.3",
                    resolved_at="2026-04-10T10:00:00+00:00",
                ),
                resolved_question_with_release_meta(
                    {"id": "manual-3", "summary": "New", "created_at": "2026-05-01T10:00:00+00:00"},
                    question_id="manual-3",
                    comment="done",
                    actor_name="PO",
                    release_name="Android 2.4",
                    resolved_at="2026-05-20T10:00:00+00:00",
                ),
            ],
        }
    )
    merged = merge_team_scope_questions_into_snapshot(snapshot, team_questions)
    assert merged["manual_questions"][0]["created_release_name"] == "Android 2.4"
    assert merged["resolved_questions"][0]["id"] == "manual-3"


def test_days_open_between_counts_calendar_days():
    assert days_open_between("2026-06-01T10:00:00+00:00", "2026-06-04T18:00:00+00:00") == 3
