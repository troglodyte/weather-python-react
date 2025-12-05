import logging
from typing import Any

import httpx
from django.conf import settings

from api.external_api_error import ExternalAPIError

logger = logging.getLogger(__name__)

def _get_client() -> httpx.Client:
    return httpx.Client(
        base_url=settings.EXTERNAL_API['BASE_URL'],
        timeout=settings.EXTERNAL_API['TIMEOUT'],
        headers={
            # "Authorization": f"Bearer {settings.EXTERNAL_API['API_KEY']}",
            "Accept": "application/json",
        }
    )

def fetch_weather(region: str = 'aknorth') -> dict[str, Any]:
    try: 
        with _get_client() as client:
            response = client.get(f"https://aviationweather.gov/api/data/areafcst?region={region}")
            response.raise_for_status()
            data = response.text
            return {"data":data}
    except httpx.TimeoutException as exc:
        logger.warning("External API timeout fetching weather %s: %s", region, exc)
        raise ExternalAPIError("External service timed out") from exc
    except httpx.HTTPStatusError as exc:
        logger.error(
            "External API HTTP error %s fetching weather %s: body=%s",
            exc.response.status_code,
            region,
            exc.response.text,
        )
        raise ExternalAPIError("External service returned an error") from exc
    except httpx.HTTPError as exc:
        logger.error("External API connection error fetching weather %s: %s", region, exc)
        raise ExternalAPIError("External service unavailable") from exc
