"""
学习提醒助手 —— 桌面弹窗 + 微信推送
每天运行后弹出窗口 + 发送微信消息，显示今日学习任务。
"""

import tkinter as tk
from tkinter import font as tkfont
import json
import os
from datetime import date, timedelta

# requests 用于发送微信推送（步骤2安装：pip install requests）
try:
    import requests
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False

# ============================================================
# 第一步：加载学习计划数据
# ============================================================
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PLAN_FILE = os.path.join(SCRIPT_DIR, "plan_data.json")
CONFIG_FILE = os.path.join(SCRIPT_DIR, "config.json")

with open(PLAN_FILE, "r", encoding="utf-8") as f:
    plan = json.load(f)

# ============================================================
# 第二步：确定今天是计划的第几天
# ============================================================
def load_or_create_config():
    """加载配置文件。如果不存在，以今天为起始日期创建一份。"""
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        config = {"start_date": str(date.today())}
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
        return config


def count_study_days(start_date, end_date):
    """计算从起始日到结束日之间有多少个学习日（周一至周五）。"""
    count = 0
    current = start_date
    while current <= end_date:
        if current.weekday() < 5:  # 周一到周五
            count += 1
        current += timedelta(days=1)
    return count


def get_today_task():
    """返回今日学习任务。周末返回休息提示。"""
    config = load_or_create_config()
    start = date.fromisoformat(config["start_date"])
    today = date.today()

    if today.weekday() >= 5:  # 周六或周日
        return {
            "is_rest": True,
            "message": "今天是休息日！🎉\n\n回顾一下本周学的内容，\n或者给自己放个假。",
            "week": None,
            "day": None,
        }

    day_index = count_study_days(start, today) - 1  # 从0开始

    if day_index < 0:
        return {
            "is_rest": True,
            "message": f"学习计划从 {start} 开始，\n还没有到哦！",
            "week": None,
            "day": None,
        }

    if day_index >= len(plan):
        return {
            "is_rest": True,
            "message": "🎓 恭喜！12周学习计划已经全部完成！\n\n去回顾你的项目，或者选择下一步方向继续深入学习。",
            "week": None,
            "day": None,
        }

    task = plan[day_index]
    return {
        "is_rest": False,
        "week": task["week"],
        "day": task["day"],
        "title": task["title"],
        "concept": task["concept"],
        "practice": task["practice"],
    }


# ============================================================
# 第三步：发送微信推送（通过 PushPlus）
# ============================================================
PUSHPLUS_URL = "http://www.pushplus.plus/send"


def send_push_notification(task):
    """通过 PushPlus 发送微信推送。如果没有配置 token 则跳过。"""
    if not HAS_REQUESTS:
        return False, "requests 库未安装，跳过推送。运行 pip install requests"

    config = load_or_create_config()
    token = config.get("pushplus_token", "")

    if not token:
        return False, "未配置 PushPlus token，跳过推送"

    # 格式化推送内容
    if task["is_rest"]:
        title = "📚 学习提醒 · 休息日"
        content = f"<p>{task['message'].replace(chr(10), '<br>')}</p>"
    else:
        title = f"📚 第{task['week']}周·第{task['day']}天：{task['title']}"
        content = f"""
        <h3>💡 今日概念</h3>
        <p>{task['concept']}</p>
        <hr>
        <h3>✍️ 动手练习</h3>
        <p>{task['practice']}</p>
        """

    try:
        resp = requests.post(
            PUSHPLUS_URL,
            json={"token": token, "title": title, "content": content, "template": "html"},
            timeout=10,
        )
        result = resp.json()
        if result.get("code") == 200:
            return True, "推送发送成功"
        else:
            return False, f"推送失败: {result.get('msg', '未知错误')}"
    except Exception as e:
        return False, f"推送失败(网络错误): {e}"


# ============================================================
# 第四步：创建 GUI 窗口
# ============================================================
def create_window(task):
    """根据任务数据创建并显示提醒窗口。"""
    root = tk.Tk()
    root.title("📚 学习提醒助手")
    root.geometry("520x480")
    root.resizable(False, False)

    # 窗口背景色
    root.configure(bg="#1e1e2e")

    # ---------- 字体 ----------
    title_font = tkfont.Font(family="Microsoft YaHei", size=20, weight="bold")
    subtitle_font = tkfont.Font(family="Microsoft YaHei", size=14)
    body_font = tkfont.Font(family="Microsoft YaHei", size=12)
    practice_font = tkfont.Font(family="Microsoft YaHei", size=11)
    button_font = tkfont.Font(family="Microsoft YaHei", size=12, weight="bold")

    # ---------- 主容器 ----------
    main_frame = tk.Frame(root, bg="#1e1e2e", padx=30, pady=20)
    main_frame.pack(fill="both", expand=True)

    if task["is_rest"]:
        # 休息日界面
        tk.Label(
            main_frame,
            text="🌤️",
            font=tkfont.Font(size=48),
            bg="#1e1e2e",
            fg="#f9e2af",
        ).pack(pady=(20, 10))

        tk.Label(
            main_frame,
            text=task["message"],
            font=body_font,
            bg="#1e1e2e",
            fg="#cdd6f4",
            justify="center",
        ).pack(pady=10)

    else:
        # 正常学习日界面
        # ---- 顶部标签：第X周·第X天 ----
        tag_frame = tk.Frame(main_frame, bg="#cba6f7", padx=14, pady=5)
        tag_frame.pack(anchor="w")
        tk.Label(
            tag_frame,
            text=f"第 {task['week']} 周 · 第 {task['day']} 天",
            font=subtitle_font,
            bg="#cba6f7",
            fg="#1e1e2e",
        ).pack()

        # ---- 标题 ----
        tk.Label(
            main_frame,
            text=task["title"],
            font=title_font,
            bg="#1e1e2e",
            fg="#cdd6f4",
            anchor="w",
            justify="left",
            wraplength=460,
        ).pack(anchor="w", pady=(16, 16))

        # ---- 分割线 ----
        tk.Frame(main_frame, bg="#45475a", height=1).pack(fill="x")

        # ---- 今日概念 ----
        concept_header = tk.Label(
            main_frame,
            text="💡 今日概念",
            font=subtitle_font,
            bg="#1e1e2e",
            fg="#a6e3a1",
            anchor="w",
        )
        concept_header.pack(anchor="w", pady=(14, 4))

        tk.Label(
            main_frame,
            text=task["concept"],
            font=body_font,
            bg="#1e1e2e",
            fg="#bac2de",
            anchor="w",
            justify="left",
            wraplength=460,
        ).pack(anchor="w")

        # ---- 动手练习 ----
        practice_header = tk.Label(
            main_frame,
            text="✍️ 动手练习",
            font=subtitle_font,
            bg="#1e1e2e",
            fg="#fab387",
            anchor="w",
        )
        practice_header.pack(anchor="w", pady=(14, 4))

        tk.Label(
            main_frame,
            text=task["practice"],
            font=practice_font,
            bg="#313244",
            fg="#cdd6f4",
            anchor="w",
            justify="left",
            wraplength=420,
            padx=14,
            pady=10,
        ).pack(anchor="w", fill="x")

    # ---------- 底部按钮 ----------
    btn_frame = tk.Frame(main_frame, bg="#1e1e2e")
    btn_frame.pack(side="bottom", fill="x", pady=(20, 0))

    def on_start():
        root.destroy()

    def on_later():
        root.destroy()

    # "稍后"按钮
    tk.Button(
        btn_frame,
        text="⏰ 稍后提醒",
        font=button_font,
        bg="#45475a",
        fg="#cdd6f4",
        activebackground="#585b70",
        activeforeground="#cdd6f4",
        relief="flat",
        padx=20,
        pady=10,
        cursor="hand2",
        command=on_later,
    ).pack(side="right", padx=(10, 0))

    # "开始学习"按钮
    tk.Button(
        btn_frame,
        text="✅ 开始学习",
        font=button_font,
        bg="#a6e3a1",
        fg="#1e1e2e",
        activebackground="#94e2d5",
        activeforeground="#1e1e2e",
        relief="flat",
        padx=20,
        pady=10,
        cursor="hand2",
        command=on_start,
    ).pack(side="right")

    # ---------- 窗口居中 ----------
    root.update_idletasks()
    w = root.winfo_width()
    h = root.winfo_height()
    x = (root.winfo_screenwidth() - w) // 2
    y = (root.winfo_screenheight() - h) // 2
    root.geometry(f"+{x}+{y}")

    # 让窗口置顶
    root.attributes("-topmost", True)

    root.mainloop()


# ============================================================
# 运行
# ============================================================
if __name__ == "__main__":
    task = get_today_task()
    send_push_notification(task)  # 发送微信推送（如果配置了token）
    create_window(task)
