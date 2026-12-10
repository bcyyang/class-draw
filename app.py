with open("app-v7.py", "r", encoding="utf-8") as f:
    code = f.read()

old_podium_row = '''        # 最下方講台列：左側為每次點擊加減分設定，中間為講台標示，右側為復原上一筆按鈕
        st.markdown('<div style="height:10px;"></div>', unsafe_allow_html=True)
        pod_left, pod_mid, pod_right = st.columns([3.4, 3.6, 3.0], gap="medium")
        with pod_left:
            step_pts = st.number_input(
                "每次點擊加減分（X 分）",
                min_value=1,
                max_value=50,
                step=1,
                key="seating_step_points",
                help="設定座次表每按一次 ➕ 或 ➖ 要增加或扣除幾分（預設 1 分）",
            )
            st.markdown(
                f'<div style="font-size:0.88rem; font-weight:700; color:#1e293b; margin-top:-6px;">'
                f'👆 點擊座位下方 <span style="color:#4f46e5;">➕ 加 {int(step_pts)} 分</span> / <span style="color:#64748b;">➖ 減 {int(step_pts)} 分</span></div>',
                unsafe_allow_html=True,
            )
        with pod_mid:
            st.markdown('<div class="podium-banner" style="margin:6px auto 0 auto; max-width:100%;">講    台</div>', unsafe_allow_html=True)
        with pod_right:
            st.markdown('<div style="height:26px;"></div>', unsafe_allow_html=True)
            undo_len = len(st.session_state.seating_undo_stack)
            st.button(
                f"↩️ 復原 ({undo_len})" if undo_len > 0 else "↩️ 復原上一筆",
                disabled=(undo_len == 0),
                use_container_width=True,
                key="seating_undo_btn",
                on_click=undo_last_seating_click,
            )'''

new_podium_row = '''        # 最下方講台列：左側為復原上一筆按鈕，中間為講台標示，右側為每次點擊加減分設定
        st.markdown('<div style="height:10px;"></div>', unsafe_allow_html=True)
        pod_left, pod_mid, pod_right = st.columns([3.0, 3.6, 3.4], gap="medium")
        with pod_left:
            st.markdown('<div style="height:26px;"></div>', unsafe_allow_html=True)
            undo_len = len(st.session_state.seating_undo_stack)
            st.button(
                f"↩️ 復原 ({undo_len})" if undo_len > 0 else "↩️ 復原上一筆",
                disabled=(undo_len == 0),
                use_container_width=True,
                key="seating_undo_btn",
                on_click=undo_last_seating_click,
            )
        with pod_mid:
            st.markdown('<div class="podium-banner" style="margin:6px auto 0 auto; max-width:100%;">講    台</div>', unsafe_allow_html=True)
        with pod_right:
            step_pts = st.number_input(
                "每次點擊加減分（X 分）",
                min_value=1,
                max_value=50,
                step=1,
                key="seating_step_points",
                help="設定座次表每按一次 ➕ 或 ➖ 要增加或扣除幾分（預設 1 分）",
            )
            st.markdown(
                f'<div style="font-size:0.88rem; font-weight:700; color:#1e293b; margin-top:-6px;">'
                f'👆 點擊座位下方 <span style="color:#4f46e5;">➕ 加 {int(step_pts)} 分</span> / <span style="color:#64748b;">➖ 減 {int(step_pts)} 分</span></div>',
                unsafe_allow_html=True,
            )'''

assert old_podium_row in code, "old_podium_row not found"
code = code.replace(old_podium_row, new_podium_row, 1)

compile(code, "app-v8.py", "exec")

with open("app-v8.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Successfully generated app-v8.py")