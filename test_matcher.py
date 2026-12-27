from checker.resume_matcher import calculate_match

resume = "Python Django HTML CSS SQL"

job = "Python Django REST API SQL PostgreSQL"

result = calculate_match(resume, job)

print(result)