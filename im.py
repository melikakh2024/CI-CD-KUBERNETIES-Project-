
import requests
# resp = requests.get('https://httpbin.org/image/jpeg')
# with open("image.jpg", "wb") as f:
#     cont1 = f.write(resp.content)
#     print(cont1)
#     print(resp.content)
print(issubclass(requests.exceptions.JSONDecodeError,Exception))