def evaluate_prerequisites(prerequisites, completed_courses):
    if isinstance(prerequisites, str):
        return prerequisites in completed_courses

    operator = prerequisites["operator"]
    requirements = prerequisites["requirements"]

    results = []

    for requirement in requirements:
        result = evaluate_prerequisites(requirement, completed_courses)
        results.append(result)

    if operator == "AND":
        return all(results)
    elif operator == "OR":
        return any(results)

    raise ValueError(f"Unknown operator: {operator}")
def get_missing_prerequisites(prerequisites,completed_courses):
    result = []
    for pathway in prerequisites:
        missing = set(pathway) - completed_courses
        result.append(missing)
    return result

def recommend_pathway(missing_pathway):
    return min(missing_pathway,key = len, default= None)

def explain_prerequisites(prerequisites, completed_courses):
    missing = get_missing_prerequisites(prerequisites,completed_courses)
    recommended = recommend_pathway(missing)
    if not recommended:
        eligible = True
    else:
        eligible = False

    return {
    "eligible": eligible,
    "missing_pathways": missing,
    "recommended_pathway": recommended
}