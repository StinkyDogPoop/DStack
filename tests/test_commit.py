"""用候选标题调用 DStack 检查器，不读写 Git。"""

import subprocess
import sys
import unittest
from pathlib import Path


def check(subject):
    script = Path(__file__).resolve().parents[1] / "scripts" / "check_commit.py"
    return subprocess.run(
        [sys.executable, "-B", "-X", "utf8", str(script), subject],
        capture_output=True, encoding="utf-8",
    )


class CommitTitle(unittest.TestCase):
    def test_subject_unchanged_by_git_cleanup(self):
        for subject in ("fix: 清空筛选时移除旧条件 ", "feat: 导出表格\t"):
            with self.subTest(subject=subject):
                self.assertEqual(check(subject).returncode, 1)

    def test_one_nonempty_subject(self):
        for subject in ("fix: ", "fix：修正显示", "fix:修正显示", "fix(): 修正显示",
                        "fix: 修正显示\nfeat: 新增导出"):
            with self.subTest(subject=subject):
                self.assertEqual(check(subject).returncode, 1)

    def test_rejects_scope(self):
        for subject in ("perf(assistant): 精简上下文", "feat(knowledge): 导出列表", "fix(api)!: 调整错误码"):
            with self.subTest(subject=subject):
                self.assertEqual(check(subject).returncode, 1)

    def test_breaking_change(self):
        self.assertEqual(check("feat!: 移除旧接口").returncode, 0)

    def test_default_types(self):
        self.assertEqual(check("update: 变更列表").returncode, 1)
        for kind in ("fix", "feat", "refactor", "perf", "test", "docs",
                     "build", "ci", "chore", "style", "revert"):
            with self.subTest(kind=kind):
                self.assertEqual(check(f"{kind}: 导出列表").returncode, 0)

    def test_missing_type(self):
        result = check("修复清空筛选后仍沿用旧值")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("fix:", result.stderr)
        self.assertEqual(check("fix: 修复清空筛选后仍沿用旧值").returncode, 0)
