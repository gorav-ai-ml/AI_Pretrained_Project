
from google import genai
from config import GEMINI_API_KEY, MODEL_NAME, ASSISTANT_NAME


class AURABrain:

    def __init__(self):
        if not GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY .env file mein nahi mili.")

        self.client = genai.Client(api_key=GEMINI_API_KEY)
        self.model = MODEL_NAME

        self.chat = self.client.chats.create(
            model=self.model,
            config={
                "system_instruction": (
                    f"You are {ASSISTANT_NAME}, a smart and friendly personal AI assistant. "
                    "Reply naturally in Hindi or Hinglish when the user uses Hindi. "
                    "Reply in English when the user uses English. "
                    "Understand previous conversation context and follow-up questions. "
                    "Keep answers clear, useful and concise. "
                    "Do not invent facts when unsure. "
                    "Use saved memory only when relevant. "
                    "Never claim to remember something that is not provided."
                )
            }
        )

    def ask(self, question, memory_context=""):
        try:
            prompt = question

            if memory_context:
                prompt = (
                    "Relevant saved information about the user:\n"
                    + memory_context
                    + "\n\nUser question:\n"
                    + question
                )

            # Streaming response
            response_parts = []

            for chunk in self.chat.send_message_stream(prompt):
                if chunk.text:
                    response_parts.append(chunk.text)

            answer = "".join(response_parts).strip()

            return answer or "Mujhe iska jawab nahi mila."

        except Exception as error:
            return f"Gemini error: {error}"

    def summarize_pdf(self, pdf_text):
        if not pdf_text or not pdf_text.strip():
            return "PDF mein readable text nahi mila."

        prompt = f"""
Tum AURA ho.
Is PDF ka simple Hindi/Hinglish summary banao.
Instructions:
1. Important points bullet points mein do.
2. Main topics include karo.
3. Facts aur numbers accurately rakho.
4. PDF mein nahi di gayi information invent mat karo.

PDF CONTENT:
{pdf_text[:20000]}
"""

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt
            )

            return response.text or "PDF summary generate nahi hui."

        except Exception as error:
            return f"PDF Summary Error: {error}"

    def answer_pdf_question(self, question, context):
        if not context:
            return "Pehle PDF load karni hogi."

        prompt = f"""
Tum AURA ho. User ke PDF se related question ka answer do.

Rules:
- Sirf diye gaye PDF content ke basis par answer do.
- Agar answer PDF mein nahi hai to clearly batao.
- Hindi/Hinglish mein simple answer do.
- Apni taraf se PDF ke facts invent mat karo.

PDF CONTENT:
{context[:20000]}

USER QUESTION:
{question}
"""

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt
            )

            return response.text or "Answer nahi mil paya."

        except Exception as error:
            return f"PDF Question Error: {error}"

    def understand_image(self, image_path, question="Describe this image."):
        try:
            from PIL import Image
            import os

            if not os.path.isfile(image_path):
                return "Image file nahi mili."

            with Image.open(image_path) as image:
                image_data = image.copy()

            prompt = f"""
Tum AURA ho.

User ka image-related question:
{question}

Image ko dhyan se analyse karo.
Hindi/Hinglish mein clear answer do.
Image mein jo clearly visible nahi hai, uske baare mein guess mat karo.
"""

            response = self.client.models.generate_content(
                model=self.model,
                contents=[prompt, image_data]
            )

            return response.text or "Image samajh nahi aayi."

        except Exception as error:
            return f"Image Understanding Error: {error}"

    def summarize_web_results(self, query, results):
        if not results:
            return "Online search se results nahi mile."

        prompt = f"""
Tum AURA ho.

User ka search query:
{query}

Neeche online search se mile results hain:
{results[:10000]}

Inka simple Hindi/Hinglish summary banao.
Important information do.
Search results se bahar ke facts invent mat karo.
Agar sources mein information incomplete hai to batao.
"""

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt
            )

            return response.text or "Search summary nahi ban payi."

        except Exception as error:
            return f"Search Summary Error: {error}"
