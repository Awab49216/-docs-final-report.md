"""Deterministic WhatsApp qualification state machine (Sudanese Arabic).

An LLM sits ON TOP of this (to understand free text and rephrase), but the rules here
decide consent, opt-out, human handoff and what counts as complete. Nothing the LLM says
can mark a pack ready or confirm coverage/price.
"""
import re
from dataclasses import dataclass, field
from .pack import Pack, Opportunity

OPT_OUT = re.compile(r"(^|\s)(وقف|ايقاف|إيقاف|الغاء|إلغاء|stop|unsubscribe)(\s|$)", re.I)
HUMAN = re.compile(r"(موظف|شخص حقيقي|اكلم|أكلم|human|operator)", re.I)
YES = re.compile(r"^\s*(نعم|ايوه|أيوه|ايوا|أيوا|اي|تمام|ماشي|yes|ok|y)\b", re.I)
NO = re.compile(r"^\s*(لا|لأ|no|n)\b", re.I)

PRODUCT_KEYWORDS = [
    ("cloud_dc", r"(سحاب|كلاود|داتا ?سنتر|استضاف|سيرفر|cloud|datacenter|data center|hosting|colocation)"),
    ("ftth", r"(فايبر|ألياف|الياف|ftth|fiber|fibre)"),
    ("fttw", r"(fttw|لاسلك|wireless|وايرلس)"),
    ("mobile", r"(خطوط|شرائح|شريحة|موبايل|جوال|sim|خط)"),
]

MSG = {
    "greet": "أهلاً بيك 👋 أنا مساعد آلي (ذكاء اصطناعي){partner}. بساعدك تعرف أنسب خدمة لشركتك وأجهز ليك الطلب. ممكن أسألك كم سؤال سريع؟\n(رد بـ «نعم» للمتابعة. في أي وقت اكتب «وقف» لإيقاف الرسائل أو «موظف» عشان تتكلم مع شخص.)",
    "product": "تمام. تدور على شنو؟\n1) إنترنت فايبر\n2) إنترنت لاسلكي (FTTW)\n3) خطوط موبايل للشركة\n4) سحابة / داتا سنتر / استضافة",
    "name": "شنو اسم الشركة أو النشاط؟",
    "city": "في أي مدينة وأي حي موقعكم؟ (ولو تقدر ابعت الموقع من الواتساب 📍)",
    "current": "هسي عندكم إنترنت؟ من أي مزود، وشنو أكتر مشكلة بتواجهكم فيهو؟",
    "team": "تقريباً كم موظف أو جهاز بيستخدموا الإنترنت؟",
    "decider": "إنت صاحب القرار في الاشتراك؟ لو لا، قول لي منو وأنا أكمل معاه.",
    "package": "دي الباقات المتاحة هسي:\n{packages}\nأي رقم بيناسبكم؟",
    "reg_doc": "عشان نجهز الطلب، ابعت لي صورة واضحة من السجل التجاري (أو إثبات النشاط).",
    "id_doc": "وكمان صورة من هوية الشخص المخوّل بالتوقيع.",
    "consent": "للتأكيد: الباقة {pkg}، والسعر {price}. موافقين إننا نرسل الطلب لشركة سوداني ويتواصلوا معاكم للمعاينة؟ (نعم / لا)",
    "slot": "متين يناسبكم موعد المعاينة؟ (اليوم والوقت)",
    "done": "تمام، سجلت كل التفاصيل ✅ طلبكم راح لفريق سوداني وبيتواصلوا معاكم لتأكيد الموعد. شكراً ليك!",
    "handoff": "تمام، بحوّلك لزميل من الفريق هسي. أي حاجة قلتها محفوظة ومافي داعي تعيدها.",
    "optout": "تمام، وقفت الرسائل. لو احتجت أي حاجة في المستقبل اكتب لينا. شكراً ليك.",
    "invalid_num": "ما فهمت الاختيار، اكتب رقم الباقة بس من القائمة.",
    "cloud_need": "حاجتكم شنو بالضبط؟ (استضافة تطبيق، نسخ احتياطي، كولوكيشن لسيرفرات، تعافي من الكوارث...)",
    "cloud_scale": "الحجم التقريبي؟ (عدد السيرفرات أو حجم التخزين أو عدد المستخدمين)",
    "cloud_time": "متين دايرين تبدأوا؟",
    "cloud_budget": "في ميزانية تقريبية شهرياً أو سنوياً؟ (التقريب كافي)",
    "cloud_constraints": "في شروط خاصة؟ (مثلاً البيانات لازم تبقى داخل السودان، أو ربط مع نظام حالي)",
    "cloud_slot": "نرتب اجتماع قصير مع مهندس حلول من الفريق. متين يناسبكم؟",
    "cloud_done": "تمام ✅ سجلت طلبكم وبيتواصل معاكم مهندس حلول لتأكيد الموعد. شكراً ليك!",
}


@dataclass
class Conv:
    step: str = "consent"
    product: str | None = None
    pack: Pack = field(default_factory=Pack)
    opp: Opportunity = field(default_factory=Opportunity)
    slots: dict = field(default_factory=dict)
    state: str = "active"      # active | opted_out | human | done
    events: list = field(default_factory=list)


def detect_product(text: str) -> str | None:
    for name, pat in PRODUCT_KEYWORDS:
        if re.search(pat, text, re.I):
            return name
    m = re.match(r"^\s*([1-4])\s*$", text)
    return {"1": "ftth", "2": "fttw", "3": "mobile", "4": "cloud_dc"}.get(m.group(1)) if m else None


def start(partner_line: str = "") -> tuple[Conv, str]:
    return Conv(), MSG["greet"].format(partner=partner_line)


def handle(c: Conv, text: str, *, packages: list[dict], media: set[str] | None = None) -> str:
    """Process one inbound customer message. `media` may contain 'registration', 'id', 'location'."""
    media = media or set()
    if c.state != "active":
        return ""
    if OPT_OUT.search(text):
        c.state = "opted_out"; c.events.append("opt_out"); return MSG["optout"]
    if HUMAN.search(text):
        c.state = "human"; c.events.append("human_handoff"); return MSG["handoff"]

    if c.step == "consent":
        if YES.match(text):
            c.pack.consent_recorded = False  # product consent comes later; this is chat consent
            c.slots["chat_consent"] = True
            c.step = "product"; return MSG["product"]
        if NO.match(text):
            c.state = "opted_out"; c.events.append("declined_chat"); return MSG["optout"]
        return MSG["greet"].format(partner="")
    if c.step == "product":
        p = detect_product(text)
        if not p: return MSG["product"]
        c.product = p; c.step = "name"; return MSG["name"]
    if c.step == "name":
        c.pack.business_name = c.opp.business_name = text.strip()
        c.step = "need" if c.product == "cloud_dc" else "city"
        return MSG["cloud_need"] if c.product == "cloud_dc" else MSG["city"]

    # --- cloud/datacenter track
    if c.product == "cloud_dc":
        flow = [("need", "need", "cloud_scale"), ("scale", "scale", "cloud_time"),
                ("time", "timeline", "cloud_budget"), ("budget", "budget_range", "cloud_constraints"),
                ("constraints", "constraints", "decider"), ("decider", "decision_maker", "cloud_slot"),
                ("slot", "meeting_slot", None)]
        for step, attr, nxt in flow:
            if c.step == step:
                setattr(c.opp, attr, text.strip())
                if nxt is None:
                    c.opp.architect_followup_agreed = True
                    c.step = "done"; c.state = "done"; c.events.append("opportunity_ready")
                    return MSG["cloud_done"]
                c.step = {"cloud_scale": "scale", "cloud_time": "time", "cloud_budget": "budget",
                          "cloud_constraints": "constraints", "decider": "decider",
                          "cloud_slot": "slot"}[nxt]
                return MSG[nxt]

    # --- ready-to-sign track (ftth / fttw / mobile)
    if c.step == "city":
        c.pack.address = text.strip(); c.pack.gps_pin = "location" in media
        c.slots["city_given"] = True
        c.step = "current"; return MSG["current"]
    if c.step == "current":
        c.slots["current"] = text.strip(); c.step = "team"; return MSG["team"]
    if c.step == "team":
        m = re.search(r"\d+", text)
        c.slots["team_size"] = int(m.group()) if m else 0
        c.step = "decider"; return MSG["decider"]
    if c.step == "decider":
        c.slots["decider"] = text.strip()
        c.step = "package"
        listing = "\n".join(f"{i+1}) {p['name']} - {p['price']}" for i, p in enumerate(packages))
        return MSG["package"].format(packages=listing)
    if c.step == "package":
        m = re.match(r"^\s*(\d+)\s*$", text)
        if not m or not (1 <= int(m.group(1)) <= len(packages)):
            return MSG["invalid_num"]
        p = packages[int(m.group(1)) - 1]
        c.pack.package = p["name"]; c.slots["price"] = p["price"]
        c.step = "reg_doc"; return MSG["reg_doc"]
    if c.step == "reg_doc":
        if "registration" not in media: return MSG["reg_doc"]
        c.pack.registration_doc = True; c.step = "id_doc"; return MSG["id_doc"]
    if c.step == "id_doc":
        if "id" not in media: return MSG["id_doc"]
        c.pack.signatory_id_doc = True; c.step = "consent_price"
        return MSG["consent"].format(pkg=c.pack.package, price=c.slots["price"])
    if c.step == "consent_price":
        if YES.match(text):
            c.pack.price_confirmed = c.pack.consent_recorded = True
            c.step = "slot"; return MSG["slot"]
        if NO.match(text):
            c.state = "human"; c.events.append("price_declined_handoff"); return MSG["handoff"]
        return MSG["consent"].format(pkg=c.pack.package, price=c.slots["price"])
    if c.step == "slot":
        c.pack.install_slot = text.strip()
        c.events.append("pack_submitted_for_coverage_check")
        # coverage_ok is set later by Sudani's coverage check; pack is NOT ready until then.
        c.state = "done"; c.step = "done"
        return MSG["done"]
    return ""
