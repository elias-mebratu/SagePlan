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