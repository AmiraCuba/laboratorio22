import requests
respuesta = requests.get("https://httpbin.org/get")
respuestaJson = respuesta.json()
print(respuestaJson)
print('IP:', respuestaJson['origin'])
print('Headers:', respuestaJson['headers'])
print('args:', respuestaJson['args'])