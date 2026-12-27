import json
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

QUESTIONS_BY_CATEGORY: Dict[str, List[str]] = {
    "Démarrage / alimentation": [
        "L'ordinateur ne s'allume absolument pas ?",
        "L'ordinateur s'allume mais ne démarre pas Windows ?",
    ],
    "Affichage": [
        "L'écran reste noir alors que l'ordinateur semble allumé ?",
        "L'écran affiche des lignes, des couleurs anormales ou clignote ?",
    ],
    "Lenteur": [
        "L'ordinateur est lent même avec peu de programmes ouverts ?",
        "La lenteur apparaît surtout lorsque plusieurs applications sont ouvertes ?",
    ],
    "Surchauffe": [
        "L'ordinateur devient très chaud ou son ventilateur tourne fortement ?",
        "L'ordinateur s'éteint ou ralentit lorsqu'il chauffe ?",
    ],
    "Réseau": [
        "Le Wi-Fi est visible mais Internet ne fonctionne pas ?",
        "La connexion se coupe fréquemment ou est très instable ?",
    ],
}

FALLBACK_RESULT: Dict[str, str] = {
    "titre": "Diagnostic indéterminé",
    "cause": "Aucune règle ne correspond exactement aux faits fournis.",
    "solution": "Vérifiez les réponses ou complétez la base de règles.",
}


def load_rules(path: Path = Path(__file__).with_name("rules.json")) -> List[dict]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)["rules"]


def forward_chaining(
    facts: Set[str], rules: List[dict]
) -> Tuple[Set[str], List[str], Optional[Dict[str, str]]]:
    working_facts = set(facts)
    fired_ids: List[str] = []
    matched_result: Optional[Dict[str, str]] = None
    changed = True

    while changed:
        changed = False
        for rule in rules:
            rid = rule["id"]
            if rid in fired_ids:
                continue
            if set(rule["if"]).issubset(working_facts):
                new_facts = [fact for fact in rule["then"] if fact not in working_facts]
                working_facts.update(new_facts)
                fired_ids.append(rid)
                matched_result = rule.get("result", matched_result)
                if new_facts:
                    changed = True
    return working_facts, fired_ids, matched_result


def get_categories() -> List[str]:
    return list(QUESTIONS_BY_CATEGORY.keys())


def get_questions(category: str) -> List[str]:
    return QUESTIONS_BY_CATEGORY[category]


def diagnose_with_trace(
    category: str, answers: List[bool]
) -> Tuple[Dict[str, str], List[str], Set[str]]:
    bool_to_token = {True: "true", False: "false"}
    facts = {
        f"cat={category}",
        f"q1={bool_to_token[bool(answers[0])]}",
        f"q2={bool_to_token[bool(answers[1])]}",
    }
    rules = load_rules()
    final_facts, trace, result = forward_chaining(facts, rules)
    return result or FALLBACK_RESULT, trace, final_facts


def diagnose(category: str, answers: List[bool]) -> Dict[str, str]:
    result, _, _ = diagnose_with_trace(category, answers)
    return result