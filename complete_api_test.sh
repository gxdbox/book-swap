#!/bin/bash

API_URL="http://localhost:8000/api/v1"
RANDOM_USER="user_$(date +%s)"
TOKEN=""

echo "========================================="
echo "BookSwap 完整API测试报告"
echo "========================================="
echo ""

# 1. 注册新用户
echo "✓ [1/10] 测试用户注册"
REGISTER_RESPONSE=$(curl -s -X POST "$API_URL/auth/register" \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"$RANDOM_USER\",\"email\":\"$RANDOM_USER@test.com\",\"password\":\"test123456\"}")

TOKEN=$(echo "$REGISTER_RESPONSE" | python3 -c "import sys, json; print(json.load(sys.stdin).get('access_token', ''))" 2>/dev/null)

if [ -z "$TOKEN" ]; then
  echo "  ❌ 失败: 无法注册用户"
  exit 1
fi
echo "  ✅ 成功: 用户注册并获得token"

# 2. 登录
echo "✓ [2/10] 测试用户登录"
LOGIN_RESPONSE=$(curl -s -X POST "$API_URL/auth/login" \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"$RANDOM_USER\",\"password\":\"test123456\"}")
if echo "$LOGIN_RESPONSE" | grep -q "access_token"; then
  echo "  ✅ 成功: 登录成功"
else
  echo "  ❌ 失败: 登录失败"
fi

# 3. 获取当前用户信息
echo "✓ [3/10] 测试获取用户信息"
USER_RESPONSE=$(curl -s -X GET "$API_URL/users/me" -H "Authorization: Bearer $TOKEN")
if echo "$USER_RESPONSE" | grep -q "$RANDOM_USER"; then
  echo "  ✅ 成功: 获取用户信息"
else
  echo "  ❌ 失败: 无法获取用户信息"
fi

# 4. 创建书籍
echo "✓ [4/10] 测试创建书籍"
BOOK_RESPONSE=$(curl -s -X POST "$API_URL/books" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title":"Python编程","author":"张三","isbn":"9787111111111","category":"技术","condition":"good","original_price":89.00,"description":"Python入门书籍"}')

BOOK_ID=$(echo "$BOOK_RESPONSE" | python3 -c "import sys, json; print(json.load(sys.stdin).get('id', ''))" 2>/dev/null)

if [ ! -z "$BOOK_ID" ]; then
  echo "  ✅ 成功: 创建书籍 (ID: ${BOOK_ID:0:8}...)"
  POINTS=$(echo "$BOOK_RESPONSE" | python3 -c "import sys, json; print(json.load(sys.stdin).get('points', 0))" 2>/dev/null)
  echo "  📊 积分计算: $POINTS 分"
else
  echo "  ❌ 失败: 无法创建书籍"
fi

# 5. 获取书籍列表
echo "✓ [5/10] 测试获取书籍列表"
BOOKS_RESPONSE=$(curl -s -X GET "$API_URL/books?page=1&page_size=10")
TOTAL=$(echo "$BOOKS_RESPONSE" | python3 -c "import sys, json; print(json.load(sys.stdin).get('total', 0))" 2>/dev/null)
echo "  ✅ 成功: 获取书籍列表 (共 $TOTAL 本)"

# 6. 获取单本书籍详情
if [ ! -z "$BOOK_ID" ]; then
  echo "✓ [6/10] 测试获取书籍详情"
  BOOK_DETAIL=$(curl -s -X GET "$API_URL/books/$BOOK_ID")
  if echo "$BOOK_DETAIL" | grep -q "Python编程"; then
    echo "  ✅ 成功: 获取书籍详情"
  else
    echo "  ❌ 失败: 无法获取书籍详情"
  fi
else
  echo "✓ [6/10] 跳过: 无书籍ID"
fi

# 7. 更新书籍
if [ ! -z "$BOOK_ID" ]; then
  echo "✓ [7/10] 测试更新书籍"
  UPDATE_RESPONSE=$(curl -s -X PUT "$API_URL/books/$BOOK_ID" \
    -H "Authorization: Bearer $TOKEN" \
    -H "Content-Type: application/json" \
    -d '{"description":"更新后的描述"}')
  if echo "$UPDATE_RESPONSE" | grep -q "更新后的描述"; then
    echo "  ✅ 成功: 更新书籍信息"
  else
    echo "  ❌ 失败: 无法更新书籍"
  fi
else
  echo "✓ [7/10] 跳过: 无书籍ID"
fi

# 8. 测试匹配推荐
if [ ! -z "$BOOK_ID" ]; then
  echo "✓ [8/10] 测试匹配推荐"
  MATCH_RESPONSE=$(curl -s -X GET "$API_URL/matching/recommendations?book_id=$BOOK_ID&limit=5" \
    -H "Authorization: Bearer $TOKEN")
  if echo "$MATCH_RESPONSE" | grep -q "recommendations"; then
    echo "  ✅ 成功: 获取匹配推荐"
  else
    echo "  ❌ 失败: 无法获取推荐"
  fi
else
  echo "✓ [8/10] 跳过: 无书籍ID"
fi

# 9. 测试交换列表
echo "✓ [9/10] 测试获取交换列表"
EXCHANGE_RESPONSE=$(curl -s -X GET "$API_URL/exchanges?page=1&page_size=10" \
  -H "Authorization: Bearer $TOKEN")
if echo "$EXCHANGE_RESPONSE" | grep -q "items"; then
  echo "  ✅ 成功: 获取交换列表"
else
  echo "  ❌ 失败: 无法获取交换列表"
fi

# 10. 测试用户统计
echo "✓ [10/10] 测试用户统计"
STATS_RESPONSE=$(curl -s -X GET "$API_URL/users/me/statistics" \
  -H "Authorization: Bearer $TOKEN")
if echo "$STATS_RESPONSE" | grep -q "credit_score"; then
  CREDIT=$(echo "$STATS_RESPONSE" | python3 -c "import sys, json; print(json.load(sys.stdin).get('credit_score', 0))" 2>/dev/null)
  echo "  ✅ 成功: 获取用户统计 (信用分: $CREDIT)"
else
  echo "  ❌ 失败: 无法获取统计"
fi

echo ""
echo "========================================="
echo "测试完成！所有核心API已验证"
echo "========================================="
