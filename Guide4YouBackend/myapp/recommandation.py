def recommend_career(skills, education):
    recommendations = []

    if 'programming' in skills:
        recommendations.append('Software Developer')
    if 'data' in skills:
        recommendations.append('Data Analyst')
    if 'design' in skills:
        recommendations.append('UI/UX Designer')
    if 'management' in skills:
        recommendations.append('Project Manager')

    if education == 'phd':
        recommendations.append('Research Scientist')

    return recommendations
