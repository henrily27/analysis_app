import random
import time

import streamlit as st
from basketball_analysis.basketball_functions import player_scores

# 1. Set the page layout and browser tab details.
st.set_page_config(
    page_title="NBA Top Player Grader",
    page_icon="🏀",
    layout="wide",
)

# 2. Map position codes to display names.
POSITION_NAMES = {
    "All": "Player",
    "PG": "Point Guard",
    "SG": "Shooting Guard",
    "SF": "Small Forward",
    "PF": "Power Forward",
    "C": "Center",
}


@st.cache_data
def load_player_scores(start_year: int, end_year: int, position: str):
    return player_scores(
        start_year=start_year,
        end_year=end_year,
        position=position,
    )


# 3. Introduce the app.
st.title("🏀 NBA Top Player Grader")
st.caption(
    "Rank top-performing NBA players by season and position using "
    "Basketball-Reference data for the regular season."
)

# 4. Keep the scoring formula in a rounded, bordered dropdown and wrap it across lines.
with st.expander("View scoring formula"), st.container(border=True):
    st.latex(
        r"""
            \begin{aligned}
            \text{Score} ={}& 1.5(\text{PTS}) + 2(\text{AST}) + z(\text{TS\%}) \\
            &- 3(\text{TOV}) + \text{STL} + 2(\text{BLK}) \\
            &+ \text{REB} + 0.5(\text{Net +/-})
            \end{aligned}
            """
    )

# 5. Collect the season, position, and scraping options.
with st.sidebar, st.container(border=True):
    st.header("Filter options")

    start_year, end_year = st.slider(
        "Select year range",
        min_value=2000,
        max_value=2026,
        value=(2023, 2024),
    )

    position_choice = st.selectbox(
        "Select position",
        ["All", "PG", "SG", "SF", "PF", "C"],
        format_func=lambda position: (
            position
            if position == "All"
            else f"{position} — {POSITION_NAMES[position]}"
        ),
    )

    # 6. Convert "All" to an empty string for player_scores(position="").
    position_arg = "" if position_choice == "All" else position_choice
    run_scrape = st.toggle("Run scraping and grading")

# 7. Scrape and display results when the toggle is enabled.
if run_scrape:
    current_params = (start_year, end_year, position_arg)

    if st.session_state.get("last_params") != current_params:
        remaining = int((end_year - start_year + 1) * 6)

        progress_slot = st.empty()
        with progress_slot.container(), st.status(
            "Preparing to scrape Basketball-Reference data...",
            expanded=True,
        ) as progress_box:
            countdown_box = st.empty()
        total_seasons = end_year - start_year + 1
        progress_bar = st.progress(0, text="Starting season scrape...")
        results_df = None

        # 8. Scrape each season, update the animated progress bar, and collect its results.
        for year in range(start_year, end_year + 1):
            countdown_box.caption(
                f"Scraping {year}… estimated remaining time: "
                f"~{remaining} seconds."
            )

            year_df = load_player_scores(
                start_year=year,
                end_year=year,
                position=position_arg,
            )

            if results_df is None:
                results_df = year_df.copy()
            else:
                results_df.loc[len(results_df)] = year_df.iloc[0]

            step = random.choice([5, 7])
            time.sleep(0.1)
            remaining = max(0, remaining - step)

            progress_bar.progress(
                (year - start_year + 1) / total_seasons,
                text=f"Finished scraping {year}",
            )

        progress_bar.empty()
        countdown_box.empty()
        progress_slot.empty()
        st.success("Scraping complete")
        st.balloons()

        st.session_state["results_df"] = results_df
        st.session_state["last_params"] = current_params

    results_df = st.session_state["results_df"]

    # 9. Find the most frequent player name and format the position title.
    name_col = "player" if "player" in results_df.columns else "name_display"
    mvp_names = ", ".join(results_df[name_col].mode().tolist())
    full_position = POSITION_NAMES[position_choice]

    # 10. Show a compact summary inside rounded, bordered cards.
    st.divider()
    st.subheader(f"{full_position} results")
    st.caption(f"Seasons {start_year}–{end_year}")

    summary_col1, summary_col2 = st.columns([2, 1])
    with summary_col1, st.container(border=True):
        st.caption("Most frequent player name")
        st.markdown(f"""### {mvp_names}""")
    with summary_col2, st.container(border=True):
        st.caption("Seasons included")
        st.markdown(f"""### {len(results_df)}""")

    # 11. Apply the selected sort order.
    sort_choice = st.radio(
        "Sort results by",
        [
            "Chronological (by Year)",
            "Score: Descending",
            "Score: Ascending",
        ],
        key="sort_choice",
        horizontal=True,
    )

    if sort_choice == "Score: Descending":
        display_df = results_df.sort_values(by="score", ascending=False)
    elif sort_choice == "Score: Ascending":
        display_df = results_df.sort_values(by="score", ascending=True)
    else:
        display_df = results_df.sort_values(by="year", ascending=True)

    # 12. Display the season-by-season table in a rounded bordered container.
    with st.container(border=True):
        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
        )

st.divider()
st.html(
    """
    <div style="text-align: center; color: gray; font-size: 0.85em; padding: 10px 0;">
        Built by <strong>Rich Huang & Henri Ly</strong> | Data provided by 
        <a href="https://basketball-reference.com" target="_blank" style="color: inherit; text-decoration: underline;">Basketball-Reference.com</a> | © 2026
    </div>
    """
)
