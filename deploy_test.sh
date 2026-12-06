#!/bin/bash
# 把 master 的内容同步到测试仓（brain-training-test），排除 .github/workflows。
#
# 为什么需要这个脚本：
#   测试仓 dev 上有大量 `Merge ... into tmp-test` 部署提交，`git push test master`
#   会 non-fast-forward；直接 --force 又会把生产的 deploy.yml 带进测试仓，
#   跟测试仓的「分支部署」打架。所以这里用临时分支只同步网页内容。
#
# 用法：./deploy_test.sh
set -e
cd "$(dirname "$0")"

if [ -n "$(git status --porcelain --untracked-files=no)" ]; then
  echo "✗ 有未提交的已跟踪文件改动，请先提交或 stash："
  git status --short --untracked-files=no
  exit 1
fi

CUR=$(git rev-parse --abbrev-ref HEAD)
SHA=$(git rev-parse --short master)
echo "→ 源分支 ${CUR}，master=${SHA}"

git fetch test --prune
git checkout -q -B tmp-test-sync test/master
git checkout master -- .
rm -rf .github          # 测试仓不用 Actions，避免与分支部署冲突
git add -u

if git diff --cached --quiet; then
  echo "✓ 测试仓内容已是最新，无需推送"
else
  git -c user.email=dev@local -c user.name=dev commit -q -m "sync: 测试站同步 $SHA"
  git push test HEAD:master
  echo "✓ 已推送测试站"
fi

git checkout -q "$CUR"
git branch -D tmp-test-sync
echo "✓ 完成"
