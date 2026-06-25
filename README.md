# Local AI Agent Workspace (FastAPI + LangChain Backend)

โปรเจคนี้คือระบบหลังบ้านจำลองสำหรับโครงสร้าง Autonomous File System Agent
โดยตัวสมองทำงานร่วมกับ Qwen2 บน Ollama (WSL2 Linux) และตัว Script และท่อควบคุม (FastAPI) รันฝั่ง Windows

## 🏗️ โครงสร้างโฟลเดอร์
my-local-agent/
├── app/
│   ├── __init__.py
│   ├── agent_core.py    # โค้ดควบคุม LangChain และการผูก @tool จัดการไฟล์
│   └── main.py          # เซอร์เวอร์ FastAPI รอรับคำสั่ง
└── code_sandbox/        # โฟลเดอร์ที่จำกัดสิทธิ์ (Sandbox) ให้ AI เล่นและแก้ไฟล์ได้อย่างอิสระ
    └── demo.service.ts  # ไฟล์ Angular จำลองสำหรับทดสอบแก้บัก

## 🚀 วิธีการติดตั้งและรันระบบ (ฝั่ง Windows)
1. แตกไฟล์ ZIP นี้ลงในโฟลเดอร์ทำงานที่คุณต้องการ
2. เปิด Command Prompt หรือ PowerShell ในโฟลเดอร์ `my-local-agent`
3. ติดตั้ง Library ที่จำเป็น:
   pip install fastapi uvicorn langchain-core langchain-community pydantic requests
4. สั่งรันเซอร์เวอร์หลังบ้าน:
   python -m uvicorn app.main:app --reload

ตัว API หลังบ้านจะเปิดที่พอร์ต http://127.0.0.1:8000 และพร้อมสำหรับการนำ Next.js UI มาเชื่อมต่อในขั้นตอนถัดไปครับ!
