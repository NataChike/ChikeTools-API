import os
import resend
from fastapi import HTTPException
from dotenv import load_dotenv
from app.models.contact_request import ContactRequest
from app.models.contact_response import ContactResponse

# Resend APIクライアント
load_dotenv()  # .env ファイルを読み込む
resend.api_key = os.getenv("RESEND_API_KEY")

def send_contact_email(request: ContactRequest) -> ContactResponse:
    try:
        resend.Emails.send({
            "from":"contact@chiketools.com",
            "to":"chiketools@gmail.com",
            "subject":f"問い合わせ: {request.subject}",
            "html":f"""
            <p>名前: {request.name}</p>
            <p>メール: {request.email}</p>
            <p>題名: {request.subject}</p>
            <p>内容: {request.message}</p>
            """
        })

        return ContactResponse(
            message="お問い合わせを送信しました"
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"メール送信に失敗しました: {str(e)}"
        )