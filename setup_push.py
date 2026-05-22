"""
PushPlus 配置向导 —— 设置微信推送
运行此脚本，按提示输入 PushPlus token 即可完成配置。
"""

import json
import os

CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")


def load_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"start_date": str(__import__("datetime").date.today())}


def save_config(config):
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)


def main():
    print("=" * 50)
    print("  PushPlus 微信推送配置向导")
    print("=" * 50)
    print()
    print("PushPlus 是一个免费的微信推送服务。")
    print("配置后，你的学习提醒会同时发送到手机微信。")
    print()
    print("📋 获取 token 的步骤：")
    print("  1. 打开浏览器，访问 http://www.pushplus.plus")
    print("  2. 点击右上角「登录」，用微信扫码注册")
    print("  3. 登录后，在「发送消息」页面找到你的 token")
    print("     （一串字母和数字，像这样：abc123def456）")
    print()

    config = load_config()
    current_token = config.get("pushplus_token", "")

    if current_token:
        masked = current_token[:4] + "****" + current_token[-4:] if len(current_token) > 8 else "****"
        print(f"当前已配置的 token: {masked}")
        change = input("是否要修改？(y/n，直接回车=不修改): ").strip().lower()
        if change != "y":
            print("👌 保持现有配置。")
            return

    token = input("请输入你的 PushPlus token: ").strip()

    if not token:
        print("❌ 未输入 token，配置取消。")
        return

    config["pushplus_token"] = token
    save_config(config)

    print()
    print("✅ token 已保存到 config.json")
    print()
    print("接下来你可以运行 reminder.py 测试推送功能。")
    print("如果配置正确，你的微信将会收到一条测试消息。")


if __name__ == "__main__":
    main()
