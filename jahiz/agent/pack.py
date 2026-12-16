"""Ready-to-Sign Pack and Qualified Opportunity definitions (see term sheet sections 3 and 3A)."""
from dataclasses import dataclass, field, asdict
from typing import Optional


@dataclass
class Pack:
    business_name: Optional[str] = None
    registration_doc: bool = False
    signatory_id_doc: bool = False
    address: Optional[str] = None
    gps_pin: bool = False
    coverage_ok: Optional[bool] = None  # set by Sudani coverage check, never by the agent
    package: Optional[str] = None
    price_confirmed: bool = False
    consent_recorded: bool = False
    install_slot: Optional[str] = None

    def missing(self) -> list[str]:
        m = []
        if not self.business_name: m.append("business_name")
        if not self.registration_doc: m.append("registration_doc")
        if not self.signatory_id_doc: m.append("signatory_id_doc")
        if not self.address or not self.gps_pin: m.append("address_and_gps")
        if self.coverage_ok is not True: m.append("coverage_ok")
        if not self.package or not self.price_confirmed: m.append("package_and_price")
        if not self.consent_recorded: m.append("consent")
        if not self.install_slot: m.append("install_slot")
        return m

    def is_ready(self) -> bool:
        return not self.missing()

    def to_dict(self) -> dict:
        d = asdict(self); d["missing"] = self.missing(); d["ready"] = self.is_ready(); return d


@dataclass
class Opportunity:
    """Cloud / datacenter track: Qualified Opportunity."""
    business_name: Optional[str] = None
    decision_maker: Optional[str] = None
    need: Optional[str] = None
    scale: Optional[str] = None
    timeline: Optional[str] = None
    budget_range: Optional[str] = None
    constraints: Optional[str] = None
    meeting_slot: Optional[str] = None
    architect_followup_agreed: bool = False

    def missing(self) -> list[str]:
        req = ["business_name", "decision_maker", "need", "scale", "timeline",
               "budget_range", "meeting_slot"]
        m = [k for k in req if not getattr(self, k)]
        if not self.architect_followup_agreed: m.append("architect_followup_agreed")
        return m

    def is_ready(self) -> bool:
        return not self.missing()
