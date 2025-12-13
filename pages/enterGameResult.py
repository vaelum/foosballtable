import streamlit as st
import os
import json
import random
import time

seasonsFile = "/foosballtable/seasons.json"
playerJsonLocation = "/foosballtable/players.json"
whitespaces = "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"

seasons = dict()
if not os.path.isfile(seasonsFile):
    seasons["active"] = "none"
    seasons["seasons"] = dict()
    with open(seasonsFile, 'w') as f:
        json.dump(seasons, f)

with open(seasonsFile, 'r') as f:
    seasons = json.load(f)

st.write("# Enter game result")

activeSeason = seasons["active"]
seasonList = list(seasons["seasons"].keys())
activeIndex = seasonList.index(activeSeason)
season = st.selectbox("Select season", seasonList, activeIndex)


players = list()
with open(playerJsonLocation, 'r') as f:
    players = json.load(f)

for i in range(len(players)):
    players[i] = whitespaces + players[i] + whitespaces


defaultWinning = []
defaultLoosing = []
if "team1" in st.session_state:
    defaultWinning = st.session_state["team1"]
if "team2" in st.session_state:
    defaultLoosing = st.session_state["team2"]

col1, col2 = st.columns(2)
with col1:
    winningPlayers = st.pills("Select winning players", players, key="winningPlayers", selection_mode="multi", default=defaultWinning)
with col2:
    loosingPlayers = st.pills("Select loosing players", players, key="loosingPlayers", selection_mode="multi", default=defaultLoosing)

if st.button("Switch Loosing/Winning"):
    st.session_state["team1"] = loosingPlayers
    st.session_state["team2"] = winningPlayers
    st.rerun()
else:
    st.session_state["team1"] = defaultWinning
    st.session_state["team2"] = defaultLoosing

gameResult20 = whitespaces + "2:0" + whitespaces
gameResult21 = whitespaces + "2:1" + whitespaces
gameResult = st.pills("Game result", [gameResult20, gameResult21])
change = 2
if gameResult == gameResult21:
    change = 1
if len(winningPlayers) > 2 or len(winningPlayers) < 1 or len(loosingPlayers) > 2 or len(loosingPlayers) < 1:
    st.info("select between 1 and 2 players for each team")
elif set(winningPlayers) & set(loosingPlayers):
    st.error("player can not be both on winning and loosing team")
else:
    if st.button("Enter result"):
        for player in loosingPlayers:
            player = player.replace("&nbsp;", "")
            if player in seasons["seasons"][season]:
                seasons["seasons"][season][player] -= change
            else:
                seasons["seasons"][season][player] = -change
        for player in winningPlayers:
            player = player.replace("&nbsp;", "")
            if player in seasons["seasons"][season]:
                seasons["seasons"][season][player] += change
            else:
                seasons["seasons"][season][player] = change
        
        with st.spinner("Saving results...", show_time=True):
            with open(seasonsFile, 'w') as f:
                json.dump(seasons, f)
            time.sleep(2)
        st.switch_page("pages/standings.py")

    
