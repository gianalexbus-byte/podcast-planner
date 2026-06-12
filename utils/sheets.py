import json
import os
from datetime import datetime
from typing import Optional

import gspread
import streamlit as st
from google.oauth2.service_account import Credentials
from config.settings import GOOGLE_SHEETS_CREDENTIALS_JSON, GOOGLE_SPREADSHEET_ID

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

SHEET_GENERATIONS = "generations"
SHEET_CONTENT_PLANS = "content_plans"


@st.cache_resource
def get_sheets_client() -> Optional[gspread.Client]:
    if not GOOGLE_SHEETS_CREDENTIALS_JSON or not os.path.exists(GOOGLE_SHEETS_CREDENTIALS_JSON):
        return None
    try:
        creds = Credentials.from_service_account_file(GOOGLE_SHEETS_CREDENTIALS_JSON, scopes=SCOPES)
        return gspread.authorize(creds)
    except Exception:
        return None


def get_spreadsheet() -> Optional[gspread.Spreadsheet]:
    client = get_sheets_client()
    if not client or not GOOGLE_SPREADSHEET_ID:
        return None
    try:
        return client.open_by_key(GOOGLE_SPREADSHEET_ID)
    except Exception:
        return None


def _ensure_sheet(spreadsheet: gspread.Spreadsheet, name: str, headers: list) -> gspread.Worksheet:
    try:
        ws = spreadsheet.worksheet(name)
    except gspread.WorksheetNotFound:
        ws = spreadsheet.add_worksheet(title=name, rows=1000, cols=len(headers))
        ws.append_row(headers)
    return ws


def save_generation(username: str, step: str, podcast_topic: str, result: str) -> bool:
    spreadsheet = get_spreadsheet()
    if not spreadsheet:
        return False
    try:
        ws = _ensure_sheet(
            spreadsheet,
            SHEET_GENERATIONS,
            ["username", "timestamp", "step", "podcast_topic", "result"],
        )
        ws.append_row([
            username,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            step,
            podcast_topic,
            result[:50000],
        ])
        return True
    except Exception:
        return False


def get_user_history(username: str) -> list[dict]:
    spreadsheet = get_spreadsheet()
    if not spreadsheet:
        return []
    try:
        ws = _ensure_sheet(
            spreadsheet,
            SHEET_GENERATIONS,
            ["username", "timestamp", "step", "podcast_topic", "result"],
        )
        records = ws.get_all_records()
        return [r for r in records if r.get("username") == username]
    except Exception:
        return []


def clear_user_history(username: str) -> bool:
    spreadsheet = get_spreadsheet()
    if not spreadsheet:
        return False
    try:
        ws = spreadsheet.worksheet(SHEET_GENERATIONS)
        all_values = ws.get_all_values()
        if not all_values:
            return True
        headers = all_values[0]
        rows_to_keep = [headers] + [
            row for row in all_values[1:]
            if row and row[0] != username
        ]
        ws.clear()
        if rows_to_keep:
            ws.update(rows_to_keep)
        return True
    except Exception:
        return False


def save_content_plan(username: str, podcast_topic: str, period: str, plan: str) -> bool:
    spreadsheet = get_spreadsheet()
    if not spreadsheet:
        return False
    try:
        ws = _ensure_sheet(
            spreadsheet,
            SHEET_CONTENT_PLANS,
            ["username", "timestamp", "podcast_topic", "period", "plan"],
        )
        ws.append_row([
            username,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            podcast_topic,
            period,
            plan[:50000],
        ])
        return True
    except Exception:
        return False
