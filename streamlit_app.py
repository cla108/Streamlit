import streamlit as st  
st.title("Hello Streamlit")
st.write("This is a simple Streamlit app.") 
print("This will not be visible in the Streamlit app.")

import streamlit as st

st.title("Tic Tac Toe")

# Initialize session state
if "board" not in st.session_state:
    st.session_state.board = [""] * 9
if "player" not in st.session_state:
    st.session_state.player = "X"
if "winner" not in st.session_state:
    st.session_state.winner = None


def check_winner():
    b = st.session_state.board
    win_positions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for pos in win_positions:
        if b[pos[0]] == b[pos[1]] == b[pos[2]] != "":
            return b[pos[0]]
    if "" not in b:
        return "Draw"
    return None


def make_move(i):
    if st.session_state.board[i] == "" and st.session_state.winner is None:
        st.session_state.board[i] = st.session_state.player
        st.session_state.winner = check_winner()
        if st.session_state.winner is None:
            st.session_state.player = "O" if st.session_state.player == "X" else "X"


# Display board
for row in range(3):
    cols = st.columns(3)
    for col in range(3):
        idx = row * 3 + col
        cols[col].button(
            st.session_state.board[idx] or " ",
            key=idx,
            on_click=make_move,
            args=(idx,),
            use_container_width=True
        )

# Show result
if st.session_state.winner:
    if st.session_state.winner == "Draw":
        st.info("It's a draw!")
    else:
        st.success(f"Player {st.session_state.winner} wins!")

# Reset button
if st.button("Reset Game"):
    st.session_state.board = [""] * 9
    st.session_state.player = "X"
    st.session_state.winner = None

    