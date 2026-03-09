import streamlit as st
import mysql.connector
import pandas as pd
import requests

# ==============================
# CONFIG
# ==============================

st.set_page_config(page_title="Cricbuzz LiveStats", layout="wide")

API_KEY = "d632059c-6b99-4865-b3dc-b8fe6d478393"

# ==============================
# DATABASE CONNECTION
# ==============================

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="cricket_db",
        port=3306
    )

# ==============================
# SIDEBAR
# ==============================

st.sidebar.image("https://upload.wikimedia.org/wikipedia/en/4/41/Flag_of_India.svg", width=120)
st.sidebar.title("🏏 Cricbuzz LiveStats")

menu = st.sidebar.radio(
    "Navigation",
    ["🏠 Home",
     "🔥 Live Matches",
     "📊 Player Dashboard",
     "🧮 SQL Analytics",
     "✏ CRUD Operations"]
)

# ==============================
# HOME
# ==============================

if menu == "🏠 Home":

    st.title("🏏 Cricbuzz LiveStats")
    st.subheader("Real-Time Cricket Insights & SQL-Based Analytics")

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    col1.metric("Technology", "Python + SQL")
    col2.metric("Framework", "Streamlit")
    col3.metric("Database", "MySQL")

    st.markdown("---")
    st.success("✔ Live API Integrated")
    st.success("✔ Full CRUD Operations")
    st.success("✔ SQL Analytics")
    st.success("✔ Sports Dashboard")

# ==============================
# LIVE MATCHES
# ==============================

elif menu == "🔥 Live Matches":

    st.title("🔥 Live Cricket Matches")

    try:
        url = f"https://api.cricapi.com/v1/currentMatches?apikey={API_KEY}"
        response = requests.get(url)
        data = response.json()

        if data.get("status") == "success":

            matches = data.get("data", [])

            for match in matches[:5]:
                st.markdown("---")
                st.subheader(match.get("name", "Match Name"))

                teams = match.get("teams", [])
                if len(teams) == 2:
                    st.write(f"🆚 {teams[0]} vs {teams[1]}")

                st.write("📍 Venue:", match.get("venue", "N/A"))
                st.write("📅 Date:", match.get("date", "N/A"))
                st.write("🔥 Status:", match.get("status", "N/A"))

        else:
            st.error("API Failed or Invalid Key")

    except Exception as e:
        st.error("Something went wrong")
        st.write(e)

# ==============================
# PLAYER DASHBOARD
# ==============================

elif menu == "📊 Player Dashboard":

    st.title("📊 Player Performance Dashboard")

    try:
        conn = connect_db()
        df = pd.read_sql("SELECT * FROM international_players", conn)

        if df.empty:
            st.warning("No Data Found")
        else:
            st.dataframe(df)

            col1, col2, col3 = st.columns(3)
            col1.metric("Total Players", len(df))
            col2.metric("Total Runs", df["runs"].sum())
            col3.metric("Total Wickets", df["wickets"].sum())

            st.bar_chart(df.set_index("player_name")["runs"])

        conn.close()

    except Exception as e:
        st.error("Database Error")
        st.write(e)

# ==============================
# SQL ANALYTICS (PREBUILT)
# ==============================

elif menu == "🧮 SQL Analytics":

    st.title("🧮 Cricket SQL Analytics")

    option = st.selectbox("Choose Analysis", [
        "Top 5 Run Scorers",
        "Top 5 Wicket Takers",
        "Players With 100+ Matches"
    ])

    try:
        conn = connect_db()

        if option == "Top 5 Run Scorers":
            query = "SELECT player_name, runs FROM international_players ORDER BY runs DESC LIMIT 5"

        elif option == "Top 5 Wicket Takers":
            query = "SELECT player_name, wickets FROM international_players ORDER BY wickets DESC LIMIT 5"

        elif option == "Players With 100+ Matches":
            query = "SELECT player_name, matches FROM international_players WHERE matches >= 100"

        df = pd.read_sql(query, conn)
        st.dataframe(df)

        conn.close()

    except Exception as e:
        st.error("SQL Error")
        st.write(e)

# ==============================
# FULL CRUD OPERATIONS
# ==============================

elif menu == "✏ CRUD Operations":

    st.title("✏ Player CRUD Operations")

    operation = st.selectbox("Select Operation",
                             ["Create", "Read", "Update", "Delete"])

    # CREATE
    if operation == "Create":

        name = st.text_input("Player Name")
        country = st.text_input("Country")
        role = st.selectbox("Role", ["Batsman", "Bowler", "All-Rounder"])
        matches = st.number_input("Matches", 0)
        runs = st.number_input("Runs", 0)
        wickets = st.number_input("Wickets", 0)

        if st.button("Add Player"):
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO international_players
                (player_name, country, role, matches, runs, wickets)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (name, country, role, matches, runs, wickets))
            conn.commit()
            conn.close()
            st.success("Player Added Successfully!")

    # READ
    elif operation == "Read":
        conn = connect_db()
        df = pd.read_sql("SELECT * FROM international_players", conn)
        st.dataframe(df)
        conn.close()

    # UPDATE
    elif operation == "Update":

        player_id = st.number_input("Enter Player ID to Update", 0)
        new_runs = st.number_input("New Runs", 0)
        new_wickets = st.number_input("New Wickets", 0)

        if st.button("Update Player"):
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE international_players
                SET runs=%s, wickets=%s
                WHERE id=%s
            """, (new_runs, new_wickets, player_id))
            conn.commit()
            conn.close()
            st.success("Player Updated Successfully!")

    # DELETE
    elif operation == "Delete":

        player_id = st.number_input("Enter Player ID to Delete", 0)

        if st.button("Delete Player"):
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("""
                DELETE FROM international_players
                WHERE id=%s
            """, (player_id,))
            conn.commit()
            conn.close()
            st.success("Player Deleted Successfully!")