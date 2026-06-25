import os
from langchain_core.tools import tool
from langchain_community.chat_models import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

# ตั้งค่าตำแหน่ง Directory บน Windows ที่อนุญาตให้ AI หยิบจับไฟล์เท่านั้น
ALLOWED_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "code_sandbox"))

def validate_path(target_path):
    """ตรวจสอบความปลอดภัย ไม่ให้ AI ออกนอกลู่นอกทาง"""
    abs_path = os.path.abspath(os.path.join(ALLOWED_ROOT, target_path))
    if not abs_path.startswith(ALLOWED_ROOT):
        raise PermissionError("❌ Access Denied: ห้ามเข้าถึงไฟล์นอกขอบเขตที่กำหนด!")
    return abs_path

# --- สร้าง Tools (มือเท้าให้ AI เรียกใช้) ---

@tool
def list_directory_files() -> str:
    """ใช้สำหรับดึงรายชื่อไฟล์ทั้งหมดที่อยู่ในโฟลเดอร์โปรเจคปัจจุบัน (code_sandbox)"""
    try:
        files = os.listdir(ALLOWED_ROOT)
        return f"พบไฟล์ในโปรเจคดังนี้: {', '.join(files)}"
    except Exception as e:
        return f"เกิดข้อผิดพลาด: {str(e)}"

@tool
def read_local_file(file_name: str) -> str:
    """ใช้สำหรับเปิดอ่านเนื้อหาในไฟล์โค้ด โดยต้องระบุชื่อไฟล์ให้ถูกต้อง"""
    try:
        safe_path = validate_path(file_name)
        with open(safe_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"ไม่สามารถอ่านไฟล์ได้เนื่องจาก: {str(e)}"

@tool
def write_local_file(file_name: str, content: str) -> str:
    """ใช้สำหรับเขียนโค้ดหรือบันทึกเนื้อหาใหม่ทับลงไปในไฟล์ปลายทาง"""
    try:
        safe_path = validate_path(file_name)
        with open(safe_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"🤖 แก้ไขและบันทึกไฟล์ {file_name} เรียบร้อยแล้ว!"
    except Exception as e:
        return f"ไม่สามารถเขียนไฟล์ได้เนื่องจาก: {str(e)}"

# --- ฟังก์ชันหลักสำหรับรันระบบคิดของ Agent ---

def ask_file_agent(user_instruction: str):
    # เชื่อมต่อไปยัง Ollama ที่เปิดสแตนบายอยู่บน WSL2 (Ubuntu)
    llm = ChatOllama(
        base_url="http://localhost:11434", 
        model="qwen2", 
        temperature=0.1
    )
    
    # ผูกกล่องเครื่องมือ (Tools) เข้ากับโมเดล
    tools = [list_directory_files, read_local_file, write_local_file]
    llm_with_tools = llm.bind_tools(tools)
    
    system_prompt = (
        "คุณคือ AI Agent ที่มีสิทธิ์จัดการไฟล์ในโฟลเดอร์ code_sandbox ผ่านเครื่องมือที่กำหนดให้\n"
        "หากผู้ใช้สั่งให้ตรวจสอบหรือแก้โค้ด คุณต้องใช้เครื่องมือ 'list_directory_files' และ 'read_local_file' เพื่อไปดูโค้ดจริงก่อนเสมอ\n"
        "ห้ามมโนโค้ดขึ้นมาเองเด็ดขาด และกรุณาตอบเป็นภาษาไทย"
    )
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_instruction)
    ]
    
    # ให้โมเดลประมวลผลเลือกว่าจะใช้เครื่องมือชิ้นไหน
    ai_message = llm_with_tools.invoke(messages)
    return ai_message
