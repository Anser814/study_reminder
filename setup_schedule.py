"""
定时任务配置向导 —— 设置每天自动提醒
运行此脚本，输入时间，自动创建 Windows 定时任务。
"""

import subprocess
import sys
import os

PYTHON_PATH = sys.executable
SCRIPT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reminder.py")
TASK_NAME = "StudyReminder"  # Windows 任务计划程序里的任务名称


def create_task(hour, minute):
    """使用 schtasks 命令创建每天定时运行的任务。"""
    time_str = f"{hour:02d}:{minute:02d}"
    tr_value = f'\\"{PYTHON_PATH}\\" \\"{SCRIPT_PATH}\\"'
    command = (
        f'schtasks /create /tn "{TASK_NAME}" '
        f'/tr "{tr_value}" '
        f"/sc daily /st {time_str} /f"
    )
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.returncode == 0, result.stdout + result.stderr


def task_exists():
    """检查任务是否已存在。"""
    result = subprocess.run(
        f'schtasks /query /tn "{TASK_NAME}"',
        shell=True, capture_output=True, text=True,
    )
    return result.returncode == 0


def delete_task():
    """删除已存在的任务。"""
    subprocess.run(
        f'schtasks /delete /tn "{TASK_NAME}" /f',
        shell=True, capture_output=True, text=True,
    )


def main():
    print("=" * 50)
    print("  Windows 定时提醒配置向导")
    print("=" * 50)
    print()

    if task_exists():
        print("⚠️  检测到已存在「学习提醒」定时任务。")
        choice = input("是否要修改提醒时间？(y/n): ").strip().lower()
        if choice == "y":
            delete_task()
            print("已删除旧任务。")
        else:
            print("👌 保持现有设置。")
            return

    print("请输入每天提醒的时间：")
    try:
        hour = int(input("  小时 (0-23，如早上8点就输入8): ").strip())
        minute = int(input("  分钟 (0-59，如8点30分就输入30): ").strip())
    except ValueError:
        print("❌ 输入格式不对，请输入数字。")
        return

    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        print("❌ 时间范围不对，小时0-23，分钟0-59。")
        return

    print()
    print(f"正在创建定时任务：每天 {hour:02d}:{minute:02d} 自动提醒...")
    success, output = create_task(hour, minute)

    if success:
        print(f"✅ 定时任务创建成功！")
        print()
        print(f"📅 从明天起，每天 {hour:02d}:{minute:02d}")
        print(f"   电脑会自动弹出学习提醒窗口。")
        print()
        print("你也可以在 Windows 搜索栏输入「任务计划程序」")
        print("找到名为「StudyReminder」的任务，随时修改或删除。")
    else:
        print("❌ 创建失败，错误信息：")
        print(output)
        print()
        print("手动设置方法：")
        print("1. 按 Win+R，输入 taskschd.msc，回车")
        print("2. 右侧点击「创建基本任务」")
        print("3. 名称填「StudyReminder」，触发器选「每天」")
        print("4. 操作选「启动程序」，程序填：")
        print(f"   {PYTHON_PATH}")
        print(f"   参数填：{SCRIPT_PATH}")


if __name__ == "__main__":
    main()
