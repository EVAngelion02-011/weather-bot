import os
import requests
import xml.etree.ElementTree as ET

WEBHOOK = os.environ.get("DISCORD_WEBHOOK")

if not WEBHOOK:
    raise RuntimeError("DISCORD_WEBHOOK не найден. Добавь его в .env или переменные окружения.")

# Координаты Нарвы
LAT = 59.3793
LON = 28.1791

def send_to_discord(text: str):
    payload = {"content": text}
    resp = requests.post(WEBHOOK, json=payload)
    resp.raise_for_status()
    print(f"[INFO] service=weather-bot Sent to Discord: {text}")

def get_nearest_station(lat, lon):
    print("[INFO] Fetching nearest station...")
    url = "https://publicapi.envir.ee/v1/combinedWeatherData/nearestStationByCoordinates"
    resp = requests.get(url, params={"latitude": lat, "longitude": lon})
    resp.raise_for_status()

    root = ET.fromstring(resp.text)
    ns = {"ns": "http://ws.wso2.org/dataservice/nearestStationByCoordinates"}

    station_id = root.find(".//ns:id", ns).text
    station_name = root.find(".//ns:nimi", ns).text

    print(f"[INFO] Nearest station: {station_name} (ID={station_id})")
    return station_id

def get_forecast(lat, lon, station_id):
    print("[INFO] Fetching forecast...")
    url = "https://ilmmicroservice.envir.ee/api/forecasts/mobileLocationForecast"
    resp = requests.get(url, params={
        "latitude": lat,
        "longitude": lon,
        "stationId": station_id
    })
    resp.raise_for_status()
    return resp.json()

def main():
    print("[INFO] service=weather-bot Cron job started")

    station_id = get_nearest_station(LAT, LON)

    forecast = get_forecast(LAT, LON, station_id)

    print("[DEBUG] Forecast raw response:")
    print(forecast)

    # Температура находится здесь:
    temp = forecast["entries"]["entry"][0]["tains"]

    message = f"Погода в Нарве: {temp}°C"

    send_to_discord(message)

    print("[INFO] service=weather-bot Finished successfully")

if __name__ == "__main__":
    main()
