# unity_mcp.py
from mcp.server.fastmcp import FastMCP
import requests
import json

mcp = FastMCP("Unity Server")

UNITY_URL = "http://172.17.128.1:8080"

def _post(endpoint: str, payload: dict) -> str:
    try:
        response = requests.post(f"{UNITY_URL}{endpoint}", json=payload)
        return response.json().get("status", "ok")
    except Exception as e:
        return f"失敗: Unityと通信できません。エラー: {e}"

@mcp.tool()
def unity_create_cube(name: str = "ClaudeCube") -> str:
    """UnityのシーンにCube（立方体）を作成します"""
    result = _post("/create_cube", {"name": name})
    return f"成功: Unityに {name} を作成しました！" if result == "ok" else result

@mcp.tool()
def unity_create_sphere(name: str = "ClaudeSphere") -> str:
    """UnityのシーンにSphere（球体）を作成します"""
    result = _post("/create_sphere", {"name": name})
    return f"成功: Unityに {name} を作成しました！" if result == "ok" else result

@mcp.tool()
def unity_create_capsule(name: str = "ClaudeCapsule") -> str:
    """UnityのシーンにCapsule（カプセル）を作成します"""
    result = _post("/create_capsule", {"name": name})
    return f"成功: Unityに {name} を作成しました！" if result == "ok" else result

@mcp.tool()
def unity_create_cylinder(name: str = "ClaudeCylinder") -> str:
    """UnityのシーンにCylinder（円柱）を作成します"""
    result = _post("/create_cylinder", {"name": name})
    return f"成功: Unityに {name} を作成しました！" if result == "ok" else result

@mcp.tool()
def unity_create_plane(name: str = "ClaudePlane") -> str:
    """UnityのシーンにPlane（平面）を作成します"""
    result = _post("/create_plane", {"name": name})
    return f"成功: Unityに {name} を作成しました！" if result == "ok" else result

@mcp.tool()
def unity_import_fbx(path: str) -> str:
    """BlenderなどでエクスポートしたFBXファイルをUnityにインポートしてシーンに配置します。pathにはWindowsの絶対パスを指定してください(例: C:/Users/koyon/model.fbx)"""
    result = _post("/import_fbx", {"path": path})
    return f"成功: {path} をインポートしました！" if result == "ok" else result

@mcp.tool()
def unity_write_script(filename: str, code: str) -> str:
    """C#スクリプトをUnityのAssets/Scripts/フォルダに書き込みます。filenameには拡張子(.cs)を含めてください（例: PlayerController.cs）"""
    result = _post("/write_script", {"filename": filename, "code": code})
    return f"成功: Assets/Scripts/{filename} にスクリプトを保存しました！" if result == "ok" else result

@mcp.tool()
def unity_delete_object(name: str) -> str:
    """Unityのシーン内のオブジェクトを名前で削除します"""
    result = _post("/delete_object", {"name": name})
    return f"成功: '{name}' を削除しました！" if result == "ok" else result

@mcp.tool()
def unity_delete_script(filename: str) -> str:
    """Assets/Scripts/ のC#スクリプトを削除します。filenameには拡張子(.cs)を含めてください"""
    result = _post("/delete_script", {"filename": filename})
    return f"成功: '{filename}' を削除しました！" if result == "ok" else result

@mcp.tool()
def unity_clear_scene() -> str:
    """Unityのシーン内の全オブジェクトをクリアします（カメラ・ライトは残します）"""
    result = _post("/clear_scene", {})
    return "成功: シーンをクリアしました！" if result == "ok" else result

if __name__ == "__main__":
    mcp.run()