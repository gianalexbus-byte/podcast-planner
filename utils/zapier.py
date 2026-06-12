import json
import logging
import requests
from datetime import datetime
from config.settings import ZAPIER_WEBHOOK_URL

logger = logging.getLogger(__name__)

LOG_FILE = "zapier_events.log"


def log_zapier_event(event_type: str, success: bool) -> None:
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps({
            "timestamp": datetime.now().isoformat(),
            "event": event_type,
            "success": success,
        }) + "\n")


def send_to_zapier(event_type: str, data: dict) -> bool:
    if not ZAPIER_WEBHOOK_URL:
        logger.warning("ZAPIER_WEBHOOK_URL не настроен")
        return False

    payload = {
        "event": event_type,
        "timestamp": datetime.now().isoformat(),
        "data": data,
    }

    try:
        response = requests.post(ZAPIER_WEBHOOK_URL, json=payload, timeout=10)
        success = response.status_code in [200, 201]
        if success:
            logger.info(f"Данные отправлены в Zapier: {event_type}")
        else:
            logger.error(f"Ошибка Zapier: {response.status_code} {response.text}")
        log_zapier_event(event_type, success)
        return success
    except Exception as e:
        logger.error(f"Ошибка при отправке в Zapier: {e}")
        log_zapier_event(event_type, False)
        return False


def send_ideas_to_zapier(username: str, topic: str, ideas: str) -> bool:
    return send_to_zapier("step1_ideas", {
        "username": username,
        "podcast_topic": topic,
        "ideas": ideas,
        "step": 1,
    })


def send_content_plan_to_zapier(username: str, topic: str, period: str, plan: str) -> bool:
    return send_to_zapier("step2_content_plan", {
        "username": username,
        "podcast_topic": topic,
        "period": period,
        "content_plan": plan,
        "step": 2,
    })


def send_episode_to_zapier(username: str, topic: str, episode_topic: str, structure: str) -> bool:
    return send_to_zapier("step3_episode", {
        "username": username,
        "podcast_topic": topic,
        "episode_topic": episode_topic,
        "structure": structure,
        "step": 3,
    })


def send_script_to_zapier(username: str, topic: str, episode_topic: str, script: str) -> bool:
    return send_to_zapier("step5_script", {
        "username": username,
        "podcast_topic": topic,
        "episode_topic": episode_topic,
        "script": script,
        "step": 5,
    })
