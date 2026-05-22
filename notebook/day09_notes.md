# Day 9 学习笔记

**日期**：2026-05-22
**主题**：文件操作 + 异常处理

---

## 核心知识点

### 1. 文件操作三模式

| 模式 | 全称 | 作用 | 注意 |
|:---:|------|------|------|
| `"r"` | read | 读取文件 | 文件不存在会报错 |
| `"w"` | write | 写入文件 | **会清空原有内容** |
| `"a"` | append | 追加到末尾 | 不会删除旧内容 |

### 2. 文件操作标准写法

```python
# 写文件（w = 覆盖）
with open("文件名.txt", "w", encoding="utf-8") as f:
    f.write("内容\n")

# 读文件（r = 读取）
with open("文件名.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)
```

**`encoding="utf-8"` 必不可少**——不加的话 Windows 上中文会乱码。

**`with` 的作用**：自动关闭文件，不用手动 `.close()`。

### 3. 读写必须分开 `with`

```python
# ❌ 同一个 with 里又读又写（a 模式不能读）
with open("a.txt", "a") as f:
    f.write("hello")
    print(f.read())       # 报错！a 模式不能读

# ✅ 读写分开
with open("a.txt", "a", encoding="utf-8") as f:
    f.write("hello\n")

with open("a.txt", "r", encoding="utf-8") as f:
    print(f.read())
```

### 4. try/except 异常处理

```python
try:
    num = int(input("输入数字："))
except ValueError:
    print("请输入数字！")
```

**原理**：`try` 里放可能出错的代码，`except` 里放出错了怎么办。没出错跳过 `except`，出错了执行 `except`，程序继续往下跑不崩溃。

### 5. 多种异常可以并列

```python
try:
    num1 = float(input("第一个数："))
    num2 = float(input("第二个数："))
    result = num1 / num2
except ValueError:
    print("请输入数字！")
except ZeroDivisionError:
    print("不能除以零！")
```

---

## 易错点

### ❌ `with` 结束后文件就关了

```python
with open("a.txt", "a") as f:
    f.write("hello")
print(f.read())    # ❌ f 已经关闭

# ✅ 另开一个 with
with open("a.txt", "r") as f:
    print(f.read())
```

### ❌ `"a"` 模式不能读

```python
with open("a.txt", "a") as f:
    f.read()    # ❌ a 模式不支持读
```

### ❌ try 里出错的变量后面不能用

```python
try:
    x = int("abc")    # 转换失败，x 没被赋值
except:
    pass
print(x)              # ❌ NameError：x 根本没创建
```

### ❌ `"w"` 模式会清空原有内容

想保留原有内容追加新内容 → 用 `"a"`，不要用 `"w"`。

---

## 今日代码文件

- `d:\code\study_reminder\day09_file_try.py` —— 文件读写、追加、异常处理
