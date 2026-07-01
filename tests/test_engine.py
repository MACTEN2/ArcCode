from app.engine import execute_submission
from app.schemas import CodeSubmission

TWO_SUM_CORRECT = """
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        complement = target - n
        if complement in seen:
            return [seen[complement], i]
        seen[n] = i
    return []
"""

TWO_SUM_WRONG = """
def two_sum(nums, target):
    return [-1, -1]
"""

TWO_SUM_SYNTAX_ERROR = """
def two_sum(nums, target)
    return [0, 1]
"""

TWO_SUM_RUNTIME_ERROR = """
def two_sum(nums, target):
    return 1 / 0
"""


def test_perfect_submission_deals_full_damage():
    submission = CodeSubmission(problem_id="two-sum", language="python", user_code=TWO_SUM_CORRECT)
    response = execute_submission(submission)

    assert response.success is True
    assert response.total_tests == 3
    assert response.passed_tests == 3
    assert response.damage_dealt == 100.0
    assert response.boss_counter_attack is False
    assert response.error is None
    assert all(result.passed for result in response.results)


def test_wrong_answer_submission_deals_no_damage():
    submission = CodeSubmission(problem_id="two-sum", language="python", user_code=TWO_SUM_WRONG)
    response = execute_submission(submission)

    assert response.success is True
    assert response.passed_tests == 0
    assert response.damage_dealt == 0.0
    assert response.boss_counter_attack is True
    assert all(not result.passed for result in response.results)


def test_syntax_error_submission_is_caught_safely():
    submission = CodeSubmission(problem_id="two-sum", language="python", user_code=TWO_SUM_SYNTAX_ERROR)
    response = execute_submission(submission)

    assert response.success is False
    assert response.passed_tests == 0
    assert response.damage_dealt == 0.0
    assert response.boss_counter_attack is True
    assert response.error is not None
    assert "SyntaxError" in response.error


def test_runtime_error_submission_is_caught_safely():
    submission = CodeSubmission(problem_id="two-sum", language="python", user_code=TWO_SUM_RUNTIME_ERROR)
    response = execute_submission(submission)

    assert response.success is False
    assert response.damage_dealt == 0.0
    assert response.boss_counter_attack is True
    assert response.error is not None
    assert "ZeroDivisionError" in response.error


def test_sandbox_blocks_imports():
    malicious_code = """
def two_sum(nums, target):
    import os
    return [0, 1]
"""
    submission = CodeSubmission(problem_id="two-sum", language="python", user_code=malicious_code)
    response = execute_submission(submission)

    assert response.success is False
    assert response.boss_counter_attack is True
    assert "ImportError" in response.error


def test_unknown_problem_id_returns_error():
    submission = CodeSubmission(problem_id="does-not-exist", language="python", user_code=TWO_SUM_CORRECT)
    response = execute_submission(submission)

    assert response.success is False
    assert response.total_tests == 0
    assert response.boss_counter_attack is True
    assert response.error is not None


def test_captures_stdout_per_test_case():
    code_with_print = """
def two_sum(nums, target):
    print("scanning battlefield")
    return [0, 1]
"""
    submission = CodeSubmission(problem_id="two-sum", language="python", user_code=code_with_print)
    response = execute_submission(submission)

    assert all("scanning battlefield" in result.stdout for result in response.results)
