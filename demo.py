import datetime as dt

import pandas as pd
import streamlit as st

from table_viewer import table_viewer

st.set_page_config(page_title="Table Viewer Demo", page_icon="✨", layout="wide")

st.title("✨ Table Viewer Demo")
st.write(
    """샘플 데이터를 `table_viewer` 컴포넌트로 렌더링합니다.
사이드바에서 기준 시각을 조절하면 가장 가까운 행과 알람 노트를 확인할 수 있습니다."""
)

now = dt.datetime(2024, 1, 1, 10, 0)
rows = []
for idx in range(12):
    start = now + dt.timedelta(minutes=idx * 7)
    end = start + dt.timedelta(minutes=5)
    rows.append(
        {
            "ts": start,
            "desc": f"메시지 #{idx + 1:02d}",
            "link": f"https://example.com/items/{idx + 1}",
            "Close_Time": end,
        }
    )

frame = pd.DataFrame(rows)

st.sidebar.header("설정")
ref_time = st.sidebar.slider(
    "기준 시각 (분)",
    min_value=0,
    max_value=90,
    step=5,
    value=15,
)
selected_ts = now + dt.timedelta(minutes=ref_time)
st.sidebar.write("**선택된 기준 시각:**", selected_ts.strftime("%Y-%m-%d %H:%M"))

ui_theme = {
    "accentColor": "#1976d2",
    "headerBackground": "#e8f1ff",
    "cardBackground": "#f9fbff",
}

highlight_note = {
    "title": "<< 이게 가장 유력",
    "icon": "<<",
    "body": f"ref_ts({selected_ts.strftime('%H:%M')})와 가장 가까운 행입니다.",
}

table_viewer(
    frame,
    caption="최근 알림 목록",
    ui_theme=ui_theme,
    ref_ts=selected_ts,
    target_ts="ts",
    highlight_note=highlight_note,
    key="table-demo",
)

with st.expander("데이터 미리보기"):
    st.dataframe(frame)
