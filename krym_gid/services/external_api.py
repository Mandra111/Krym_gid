import requests

WIKI_API_URL = "https://ru.wikipedia.org/w/api.php"
WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"

HEADERS = {
    "User-Agent": "KrymGidStudentProject/1.0 (Educational Flask Web App)"
}

_WIKI_CACHE: dict[str, dict] = {}

WEATHER_CODES = {
    0: "Ясно",
    1: "Преимущественно ясно",
    2: "Переменная облачность",
    3: "Пасмурно",
    45: "Туман",
    48: "Изморозь",
    51: "Лёгкая морось",
    53: "Морось",
    55: "Сильная морось",
    61: "Небольшой дождь",
    63: "Умеренный дождь",
    65: "Сильный дождь",
    71: "Небольшой снег",
    73: "Снег",
    75: "Сильный снегопад",
    80: "Ливневый дождь",
    81: "Сильный ливень",
    95: "Гроза",
}


def fetch_wiki_info(wiki_title: str) -> dict:
    result = {
        "extract": None,
        "image_url": None,
        "page_url": None,
        "api_available": False,
    }

    if not wiki_title:
        return result

    if wiki_title in _WIKI_CACHE:
        return _WIKI_CACHE[wiki_title]

    params = {
        "action": "query",
        "format": "json",
        "titles": wiki_title,
        "prop": "extracts|pageimages|info",
        "exintro": 1,
        "explaintext": 1,
        "piprop": "thumbnail|original",
        "pithumbsize": 960,   
        "pilicense": "any",   
        "inprop": "url",
        "redirects": 1,
    }

    try:
        response = requests.get(
            WIKI_API_URL, params=params, headers=HEADERS, timeout=5
        )
        response.raise_for_status()
        data = response.json()

        pages = data.get("query", {}).get("pages", {})
        for page_id, page_data in pages.items():
            if page_id == "-1":
                break

            thumb_url = page_data.get("thumbnail", {}).get("source")
            orig_url = page_data.get("original", {}).get("source")

            result["extract"] = page_data.get("extract")
            result["image_url"] = thumb_url or orig_url
            result["page_url"] = page_data.get("fullurl")
            result["api_available"] = True

            _WIKI_CACHE[wiki_title] = result
            break

    except requests.RequestException:
        pass

    return result


def fetch_current_weather(latitude: float, longitude: float) -> dict | None:
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": "true",
    }

    try:
        response = requests.get(
            WEATHER_API_URL, params=params, headers=HEADERS, timeout=4
        )
        response.raise_for_status()
        data = response.json()

        current = data.get("current_weather")
        if not current:
            return None

        code = current.get("weathercode", -1)
        return {
            "temperature": current.get("temperature"),
            "windspeed": current.get("windspeed"),
            "description": WEATHER_CODES.get(code, "Обычная погода"),
        }
    except requests.RequestException:
        return None