from google import genai
from django.conf import settings


client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)


def generate_progress_report(behavior):
    """
    Generates an AI report for a Behavior object.

    This function is called automatically from Behavior.save()
    and also from the behavior report page.
    """

    return generate_ai_analysis(behavior.student)


def generate_ai_analysis(student):
    """
    Generates a complete AI analysis for a student based on
    all recorded behavior observations.
    """

    # Import here to avoid circular imports
    from .models import Behavior

    records = Behavior.objects.filter(student=student)

    if not records.exists():
        return (
            "Tahlil qilish uchun ushbu bola bo'yicha "
            "xulq-atvor ma'lumotlari mavjud emas."
        )

    count = records.count()

    communication = round(
        sum(r.communication for r in records) / count,
        2,
    )

    confidence = round(
        sum(r.confidence for r in records) / count,
        2,
    )

    creativity = round(
        sum(r.creativity for r in records) / count,
        2,
    )

    teamwork = round(
        sum(r.teamwork for r in records) / count,
        2,
    )

    leadership = round(
        sum(r.leadership for r in records) / count,
        2,
    )

    emotional = round(
        sum(r.emotional_control for r in records) / count,
        2,
    )

    problem = round(
        sum(r.problem_solving for r in records) / count,
        2,
    )

    notes = "\n".join(
        r.teacher_notes
        for r in records
        if r.teacher_notes
    )

    prompt = f"""
Siz tajribali maktabgacha ta'lim psixologi, bolalar rivojlanishi bo'yicha mutaxassis
va kasbiy yo'naltirish bo'yicha maslahatchisiz.

Quyidagi ma'lumotlarga asoslanib bolaning rivojlanishini professional tarzda tahlil qiling.

=========================
BOLA MA'LUMOTLARI
=========================

Ismi:
{student.first_name} {student.last_name}

=========================
O'RTACHA KO'RSATKICHLAR (1-5)
=========================

Muloqot: {communication}/5
O'ziga ishonch: {confidence}/5
Ijodkorlik: {creativity}/5
Jamoada ishlash: {teamwork}/5
Yetakchilik: {leadership}/5
Hissiyotlarni boshqarish: {emotional}/5
Muammoni hal qilish: {problem}/5

=========================
O'QITUVCHI KUZATUVLARI
=========================

{notes if notes else "Qo'shimcha izohlar mavjud emas."}

=========================
TOPSHIRIQ
=========================

Quyidagi bo'limlar bo'yicha batafsil hisobot yozing.

# 1. Umumiy rivojlanish

Bolaning umumiy rivojlanish darajasini baholang.

# 2. Kuchli tomonlari

Bolaning yaxshi rivojlangan qobiliyatlarini izohlang.

# 3. Rivojlantirish kerak bo'lgan yo'nalishlar

Yaxshilash kerak bo'lgan ko'nikmalarni tushuntiring.

# 4. O'qituvchilar uchun tavsiyalar

Kamida 5 ta amaliy tavsiya yozing.

# 5. Ota-onalar uchun tavsiyalar

Kamida 5 ta amaliy tavsiya yozing.

# 6. Tavsiya etiladigan to'garaklar

Bolaning rivojlanishiga mos kamida 5 ta to'garak tavsiya qiling.

Har biri uchun quyidagilarni yozing:

- To'garak nomi
- Nima uchun tavsiya etiladi

# 7. Ehtimoliy kelajak kasbiy yo'nalishlari

MUHIM:

Kelajakdagi kasbni aniq bashorat qilmang.

Faqat bolaning hozirgi qobiliyatlari va rivojlanishiga asoslanib
3-5 ta ehtimoliy kasbiy yo'nalishni tavsiya qiling.

Har biri uchun yozing:

- Kasb yoki soha
- Nima uchun mos
- Qaysi qobiliyatlariga asoslangan

Hisobot oxirida albatta quyidagi eslatmani yozing:

"Ushbu tavsiyalar bolaning hozirgi rivojlanish ko'rsatkichlariga asoslangan bo'lib, kelajakdagi kasbni aniq bashorat qilmaydi."

# 8. Yakuniy xulosa

Ota-onalar va o'qituvchilar uchun ruhlantiruvchi xulosa yozing.

Javob faqat o'zbek tilida bo'lsin.

Professional, samimiy va tushunarli uslubda yozing.

Markdown (#) sarlavhalaridan foydalaning.
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
        )

        return response.text

    except Exception as e:
        return (
            "Sun'iy intellekt tahlilini yaratishda xatolik yuz berdi.\n\n"
            f"Xatolik: {str(e)}"
        )