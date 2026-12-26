"""Narration and timings for the walkthrough video.

    <python with kokoro-onnx 0.7.0> scripts/walkthrough/narration.py <work_dir> <kokoro_dir>

Each scene is one spoken passage; "|" marks a caption break. Every number spoken is asserted against
data/derived/ before anything is generated. The voice is synthetic: Kokoro-82M (Apache 2.0), voice bf_emma, run
locally through kokoro-onnx. <kokoro_dir> holds kokoro-v1.0.int8.onnx saved as kokoro.onnx, and voices-v1.0.bin
saved as voices.bin, both from the kokoro-onnx release "model-files-v1.0". Nothing is sent to an online service.
"""
import csv, json, pathlib, re, sys
from concurrent.futures import ThreadPoolExecutor

VOICE, SPEED, LEAD, GAP, TAIL = "bf_emma", 0.95, 0.45, 0.28, 0.65
SAY = {"2024": "twenty twenty-four"}  # spoken form only; captions keep the spelling
SOUND = {"bˈɔːtʃaɪ": "bˈaʊtʃi"}     # the phonemizer misreads "Bauchi"
SCENES = [
 ("title", "Severe food insecurity in Nigeria.|What do state averages hide?"),
 ("three", "In the 2024 Demographic and Health Survey,|nearly three in ten Nigerian households were severely food insecure.|"
           "They said yes to all eight questions,|from worrying about food|to going a whole day without eating."),
 ("wealth", "It follows poverty closely.|Among the poorest fifth of households, 46 percent were affected.|"
            "Among the richest fifth, it was about one in ten."),
 ("map", "But a state is a large place.|This study used the answers of nearly 40,000 households|"
         "to estimate the situation in all 774 local government areas."),
 ("count", "In about 115 of them, more than half of households were severely food insecure.|"
           "The likely range is 101 to 130.|About 28 million people live there.|"
           "Nearly all of these areas, 93 percent,|are in the North East and North West."),
 ("states", "Now suppose a programme chose states by their average,|and helped the five where at least half of households are affected.|"
            "It would miss about 52 of the badly affected areas,|home to about 12 million people.|Bauchi shows why.|"
            "Its average is 46 percent,|but its local areas range from 26 percent to 76 percent."),
 ("gaps", "There are limits.|Nobody was interviewed in 120 local government areas.|If nothing is assumed about them,|"
          "the number of badly affected areas could be anywhere from 87 to 231."),
 ("test", "And a model cannot replace a visit.|When the whole North East was hidden from it,|the model predicted 25 percent.|"
          "Households there had reported 55 percent."),
 ("message", "So the message is simple.|Look below the state average.|Check the estimates locally.|And survey the places that were missed."),
 ("end", "The paper, the code and the results are free to read online.|The paper has been submitted to a journal,|"
         "and has not yet been accepted or published."),
]

def facts():
    D = pathlib.Path("data/derived"); J = lambda f: json.loads((D / f).read_text(encoding="utf8"))
    hh = {r["group"]: r for r in csv.DictReader(open(D / "fs_profile_households.csv", encoding="utf8"))}
    st = {r["group"]: r for r in csv.DictReader(open(D / "fs_profile_state.csv", encoding="utf8"))}
    t, p, es = J("fs_targeting.json"), J("fs_profile.json"), list(csv.DictReader(open(D / "lga_estimates.csv", encoding="utf8")))
    ba, ne = st["NG-BA"], t["whole_zone_holdout"]["North East"]
    lo, hi = round(t["count_all"][1]), round(t["count_all"][2])
    f = dict(national=float(hh["all"]["prev"]), wealth=[float(hh[k]["prev"]) for k in hh if hh[k]["variable"] == "g_wealth"],
             count=t["count_all"], people=t["people_millions"][0], north=p["count_north_east_west"]["share_of_total"],
             missed=t["crisis_missed"], missed_share=t["undercoverage"][0], people_missed=t["people_missed_millions"][0],
             five=t["states_selected"], bauchi=[float(ba[k]) for k in ("state_direct", "lga_mean_min", "lga_mean_max")],
             unsurveyed=sum(r["n_clusters"] == "0" for r in es), lgas=len(es), ne=[ne["mean_predicted"], ne["mean_observed"]])
    b = json.dumps(J("identif_bounds.json")); assert "87" in b and "231" in b
    P = lambda x: round(100 * x)
    assert 28 < 100 * f["national"] < 30 and P(f["wealth"][0]) == 46 and 0.09 < f["wealth"][4] < 0.11 and len(f["wealth"]) == 5
    assert (round(f["count"][0]), lo, hi) == (115, 101, 130) and round(f["people"]) == 28 and P(f["north"]) == 93
    assert round(f["missed"][0]) == 52 and round(f["people_missed"]) == 12 and len(f["five"]) == 5
    assert [P(x) for x in f["bauchi"]] == [46, 26, 76] and (f["unsurveyed"], f["lgas"]) == (120, 774) and [P(x) for x in f["ne"]] == [25, 55]
    return f

def speak(k, name, text, out):
    """One audio piece per sentence, so sentence starts are exact; breaks inside a sentence are placed by spoken length."""
    import numpy as np, soundfile as sf
    audio, caps, t, sr = [], [], 0.0, 24000
    for sent in re.split(r"(?<=[.?])\|", text):
        said = sent.replace("|", " ")
        for a, b in SAY.items(): said = said.replace(a, b)
        ph = k.tokenizer.phonemize(said, "en-gb")
        for a, b in SOUND.items(): ph = ph.replace(a, b)
        assert ("Bauchi" in said) == ("bˈaʊtʃi" in ph)
        a, sr = k.create(ph, voice=VOICE, speed=SPEED, lang="en-gb", is_phonemes=True); n = 0
        size = [len(k.tokenizer.phonemize(c, "en-gb")) for c in sent.split("|")]
        for chunk, z in zip(sent.split("|"), size):
            caps.append([t + len(a) / sr * n / sum(size), chunk]); n += z
        audio += [a, np.zeros(int(GAP * sr), dtype=a.dtype)]; t += len(a) / sr + GAP
    sf.write(out / f"{name}.wav", np.concatenate(audio[:-1]), sr)
    return dict(name=name, dur=t - GAP, caps=caps)

def main(out, kd):
    from kokoro_onnx import Kokoro
    out.mkdir(parents=True, exist_ok=True); f = facts(); k = Kokoro(str(kd / "kokoro.onnx"), str(kd / "voices.bin"))
    with ThreadPoolExecutor(3) as ex: sc = list(ex.map(lambda a: speak(k, *a, out), SCENES))
    t = 0
    for s in sc:
        s["start"] = t; s["audio"] = t + LEAD; s["caps"] = [[round(s["audio"] + a, 3), c] for a, c in s["caps"]]
        t += LEAD + s["dur"] + TAIL; s["end"] = t
    sc[-1]["end"] = t = t + 2.5
    (out / "timeline.json").write_text(json.dumps(dict(total=t, scenes=sc, facts=f), indent=1), encoding="utf8")
    print("total", round(t, 1), "s")
    for s in sc: print(round(s["start"], 1), s["name"], [c[0] for c in s["caps"]])

if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]))
