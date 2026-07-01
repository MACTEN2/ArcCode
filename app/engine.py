import contextlib
import io
from typing import Any, Callable, Optional

from app.schemas import CodeSubmission, ExecutionResponse, HealthCheck, TestCaseResult


class ListNode:
    def __init__(self, val: int = 0, next: "ListNode | None" = None) -> None:
        self.val = val
        self.next = next


class TreeNode:
    def __init__(
        self, val: int = 0, left: "TreeNode | None" = None, right: "TreeNode | None" = None
    ) -> None:
        self.val = val
        self.left = left
        self.right = right


def _build_linked_list(values: list[int]) -> ListNode | None:
    head: ListNode | None = None
    tail: ListNode | None = None
    for value in values:
        node = ListNode(value)
        if head is None:
            head = node
        else:
            tail.next = node
        tail = node
    return head


def _linked_list_to_list(node: ListNode | None) -> list[int]:
    values = []
    while node is not None:
        values.append(node.val)
        node = node.next
    return values


def _build_tree(values: list[Any]) -> TreeNode | None:
    it = iter(values)
    root_val = next(it, None)
    if root_val is None:
        return None

    root = TreeNode(root_val)
    queue = [root]
    while queue:
        node = queue.pop(0)
        left_val = next(it, None)
        if left_val is not None:
            node.left = TreeNode(left_val)
            queue.append(node.left)
        right_val = next(it, None)
        if right_val is not None:
            node.right = TreeNode(right_val)
            queue.append(node.right)
    return root


def _tree_to_list(root: TreeNode | None) -> list[Any]:
    if root is None:
        return []

    values: list[Any] = []
    queue = [root]
    while queue:
        node = queue.pop(0)
        if node is None:
            values.append(None)
            continue
        values.append(node.val)
        queue.append(node.left)
        queue.append(node.right)

    while values and values[-1] is None:
        values.pop()
    return values


# Each entry's function_name is its slug with hyphens replaced by underscores,
# so the frontend can derive the expected function signature without a schema change.
MOCK_DB: dict[str, dict[str, Any]] = {
    "two-sum": {
        "function_name": "two_sum",
        "test_cases": [
            {"input": {"nums": [2, 7, 11, 15], "target": 9}, "expected": [0, 1]},
            {"input": {"nums": [3, 2, 4], "target": 6}, "expected": [1, 2]},
            {"input": {"nums": [3, 3], "target": 6}, "expected": [0, 1]},
        ],
    },
    "valid-anagram": {
        "function_name": "valid_anagram",
        "test_cases": [
            {"input": {"s": "anagram", "t": "nagaram"}, "expected": True},
            {"input": {"s": "rat", "t": "car"}, "expected": False},
            {"input": {"s": "a", "t": "ab"}, "expected": False},
        ],
    },
    "contains-duplicate": {
        "function_name": "contains_duplicate",
        "test_cases": [
            {"input": {"nums": [1, 2, 3, 1]}, "expected": True},
            {"input": {"nums": [1, 2, 3, 4]}, "expected": False},
            {"input": {"nums": [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]}, "expected": True},
        ],
    },
    "best-time-to-buy-sell-stock": {
        "function_name": "best_time_to_buy_sell_stock",
        "test_cases": [
            {"input": {"prices": [7, 1, 5, 3, 6, 4]}, "expected": 5},
            {"input": {"prices": [7, 6, 4, 3, 1]}, "expected": 0},
            {"input": {"prices": [2, 4, 1]}, "expected": 2},
        ],
    },
    "maximum-subarray": {
        "function_name": "maximum_subarray",
        "test_cases": [
            {"input": {"nums": [-2, 1, -3, 4, -1, 2, 1, -5, 4]}, "expected": 6},
            {"input": {"nums": [1]}, "expected": 1},
            {"input": {"nums": [5, 4, -1, 7, 8]}, "expected": 23},
        ],
    },
    "product-of-array-except-self": {
        "function_name": "product_of_array_except_self",
        "test_cases": [
            {"input": {"nums": [1, 2, 3, 4]}, "expected": [24, 12, 8, 6]},
            {"input": {"nums": [-1, 1, 0, -3, 3]}, "expected": [0, 0, 9, 0, 0]},
        ],
    },
    "trapping-rain-water": {
        "function_name": "trapping_rain_water",
        "test_cases": [
            {"input": {"height": [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]}, "expected": 6},
            {"input": {"height": [4, 2, 0, 3, 2, 5]}, "expected": 9},
        ],
    },
    "reverse-linked-list": {
        "function_name": "reverse_linked_list",
        "arg_builders": {"head": _build_linked_list},
        "result_serializer": _linked_list_to_list,
        "test_cases": [
            {"input": {"head": [1, 2, 3, 4, 5]}, "expected": [5, 4, 3, 2, 1]},
            {"input": {"head": [1, 2]}, "expected": [2, 1]},
            {"input": {"head": []}, "expected": []},
        ],
    },
    "merge-two-sorted-lists": {
        "function_name": "merge_two_sorted_lists",
        "arg_builders": {"list1": _build_linked_list, "list2": _build_linked_list},
        "result_serializer": _linked_list_to_list,
        "test_cases": [
            {"input": {"list1": [1, 2, 4], "list2": [1, 3, 4]}, "expected": [1, 1, 2, 3, 4, 4]},
            {"input": {"list1": [], "list2": []}, "expected": []},
            {"input": {"list1": [], "list2": [0]}, "expected": [0]},
        ],
    },
    "maximum-depth-of-binary-tree": {
        "function_name": "maximum_depth_of_binary_tree",
        "arg_builders": {"root": _build_tree},
        "test_cases": [
            {"input": {"root": [3, 9, 20, None, None, 15, 7]}, "expected": 3},
            {"input": {"root": []}, "expected": 0},
            {"input": {"root": [1, None, 2]}, "expected": 2},
        ],
    },
    "invert-binary-tree": {
        "function_name": "invert_binary_tree",
        "arg_builders": {"root": _build_tree},
        "result_serializer": _tree_to_list,
        "test_cases": [
            {"input": {"root": [4, 2, 7, 1, 3, 6, 9]}, "expected": [4, 7, 2, 9, 6, 3, 1]},
            {"input": {"root": [2, 1, 3]}, "expected": [2, 3, 1]},
            {"input": {"root": []}, "expected": []},
        ],
    },
    "diameter-of-binary-tree": {
        "function_name": "diameter_of_binary_tree",
        "arg_builders": {"root": _build_tree},
        "test_cases": [
            {"input": {"root": [1, 2, 3, 4, 5]}, "expected": 3},
            {"input": {"root": [1, 2]}, "expected": 1},
            {"input": {"root": []}, "expected": 0},
        ],
    },
}

# Only safe, side-effect-free builtins are exposed to user code. Notably absent:
# __import__, open, eval, exec, compile, getattr/setattr - this blocks filesystem,
# network, and reflection based sandbox escapes.
SAFE_BUILTINS: dict[str, Any] = {
    "abs": abs,
    "all": all,
    "any": any,
    "bool": bool,
    "dict": dict,
    "enumerate": enumerate,
    "float": float,
    "int": int,
    "len": len,
    "list": list,
    "map": map,
    "max": max,
    "min": min,
    "print": print,
    "range": range,
    "reversed": reversed,
    "round": round,
    "set": set,
    "sorted": sorted,
    "str": str,
    "sum": sum,
    "tuple": tuple,
    "zip": zip,
    "isinstance": isinstance,
    "True": True,
    "False": False,
    "None": None,
    "Exception": Exception,
    "ValueError": ValueError,
    "TypeError": TypeError,
    "IndexError": IndexError,
    "KeyError": KeyError,
    "ZeroDivisionError": ZeroDivisionError,
    "StopIteration": StopIteration,
}

# Exposed as plain globals (not builtins) so solutions for linked-list/tree
# problems can reference ListNode/TreeNode directly, e.g. `ListNode(val)`.
SANDBOX_EXTRA_GLOBALS: dict[str, Any] = {
    "ListNode": ListNode,
    "TreeNode": TreeNode,
}


def _compile_user_function(user_code: str, function_name: str) -> Callable:
    sandbox_globals: dict[str, Any] = {"__builtins__": SAFE_BUILTINS, **SANDBOX_EXTRA_GLOBALS}
    exec(user_code, sandbox_globals)
    solution_fn = sandbox_globals.get(function_name)
    if not callable(solution_fn):
        raise NameError(f"Solution must define a function named '{function_name}'")
    return solution_fn


def execute_submission(submission: CodeSubmission) -> ExecutionResponse:
    problem = MOCK_DB.get(submission.problem_id)
    if problem is None:
        return ExecutionResponse(
            success=False,
            total_tests=0,
            passed_tests=0,
            damage_dealt=0.0,
            boss_counter_attack=True,
            results=[],
            error=f"Unknown problem_id '{submission.problem_id}'",
        )

    test_cases = problem["test_cases"]
    total_tests = len(test_cases)
    arg_builders: dict[str, Callable] = problem.get("arg_builders", {})
    result_serializer: Callable = problem.get("result_serializer", lambda value: value)

    try:
        solution_fn = _compile_user_function(submission.user_code, problem["function_name"])
    except Exception as exc:
        return ExecutionResponse(
            success=False,
            total_tests=total_tests,
            passed_tests=0,
            damage_dealt=0.0,
            boss_counter_attack=True,
            results=[],
            error=f"{type(exc).__name__}: {exc}",
        )

    results: list[TestCaseResult] = []
    passed_tests = 0
    fatal_error: Optional[str] = None

    for case in test_cases:
        stdout_buffer = io.StringIO()
        actual: Any = None
        passed = False
        try:
            call_args = {
                key: (arg_builders[key](value) if key in arg_builders else value)
                for key, value in case["input"].items()
            }
            with contextlib.redirect_stdout(stdout_buffer):
                raw_result = solution_fn(**call_args)
            actual = result_serializer(raw_result)
            passed = actual == case["expected"]
        except Exception as exc:
            fatal_error = f"{type(exc).__name__}: {exc}"

        if passed:
            passed_tests += 1

        results.append(
            TestCaseResult(
                input=case["input"],
                expected=case["expected"],
                actual=actual,
                passed=passed,
                stdout=stdout_buffer.getvalue(),
            )
        )

    damage_dealt = round((passed_tests / total_tests) * 100, 2) if total_tests else 0.0
    boss_counter_attack = fatal_error is not None or passed_tests < total_tests

    return ExecutionResponse(
        success=fatal_error is None,
        total_tests=total_tests,
        passed_tests=passed_tests,
        damage_dealt=damage_dealt,
        boss_counter_attack=boss_counter_attack,
        results=results,
        error=fatal_error,
    )


def get_health_status() -> HealthCheck:
    return HealthCheck(status="ok")
