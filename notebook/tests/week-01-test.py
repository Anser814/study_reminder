"""
Week 01 复习自测
填写 None 部分（替换为你的代码），然后运行看结果。
"""

def q1_create_variables():
    """Q1: 创建一个字符串变量 name 和整数变量 age"""
    name = None   # 你的代码：name = "你的名字"
    age = None    # 你的代码：age = 18
    assert isinstance(name, str), "name 应该是字符串 (str)"
    assert isinstance(age, int), "age 应该是整数 (int)"
    print(f"[PASS] name={name}, age={age}")
    return True


def q2_type_conversion():
    """Q2: 把字符串 "42" 转成整数"""
    s = "42"
    num = None    # 你的代码：int(s)
    assert num == 42, f"预期 42，得到 {num}"
    assert isinstance(num, int), "num 应该是 int"
    print("[PASS] 类型转换成功")
    return True


def q3_even_or_odd():
    """Q3: 判断一个数是偶数还是奇数"""
    num = 7
    result = None  # 你的代码：用 % 运算符判断奇偶，返回 "even" 或 "odd"
    assert result == "odd", f"预期 'odd'，得到 {result}"
    print("[PASS] 奇偶判断正确")
    return True


def q4_grade_classifier():
    """Q4: 根据分数返回等级 (A:>=90, B:>=80, C:>=70, D:>=60, F:<60)"""
    score = 85
    grade = None  # 你的代码：用 if/elif/else 判断等级
    assert grade == "B", f"预期 'B'，得到 {grade}"
    print("[PASS] 成绩等级正确")
    return True


def q5_loop_sum():
    """Q5: 用 for 循环计算 1 到 10 的总和"""
    total = 0
    # 你的代码：for + range
    assert total == 55, f"预期 55，得到 {total}"
    print(f"[PASS] 1+...+10 = {total}")
    return True


def q6_while_countdown():
    """Q6: 用 while 循环从 10 倒数到 1，存在列表里返回"""
    result = []
    # 你的代码：while 循环，每次把数字添加到 result
    assert result == [10, 9, 8, 7, 6, 5, 4, 3, 2, 1], f"预期倒序列表，得到 {result}"
    print(f"[PASS] 倒序正确")
    return True


def q7_nested_loop():
    """Q7: 用嵌套循环生成一个 3x3 的坐标列表"""
    coords = []
    # 你的代码：外层 for i in range(1,4)，内层 for j in range(1,4)
    # 每次把 (i,j) 元组添加到 coords
    assert len(coords) == 9, f"预期 9 个坐标，得到 {len(coords)}"
    assert (2, 3) in coords, "应该包含 (2,3)"
    print(f"[PASS] 坐标生成正确，共 {len(coords)} 个")
    return True


all_questions = [
    q1_create_variables,
    q2_type_conversion,
    q3_even_or_odd,
    q4_grade_classifier,
    q5_loop_sum,
    q6_while_countdown,
    q7_nested_loop,
]

passed = 0
for q in all_questions:
    try:
        if q():
            passed += 1
    except AssertionError as e:
        print(f"[FAIL] {q.__name__}: {e}")
    except Exception as e:
        print(f"[ERROR] {q.__name__}: {e}")

total = len(all_questions)
print(f"\n{'='*30}")
print(f"得分: {passed}/{total}")
if passed == total:
    print("全部通过！准备进入下一阶段 🎉")
else:
    print(f"还有 {total-passed} 题未通过，复习后再试。")
