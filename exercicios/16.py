import json
from urllib.request import urlopen

url = 'https://api.open-meteo.com/v1/forecast?latitude=-12.97&longitude=-38.50&current=temperature_2m'

with urlopen(url) as resposta:
    texto = resposta.read().decode('utf-8')

dados = json.loads(texto)
print(f'Elevação: {dados["elevation"]}\nHorário de medição: {dados["current"]["time"]}')



# {
#     "latitude": -12.970122,
#     "longitude": -38.45456,
#     "generationtime_ms": 0.061511993408203125,
#     "utc_offset_seconds": 0,
#     "timezone": "GMT",
#     "timezone_abbreviation": "GMT",
#     "elevation": 36.0,
#     "current_units": {
#         "time": "iso8601",
#         "interval": "seconds",
#         "temperature_2m": "\u00b0C"
#     },
#     "current": {
#         "time": "2026-12-29T18:30",
#         "interval": 900,
#         "temperature_2m": 29.7
#     }
# }