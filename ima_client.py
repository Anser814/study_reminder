"""
IMA OpenAPI 客户端 —— 笔记管理
API 文档: https://ima.qq.com/agent-interface
"""

import os
import json
import requests

API_BASE = "https://ima.qq.com/openapi/note/v1"


def load_credentials():
    """加载 IMA 凭证：优先环境变量，其次配置文件"""
    client_id = os.environ.get("IMA_OPENAPI_CLIENTID") or _read_config("client_id")
    api_key = os.environ.get("IMA_OPENAPI_APIKEY") or _read_config("api_key")
    if not client_id or not api_key:
        raise RuntimeError(
            "未找到 IMA 凭证。请设置环境变量 IMA_OPENAPI_CLIENTID / IMA_OPENAPI_APIKEY，"
            "或将凭证写入 ~/.config/ima/client_id 和 ~/.config/ima/api_key"
        )
    return client_id, api_key


def _read_config(filename):
    path = os.path.join(os.path.expanduser("~"), ".config", "ima", filename)
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read().strip()
    return ""


class ImaClient:
    """IMA 笔记 API 客户端"""

    def __init__(self):
        self.client_id, self.api_key = load_credentials()
        self.session = requests.Session()

    def _post(self, path, body):
        """发送 POST 请求到 IMA API"""
        url = f"{API_BASE}/{path}"
        headers = {
            "ima-openapi-clientid": self.client_id,
            "ima-openapi-apikey": self.api_key,
            "Content-Type": "application/json; charset=utf-8",
        }
        body_bytes = json.dumps(body, ensure_ascii=False).encode("utf-8")
        resp = self.session.post(url, data=body_bytes, headers=headers, timeout=30)
        data = resp.json()
        if data.get("code") != 0:
            raise RuntimeError(f"IMA API 错误 (code={data.get('code')}): {data}")
        return data

    # ==================== 读取操作 ====================

    def list_folders(self, cursor="0", limit=20):
        """列出所有笔记本"""
        return self._post("list_note_folder_by_cursor", {"cursor": cursor, "limit": limit})

    def list_notes(self, folder_id="", cursor="", limit=20):
        """列出指定笔记本中的笔记（folder_id 为空则列出全部笔记）"""
        return self._post("list_note_by_folder_id", {
            "folder_id": folder_id, "cursor": cursor, "limit": limit
        })

    def search_notes(self, query, search_type=0, start=0, end=20):
        """搜索笔记
        search_type: 0=标题, 1=正文
        """
        return self._post("search_note_book", {
            "search_type": search_type,
            "query_info": {"title": query} if search_type == 0 else {"content": query},
            "start": start, "end": end,
        })

    def get_note(self, doc_id, fmt=0):
        """获取笔记内容
        fmt: 0=纯文本, 2=JSON（Markdown格式暂不支持）
        """
        return self._post("get_doc_content", {
            "doc_id": doc_id, "target_content_format": fmt
        })

    # ==================== 写入操作 ====================

    def create_note(self, content, folder_id=None):
        """创建新笔记（Markdown 格式），返回新笔记的 note_id"""
        body = {"content_format": 1, "content": content}
        if folder_id:
            body["folder_id"] = folder_id
        result = self._post("import_doc", body)
        return result.get("data", {}).get("note_id", "")

    def append_note(self, doc_id, content):
        """追加内容到已有笔记末尾，返回目标笔记的 note_id"""
        result = self._post("append_doc", {
            "doc_id": doc_id, "content_format": 1, "content": content
        })
        return result.get("data", {}).get("note_id", "")


# ==================== 便捷函数 ====================

def create_learning_note(content, title, client=None):
    """创建学习笔记，自动添加标题和时间戳"""
    if client is None:
        client = ImaClient()
    from datetime import date
    today = date.today().isoformat()
    full_content = f"# {title}\n\n> 日期：{today}\n\n{content}"
    return client.create_note(full_content)


def find_or_create_folder(client, folder_name):
    """查找指定名称的笔记本，不存在则无法创建（IMA API 不支持创建笔记本）"""
    result = client.list_folders()
    folders = result.get("note_book_folders", [])
    for f in folders:
        info = f.get("folder", {}).get("basic_info", {})
        if info.get("name") == folder_name:
            return info.get("folder_id")
    return None


# ==================== CLI ====================

if __name__ == "__main__":
    import sys
    client = ImaClient()

    if len(sys.argv) >= 2 and sys.argv[1] in ("-h", "--help"):
        print("用法:")
        print("  python ima_client.py                  列出笔记本")
        print("  python ima_client.py <文件路径> <标题>   创建笔记")
        sys.exit(0)

    if len(sys.argv) >= 3:
        # 从文件创建笔记
        filepath = sys.argv[1]
        title = sys.argv[2]
        if not os.path.exists(filepath):
            print(f"文件不存在: {filepath}")
            sys.exit(1)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        note_id = create_learning_note(content, title, client)
        # 更新映射
        from datetime import date
        mapping_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "notebook", "ima_mapping.json")
        mapping = {}
        if os.path.exists(mapping_path):
            with open(mapping_path, "r", encoding="utf-8") as f:
                mapping = json.load(f)
        mapping[date.today().isoformat()] = note_id
        with open(mapping_path, "w", encoding="utf-8") as f:
            json.dump(mapping, f, ensure_ascii=False, indent=2)
        print(f"✅ 笔记已创建: {title} (note_id={note_id})")
    else:
        print("=== IMA 笔记本列表 ===")
        result = client.list_folders()
        for f in result.get("note_book_folders", []):
            info = f.get("folder", {}).get("basic_info", {})
            print(f"  [{info.get('folder_type')}] {info.get('name')} — {info.get('note_number')} 篇笔记 (id={info.get('folder_id')})")
        print("连接成功！IMA API 工作正常。")
