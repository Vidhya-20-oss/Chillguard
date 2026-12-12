"""Main Streamlit entrypoint for ChillGuard AI."""

from __future__ import annotations

import streamlit as st

from config.settings import APP_NAME, ROLE_LABELS, ROLE_PERMISSIONS
from database.init_db import ensure_initialized_and_seeded
from frontend.components import render_db_status_banner, render_footer_disclaimer
from frontend.landing import render_landing_page
from frontend.pages.m1_auth import render_login_panel, render_module_m1
from frontend.pages.m2_outlets import render_module_m2
from frontend.pages.m3_coolers import render_module_m3
from frontend.pages.m4_sensor_monitor import render_module_m4
from frontend.pages.m5_ai_prediction import render_module_m5
from frontend.pages.m6_alerts import render_module_m6
from frontend.pages.m7_maintenance import render_module_m7
from frontend.pages.m8_recommendations import render_module_m8
from frontend.pages.m9_analytics import render_module_m9
from frontend.styles import inject_global_styles
from frontend.voice_chat_widgets import render_floating_assistants

st.set_page_config(
    page_title="ChillGuard AI — Cooler Risk & Maintenance Platform",
    page_icon="❄️",
    layout="wide",
    initial_sidebar_state="expanded",
)

MODULES = [
    ("M9", "Analytics & Reports", "modules:m9"),
    ("M4", "Sensor Monitoring & Simulator", "modules:m4"),
    ("M5", "AI Risk Prediction", "modules:m5"),
    ("M6", "Smart Alert Management", "modules:m6"),
    ("M7", "Maintenance & Service", "modules:m7"),
    ("M8", "AI Recommendations", "modules:m8"),
    ("M2", "Retail Outlet Management", "modules:m2"),
    ("M3", "Cooler Management", "modules:m3"),
    ("M1", "Login & Role Settings", "modules:m1"),
]


@st.cache_resource
def _bootstrap_database() -> bool:
    ensure_initialized_and_seeded()
    return True


def _render_sidebar(user: dict | None) -> None:
    with st.sidebar:
        st.markdown(
            f'<div style="padding:0.4rem 0 0.8rem 0;">'
            f'<div style="font-family:\'Space Grotesk\',sans-serif; font-size:1.28rem; font-weight:700; color:#00D4FF;">❄️ {APP_NAME}</div>'
            f'<div style="font-size:0.74rem; color:#94A8C2;">Cooler Risk &amp; Maintenance</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

        if st.button("🏠 Landing Page", use_container_width=True, key="sb_landing"):
            st.session_state["view_mode"] = "landing"
            st.rerun()

        st.divider()

        if user:
            role_label = ROLE_LABELS.get(user["role"], user["role"])
            st.markdown(
                f'<div class="cg-card" style="padding:0.75rem 0.9rem; margin-bottom:0.8rem;">'
                f'<div style="font-weight:700; font-size:0.9rem;">{user["full_name"]}</div>'
                f'<div style="color:#00D4FF; font-size:0.76rem; font-weight:600;">{role_label}</div>'
                f'<div style="color:#7E95B3; font-size:0.72rem; margin-top:0.15rem;">'
                f'{user.get("outlet_id") or user.get("territory") or "Global Scope"}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

            perms = ROLE_PERMISSIONS.get(user["role"], frozenset())
            allowed_modules = [(code, title) for code, title, perm in MODULES if perm in perms]
            current_mod = st.session_state.get("selected_module", "M9")
            allowed_codes = [m[0] for m in allowed_modules]
            if current_mod not in allowed_codes:
                current_mod = allowed_codes[0] if allowed_codes else "M1"
                st.session_state["selected_module"] = current_mod

            st.markdown("##### Navigation Modules")
            for code, title in allowed_modules:
                is_active = code == current_mod
                if st.button(
                    f"{code} · {title}",
                    key=f"nav_{code}",
                    type="primary" if is_active else "secondary",
                    use_container_width=True,
                ):
                    st.session_state["selected_module"] = code
                    st.session_state["view_mode"] = "app"
                    st.rerun()

            st.divider()
            if st.button("Sign Out", use_container_width=True, key="sb_signout"):
                st.session_state["current_user"] = None
                st.session_state["chat_history"] = []
                st.rerun()
        else:
            st.info("Sign in via the workspace panel to access modules M1–M9.")

        st.divider()
        st.session_state["reduced_motion"] = st.toggle(
            "Reduced Motion Mode",
            value=bool(st.session_state.get("reduced_motion", False)),
            help="Disables CSS & JS animations for motion-sensitive accessibility.",
        )


def main() -> None:
    _bootstrap_database()

    if "view_mode" not in st.session_state:
        st.session_state["view_mode"] = "landing"
    if "current_user" not in st.session_state:
        st.session_state["current_user"] = None
    if "selected_module" not in st.session_state:
        st.session_state["selected_module"] = "M9"

    reduced_motion = bool(st.session_state.get("reduced_motion", False))
    inject_global_styles(reduced_motion=reduced_motion)

    user = st.session_state.get("current_user")

    if st.session_state["view_mode"] == "landing":
        render_landing_page()
        return

    _render_sidebar(user)
    render_db_status_banner()

    if not user:
        render_login_panel()
        render_footer_disclaimer()
        return

    mod = st.session_state.get("selected_module", "M9")
    dispatch = {
        "M1": render_module_m1,
        "M2": render_module_m2,
        "M3": render_module_m3,
        "M4": render_module_m4,
        "M5": render_module_m5,
        "M6": render_module_m6,
        "M7": render_module_m7,
        "M8": render_module_m8,
        "M9": render_module_m9,
    }
    handler = dispatch.get(mod, render_module_m9)
    handler(user)

    render_floating_assistants(user)
    render_footer_disclaimer()


if __name__ == "__main__":
    main()
