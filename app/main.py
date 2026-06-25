from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from app.agent_core import ask_file_agent

app = FastAPI(title="Local AI Agent Backend API")

# เปิดสิทธิ์ CORS ให้หน้าบ้าน Next.js ยิง API เข้ามาหาฝั่ง Python ได้
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ในโปรดักชันให้ระบุเป็นพอร์ตของ Next.js เช่น http://localhost:3000
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CommandRequest(BaseModel):
    command: str

@app.post("/api/agent/command")
def execute_agent_command(request: CommandRequest):
    try:
        # ส่งคำสั่งไปประมวลผลในระบบคิดของ LangChain
        agent_response = ask_file_agent(request.command)
        
        # ตรวจสอบว่าโมเดลอยากเรียกใช้เครื่องมือ (Tool Calling) หรือส่งข้อความแชทปกติ
        if agent_response.tool_calls:
            return {
                "status": "tool_calling",
                "message": "AI ต้องการเรียกใช้เครื่องมือระบบ",
                "tools": agent_response.tool_calls
            }
        
        return {
            "status": "success",
            "response": agent_response.content
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
