def sum_scores_by_course(records):
    result = {}
    for course, score in records:
        if course in result:
            result[course] += score
        else:
            result[course] = score
    return result