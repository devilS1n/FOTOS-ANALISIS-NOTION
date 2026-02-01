import requests, base64, json, time, os
from dotenv import load_dotenv

# Cargar credenciales desde .env
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))
IMGUR_CLIENT_ID = os.getenv('IMGUR_CLIENT_ID')

headers = {'Authorization': f'Client-ID {IMGUR_CLIENT_ID}'}
folder = os.path.join(os.path.dirname(__file__), '..', 'FOTOS ANALISIS')
output_file = os.path.join(os.path.dirname(__file__), 'image_urls.json')

urls = {}

# Check if we have a partial upload
if os.path.exists(output_file):
    with open(output_file, 'r') as f:
        urls = json.load(f)
    print(f"Resuming from {len(urls)} already uploaded")

for i in range(1, 54):
    key = str(i)
    if key in urls:
        print(f"{i}.jpg already uploaded -> {urls[key]}")
        continue

    filepath = os.path.join(folder, f'{i}.jpg')
    with open(filepath, 'rb') as f:
        img_data = base64.b64encode(f.read()).decode('utf-8')

    for attempt in range(3):
        try:
            r = requests.post('https://api.imgur.com/3/image',
                            data={'image': img_data, 'type': 'base64'},
                            headers=headers,
                            timeout=60)
            if r.status_code == 200:
                url = r.json()['data']['link']
                urls[key] = url
                print(f"{i}.jpg -> {url}")
                # Save progress
                with open(output_file, 'w') as f:
                    json.dump(urls, f)
                break
            elif r.status_code == 429:
                print(f"{i}.jpg rate limited, waiting 30s...")
                time.sleep(30)
            else:
                print(f"{i}.jpg FAILED attempt {attempt+1}: {r.status_code}")
                time.sleep(5)
        except Exception as e:
            print(f"{i}.jpg ERROR attempt {attempt+1}: {e}")
            time.sleep(5)

    time.sleep(2)

print(f"\nTotal uploaded: {len(urls)}/53")
