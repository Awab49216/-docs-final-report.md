import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from agent.pack import Pack, Opportunity
from agent.qualifier import start, handle, detect_product
from agent.scoring import score_lead, tier

PKGS = [{"name": "A", "price": "X"}, {"name": "B", "price": "Y"}]


def run(msgs):
    c, _ = start()
    out = []
    for t, media in msgs:
        out.append(handle(c, t, packages=PKGS, media=media))
    return c, out


def test_pack_not_ready_until_coverage_set_by_sudani():
    p = Pack(business_name="n", registration_doc=True, signatory_id_doc=True, address="a",
             gps_pin=True, package="A", price_confirmed=True, consent_recorded=True, install_slot="Sun")
    assert not p.is_ready() and p.missing() == ["coverage_ok"]
    p.coverage_ok = True
    assert p.is_ready()


def test_happy_path_ftth():
    c, _ = run([("نعم", set()), ("فايبر", set()), ("شركة النيل", set()), ("الخرطوم - الرياض", {"location"}),
                ("عندنا مزود بس بيقطع", set()), ("20", set()), ("أنا", set()), ("1", set()),
                ("", {"registration"}), ("", {"id"}), ("نعم", set()), ("الأحد الصباح", set())])
    assert c.state == "done" and c.pack.consent_recorded and c.pack.gps_pin
    assert "pack_submitted_for_coverage_check" in c.events
    assert not c.pack.is_ready()  # still needs coverage_ok


def test_opt_out_stops_everything():
    c, out = run([("نعم", set()), ("وقف", set()), ("فايبر", set())])
    assert c.state == "opted_out" and out[-1] == ""


def test_human_handoff_any_time():
    c, _ = run([("نعم", set()), ("فايبر", set()), ("موظف", set())])
    assert c.state == "human" and "human_handoff" in c.events


def test_bad_package_number_reprompts():
    c, out = run([("نعم", set()), ("2", set()), ("ن", set()), ("حي", set()), ("x", set()), ("5", set()),
                  ("أنا", set()), ("9", set())])
    assert c.step == "package" and "ما فهمت" in out[-1]


def test_docs_required_before_progress():
    c, _ = run([("نعم", set()), ("فايبر", set()), ("ن", set()), ("حي", set()), ("x", set()), ("5", set()),
                ("أنا", set()), ("1", set()), ("هذا نص بدون صورة", set())])
    assert c.step == "reg_doc"


def test_price_decline_goes_to_human():
    c, _ = run([("نعم", set()), ("فايبر", set()), ("ن", set()), ("حي", set()), ("x", set()), ("5", set()),
                ("أنا", set()), ("1", set()), ("", {"registration"}), ("", {"id"}), ("لا", set())])
    assert c.state == "human"


def test_cloud_track_makes_opportunity():
    c, _ = run([("نعم", set()), ("سحابة", set()), ("بنك س", set()), ("نسخ احتياطي", set()),
                ("5 سيرفر", set()), ("شهرين", set()), ("5000 دولار", set()), ("داخل السودان", set()),
                ("المدير", set()), ("الاثنين", set())])
    assert c.state == "done" and c.opp.is_ready() and "opportunity_ready" in c.events


def test_product_detection():
    assert detect_product("دايرين فايبر") == "ftth"
    assert detect_product("وايرلس") == "fttw"
    assert detect_product("3") == "mobile"
    assert detect_product("داتا سنتر") == "cloud_dc"
    assert detect_product("مرحبا") is None


def test_scoring_tiers():
    s = score_lead(has_business=True, city_covered=True, is_decision_maker=True,
                   has_pain=True, team_size=20, replied_within_hour=True)
    assert s >= 70 and tier(s) == "A"
    assert tier(score_lead(has_business=False, city_covered=False, is_decision_maker=False,
                           has_pain=False, team_size=0, replied_within_hour=False)) == "C"


def test_manager_word_is_not_a_handoff_request():
    from agent.qualifier import HUMAN
    assert not HUMAN.search("المدير")
    assert HUMAN.search("عايز اكلم موظف")
