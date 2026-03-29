import json
from datetime import datetime

with open('file.json','r') as file:
    jsonData = json.load(file)

for course in jsonData:
    print(f'Curso: {course['id']} - {course['title']}')

    for lesson in course['lessons']:
        print(f'    Aula {lesson['id']}: {lesson['title']}')
        print(f'        Media: {lesson['media']}')
        print(f'        Timestamp: {datetime.fromisoformat(lesson['timestamp']).astimezone()}')
        
