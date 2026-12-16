"""只检查传入的提交标题，适用于 DStack 默认规范。"""

import argparse
import re
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("subject", help="一条候选提交的首行")
subject = parser.parse_args().subject

if subject != subject.rstrip():
    sys.exit("提交标题末尾不能有空白")

types = "fix|feat|refactor|perf|test|docs|build|ci|chore|style|revert"
if not re.fullmatch(rf"({types})(\([^\s()]+\))?!?: \S[^\r\n]*", subject):
    sys.exit("提交标题需要类型和结果，例如 fix: 修复清空筛选后仍沿用旧值")
