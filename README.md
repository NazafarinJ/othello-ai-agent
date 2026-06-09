
Othello AI Agent
An intelligent Othello‑playing agent built using adversarial search, heuristic evaluation, and classic game‑tree optimization techniques.

Overview  
This project implements a competitive AI agent for the game Othello (Reversi).  
The agent uses Minimax search with Alpha–Beta pruning, enhanced with:

- Depth‑limited search  
- Transposition‑table caching  
- Heuristic move ordering  
- A custom evaluation function combining mobility, corner control, stability, and positional weighting  

The goal is to make strong decisions under tight time constraints while exploring the structure of adversarial search.



Key Features

1. Minimax Search
The agent explores possible future game states to choose the move that maximizes its utility while assuming the opponent plays optimally.

2. Alpha–Beta Pruning
Prunes branches of the search tree that cannot affect the final decision, dramatically improving performance.

3. Depth Limits
Allows the agent to operate under strict time constraints by limiting how deep the search tree grows.

4. Caching (Transposition Tables)
Stores previously evaluated board states to avoid redundant computation.

5. Move Ordering
Sorts moves to maximize pruning efficiency.

6. Custom Evaluation Function
The heuristic combines several strategic factors:

- Mobility — number of legal moves  
- Corner control — highly valuable stable positions  
- Stability — discs that cannot be flipped  
- Positional weighting — using a weighted board matrix  

Project Structure


starter/
│
├── src/
│   ├── othello_ai_player.py
│   ├── othello_game_manager.py
│   ├── othello_player.py
│   └── othello_utils.py
│
├── agent.py
├── agent_randy.py
├── autograder.py
├── othello_gui.py
├── test_utils.py
└── tests.py


The project includes:

- Custom board runners  
- Transposition cycle tests  
- Utility evaluation tests  
- Move‑generation tests  

These help validate correctness and performance.


This project explores:

- Adversarial search  
- Game‑tree complexity  
- Optimization under time constraints  
- Heuristic design  
- Practical AI engineering  

Author
Nazafarin J. 
University of Toronto — CSC384: Introduction to Artificial Intelligence

---

License
This project is for educational purposes.

