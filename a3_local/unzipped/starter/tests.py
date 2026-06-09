import os

from test_utils import TestOutput


try:
    import agent
except ImportError:
    pass



# boards of size 4
SMALL_BOARDS = [((0, 0, 0, 0), (0, 2, 1, 0), (0, 1, 1, 1), (0, 0, 0, 0)),
                ((0, 1, 0, 0), (0, 1, 1, 0), (0, 1, 2, 1), (0, 0, 0, 2)),
                ((0, 0, 0, 0), (0, 2, 1, 0), (0, 1, 1, 1), (0, 1, 1, 0)),
                ((0, 1, 0, 0), (0, 2, 2, 0), (0, 1, 2, 1), (0, 0, 2, 2)),
                ((1, 0, 0, 2), (1, 1, 2, 0), (1, 1, 1, 1), (1, 2, 2, 2)),
                ((0, 1, 0, 0), (0, 1, 1, 0), (2, 2, 2, 1), (0, 0, 0, 2))]

# boards of size 6
BIG_BOARDS = [((0, 0, 0, 0, 0, 0), (0, 0, 2, 2, 0, 0), (0, 1, 1, 2, 2, 0), (2, 2, 1, 2, 0, 0), (0, 1, 0, 1, 2, 0),
               (0, 0, 0, 0, 0, 0)),
              ((0, 0, 0, 0, 0, 0), (0, 0, 1, 2, 0, 0), (0, 1, 1, 1, 1, 0), (2, 2, 1, 2, 0, 0), (0, 1, 0, 1, 2, 0),
               (0, 0, 0, 0, 0, 0)),
              ((0, 0, 0, 0, 1, 0), (0, 0, 1, 1, 0, 0), (0, 1, 1, 1, 1, 0), (2, 2, 1, 2, 0, 0), (0, 2, 0, 1, 2, 0),
               (0, 0, 2, 2, 1, 0)),
              ((0, 0, 0, 0, 0, 0), (0, 0, 0, 2, 0, 0), (0, 1, 2, 2, 2, 0), (0, 2, 2, 2, 0, 0), (0, 1, 0, 0, 0, 0),
               (0, 0, 0, 0, 0, 0)),
              ((0, 0, 0, 0, 0, 0), (0, 0, 0, 2, 0, 0), (0, 1, 2, 1, 1, 0), (0, 2, 2, 2, 0, 0), (0, 1, 0, 0, 0, 0),
               (0, 0, 0, 0, 0, 0))]


#######################################
# TEST FUNCTIONS
#######################################
def compute_utility_test(compute_utility, test_name) -> TestOutput:
    """Tests the compute_utility function on small boards."""
    correctvalues = [3, 3, 5, -2, 3, 0]
    score = 0
    output = ""
    errors = ""

    for i, board in enumerate(SMALL_BOARDS):
        try:
            value1 = compute_utility(board, 1)
            value2 = compute_utility(board, 2)
        except Exception as e:
            errors += f"Board {i}: Exception {e}\n"
            continue
        if value1 == correctvalues[i] and value2 == -correctvalues[i]:
            score += 1
        else:
            errors += (f"Board {i}: expected ({correctvalues[i]}, {-correctvalues[i]}), "
                        f"got ({value1}, {value2})\n")
    
    max_score = len(correctvalues)
    if score == max_score:
        output = f"All {max_score} utility tests passed"
    else:
        output = f"Passed {score}/{max_score} utility tests"

    return TestOutput(
        name=test_name,
        score=score,
        max_score=len(correctvalues),
        description="Tests the compute_utility function on small boards.",
        output=output,
        errors=errors
    )


def select_move_minimax_test(value_fn, select_move_minimax, test_name) -> TestOutput:
    """Tests the select_move_minimax function on small boards."""
    correctmoves_1 = [(0, 0), (2, 3), (0, 0), (3, 0), (3, 1), (0, 3)]
    correctmoves_2 = [(3, 3), (0, 0), (3, 3), (0, 2), (3, 1), (0, 0)]
    score = 0
    output = ""
    errors = ""

    for i, board in enumerate(SMALL_BOARDS):
        try:
            move1 = select_move_minimax(value_fn, board, 1, 6)
            move2 = select_move_minimax(value_fn, board, 2, 6)
        except Exception as e:
            errors += f"Board {i}: Exception {e}\n"
            continue
        if move1 == correctmoves_1[i] and move2 == correctmoves_2[i]:
            score += 1
        else:
            errors += (f"Board {i}: expected moves {correctmoves_1[i]}, {correctmoves_2[i]}; "
                        f"got {move1}, {move2}\n")
    
    max_score = len(correctmoves_1)
    if score == max_score:
        output = f"All {max_score} minimax move tests passed"
    else:
        output = f"Passed {score}/{max_score} minimax move tests"

    return TestOutput(
        name=test_name,
        score=score,
        max_score=len(correctmoves_1),
        description="Tests the select_move_minimax function on small boards.",
        output=output,
        errors=errors
    )


def select_move_alphabeta_test(value_fn, select_move_alphabeta, test_name) -> TestOutput:
    """Tests the select_move_alphabeta function on small boards."""
    correctmoves_1 = [(0, 0), (2, 3), (0, 0), (3, 0), (3, 1), (0, 3)]
    correctmoves_2 = [(3, 3), (0, 0), (3, 3), (0, 2), (3, 1), (0, 0)]
    score = 0
    output = ""
    errors = ""
    
    for i, board in enumerate(SMALL_BOARDS):
        try:
            move1 = select_move_alphabeta(value_fn, board, 1, 6)
            move2 = select_move_alphabeta(value_fn, board, 2, 6)
        except Exception as e:
            errors += f"Board {i}: Exception {e}\n"
            continue
        if move1 == correctmoves_1[i] and move2 == correctmoves_2[i]:
            score += 1
        else:
            errors += (f"Board {i}: expected moves {correctmoves_1[i]}, {correctmoves_2[i]}; "
                        f"got {move1}, {move2}\n")
    
    max_score = len(correctmoves_1)
    if score == max_score:
        output = f"All {max_score} alphabeta move tests passed"
    else:
        output = f"Passed {score}/{max_score} alphabeta move tests"

    return TestOutput(
        name=test_name,
        score=score,
        max_score=len(correctmoves_1),
        description="Tests the select_move_alphabeta function on small boards.",
        output=output,
        errors=errors
    )

def select_move_equal_test(value_fn, funcs, test_name) -> TestOutput:
    """Tests that minimax and alphabeta return the same moves."""
    # funcs is a tuple: (select_move_minimax, select_move_alphabeta)
    select_move_minimax, select_move_alphabeta = funcs
    correctmoves_1 = [(0, 0), (2, 3), (0, 0), (3, 0), (3, 1)]
    correctmoves_2 = [(3, 3), (0, 0), (3, 3), (0, 2), (3, 1)]
    score = 0
    output = ""
    errors = ""
    
    for i in range(len(correctmoves_1)):
        board = SMALL_BOARDS[i]
        try:
            move1_minimax = select_move_minimax(value_fn, board, 1, 6)
            move1_alphabeta = select_move_alphabeta(value_fn, board, 1, 6)
            move2_minimax = select_move_minimax(value_fn, board, 2, 6)
            move2_alphabeta = select_move_alphabeta(value_fn, board, 2, 6)
        except Exception as e:
            errors += f"Board {i}: Exception {e}\n"
            continue
        if move1_minimax == move1_alphabeta == correctmoves_1[i] and move2_minimax == move2_alphabeta == correctmoves_2[i]:
            score += 1
        else:
            errors += (f"Board {i}: minimax moves ({move1_minimax}, {move2_minimax}) != "
                        f"alphabeta moves ({move1_alphabeta}, {move2_alphabeta})\n")
    
    max_score = len(correctmoves_1)
    if score == max_score:
        output = f"All {max_score} equality tests passed"
    else:
        output = f"Passed {score}/{max_score} equality tests"

    return TestOutput(
        name=test_name,
        score=score,
        max_score=max_score,
        description="Tests that minimax and alphabeta return the same moves.",
        output=output,
        errors=errors
    )


def caching_test(value_fn, select_move_alphabeta, boards, agent_module, test_name,
                 score_timing=True, time_threshold=0.15) -> TestOutput:
    """Tests that alphabeta uses caching to improve performance."""
    move_score = 0
    time_score = 0
    output = ""
    errors = ""

    for i, board in enumerate(boards):
        try:
            # Clear cache before each test
            if hasattr(agent_module, 'cache'):
                agent_module.cache.clear()

            # Call without caching: correctness reference + time baseline
            start_time = os.times()[0]
            move_no_cache = select_move_alphabeta(value_fn, board, 1, 6)
            time_no_cache = os.times()[0] - start_time

            # First call with caching: cold cache, warms it (not timed)
            select_move_alphabeta(value_fn, board, 1, 6, 1)

            # Second call with caching: warm cache should be much faster
            start_time = os.times()[0]
            move_warm_cache = select_move_alphabeta(value_fn, board, 1, 6, 1)
            time_warm_cache = os.times()[0] - start_time

            if move_no_cache == move_warm_cache:
                move_score += 1
            if score_timing:
                if time_no_cache - time_warm_cache > time_threshold:
                    time_score += 1
                else:
                    errors += f"Board {i}: caching not effective (time_no_cache: {time_no_cache:.4f}, time_warm_cache: {time_warm_cache:.4f})\n"

        except Exception as e:
            errors += f"Board {i}: Exception {e}\n"
            continue

    max_score = len(boards) * (2 if score_timing else 1)
    if move_score == len(boards):
        output = f"All {len(boards)} move caching tests passed"
    else:
        output = f"Passed {move_score}/{len(boards)} move caching tests"
    if score_timing:
        if time_score == len(boards):
            output += f"\nAll {len(boards)} time caching tests passed"
        else:
            output += f"\nPassed {time_score}/{len(boards)} time caching tests"

    return TestOutput(
        name=test_name,
        score=move_score + (time_score if score_timing else 0),
        max_score=max_score,
        description="Tests that alphabeta uses caching to improve performance.",
        output=output,
        errors=errors
    )


def caching_big_test(value_fn, select_move_alphabeta, agent_module, test_name) -> TestOutput:
    """Tests caching on big boards."""
    return caching_test(value_fn, select_move_alphabeta, BIG_BOARDS, agent_module, test_name, time_threshold=0.035)


def caching_small_test(value_fn, select_move_alphabeta, agent_module, test_name) -> TestOutput:
    """Tests caching on small boards."""
    return caching_test(value_fn, select_move_alphabeta, SMALL_BOARDS, agent_module, test_name, score_timing=False)


def ordering_test(value_fn, select_move_alphabeta, boards, expected_move_change,
                  score_timing, test_name, time_threshold=0.15) -> TestOutput:
    """Tests that move ordering improves alphabeta performance.

    expected_move_change: list of bools, one per board. True means ordering is
    expected to select a different (but equally optimal) move due to tie-breaking.
    score_timing: if True, speed improvement is included in the score. Set to
    False for boards where sort overhead can outweigh pruning gains.
    """
    move_score = 0
    time_score = 0
    output = ""
    errors = ""

    for i, board in enumerate(boards):
        try:
            # Test without ordering
            start_time = os.times()[0]
            move_no_ordering = select_move_alphabeta(value_fn, board, 1, 7, 0, 0)
            time_no_ordering = os.times()[0] - start_time

            # Test with ordering
            start_time = os.times()[0]
            move_ordering = select_move_alphabeta(value_fn, board, 1, 7, 0, 1)
            time_ordering = os.times()[0] - start_time

            if score_timing:
                if time_no_ordering - time_ordering > time_threshold:
                    time_score += 1
                else:
                    errors += f"Board {i}: ordering not effective (time_no_ordering: {time_no_ordering:.4f}, time_ordering: {time_ordering:.4f})\n"
            else:
                output += f"Board {i}: time without ordering: {time_no_ordering:.4f}, with ordering: {time_ordering:.4f}\n"

            if (move_no_ordering != move_ordering) == expected_move_change[i]:
                move_score += 1
            else:
                errors += f"Board {i}: expected move change {expected_move_change[i]}, got {move_no_ordering != move_ordering}\n"

        except Exception as e:
            errors += f"Board {i}: Exception {e}\n"
            continue

    if score_timing:
        max_score = len(boards) * 2
        score = move_score + time_score
        if time_score == len(boards):
            output += f"All {len(boards)} time ordering tests passed\n"
        else:
            output += f"Passed {time_score}/{len(boards)} time ordering tests\n"
    else:
        max_score = len(boards)
        score = move_score

    if move_score == len(boards):
        output += f"All {len(boards)} move ordering tests passed"
    else:
        output += f"Passed {move_score}/{len(boards)} move ordering tests"

    return TestOutput(
        name=test_name,
        score=score,
        max_score=max_score,
        description="Tests that move ordering improves alphabeta performance.",
        output=output,
        errors=errors
    )


def ordering_small_test(value_fn, select_move_alphabeta, test_name) -> TestOutput:
    """Tests ordering on small boards."""
    return ordering_test(
        value_fn, select_move_alphabeta, SMALL_BOARDS,
        expected_move_change=[False, False, False, False, False, False],
        score_timing=False,
        test_name=test_name
    )


def ordering_big_test(value_fn, select_move_alphabeta, test_name) -> TestOutput:
    """Tests ordering on big boards."""
    return ordering_test(
        value_fn, select_move_alphabeta, BIG_BOARDS,
        expected_move_change=[False, True, False, True, True],
        score_timing=True,
        time_threshold=0.005,
        test_name=test_name
    )

def alphabeta_min_node_1_test(value_fn, alpha_beta_min_node_fn, test_name) -> TestOutput:
    """Tests alphabeta_min_node function on small boards."""
    answers = [((2, 4), -10), ((1, 1), -4), ((3, 0), -6), ((0, 1), -8), ((5, 2), -6)]
    correct_moves = 0
    correct_values = 0
    output = ""
    errors = ""
    
    for i, board in enumerate(BIG_BOARDS[:len(answers)]):
        try:
            move, value = alpha_beta_min_node_fn(value_fn, board, 1, float("-Inf"), float("Inf"), 1, 0, 0)
        except Exception as e:
            errors += f"Board {i}: Exception {e}\n"
            continue
        expected_move, expected_value = answers[i]
        if move == expected_move:
            correct_moves += 1
        else:
            errors += f"Board {i}: expected move {expected_move}, got {move}\n"
        if value == expected_value:
            correct_values += 1
        else:
            errors += f"Board {i}: expected value {expected_value}, got {value}\n"
    
    score = correct_moves + correct_values
    max_score = 2 * len(answers)
    if score == max_score:
        output = f"All {max_score} alphabeta min node tests passed"
    else:
        output = f"Passed {score}/{max_score} alphabeta min node tests"

    return TestOutput(
        name=test_name,
        score=score,
        max_score=2 * len(answers),
        description="Tests alphabeta_min_node function on big boards.",
        output=output,
        errors=errors
    )


def alphabeta_max_node_1_test(value_fn, alpha_beta_max_node_fn, test_name) -> TestOutput:
    """Tests alphabeta_max_node function on small boards."""
    # Only testing selected boards (indices 1, 2, and 4)
    answers = {1: ((5, 5), 8), 2: ((1, 5), 12), 4: ((3, 4), 4)}
    correct_moves = 0
    correct_values = 0
    output = ""
    errors = ""
    
    for i in sorted(answers.keys()):
        board = BIG_BOARDS[i]
        try:
            move, value = alpha_beta_max_node_fn(value_fn, board, 1, float("-Inf"), float("Inf"), 1, 0, 0)
        except Exception as e:
            errors += f"Board {i}: Exception {e}\n"
            continue
        expected_move, expected_value = answers[i]
        if move == expected_move:
            correct_moves += 1
        else:
            errors += f"Board {i}: expected move {expected_move}, got {move}\n"
        if value == expected_value:
            correct_values += 1
        else:
            errors += f"Board {i}: expected value {expected_value}, got {value}\n"
    
    score = correct_moves + correct_values
    max_score = 2 * len(answers)
    if score == max_score:
        output = f"All {max_score} alphabeta max node tests passed"
    else:
        output = f"Passed {score}/{max_score} alphabeta max node tests"

    return TestOutput(
        name=test_name,
        score=score,
        max_score=2 * len(answers),
        description="Tests alphabeta_max_node function on big boards.",
        output=output,
        errors=errors
    )


def minimax_min_node_1_test(value_fn, min_node_fn, test_name) -> TestOutput:
    """Tests minimax_min_node function on small boards."""
    answers = [((2, 4), -10), ((1, 1), -4), ((3, 0), -6), ((0, 1), -8), ((5, 2), -6)]
    correct_moves = 0
    correct_values = 0
    output = ""
    errors = ""
    
    for i, board in enumerate(BIG_BOARDS[:len(answers)]):
        try:
            move, value = min_node_fn(value_fn, board, 1, 1, 0)
        except Exception as e:
            errors += f"Board {i}: Exception {e}\n"
            continue
        expected_move, expected_value = answers[i]
        if move == expected_move:
            correct_moves += 1
        else:
            errors += f"Board {i}: expected move {expected_move}, got {move}\n"
        if value == expected_value:
            correct_values += 1
        else:
            errors += f"Board {i}: expected value {expected_value}, got {value}\n"
    
    score = correct_moves + correct_values
    max_score = 2 * len(answers)
    if score == max_score:
        output = f"All {max_score} minimax min node tests passed"
    else:
        output = f"Passed {score}/{max_score} minimax min node tests"


    return TestOutput(
        name=test_name,
        score=score,
        max_score=2 * len(answers),
        description="Tests minimax_min_node function on big boards.",
        output=output,
        errors=errors
    )


def minimax_max_node_1_test(value_fn, max_node_fn, test_name) -> TestOutput:
    """Tests minimax_max_node function on small boards."""
    # Only testing selected boards (indices 1, 2, and 4)
    answers = {1: ((5, 5), 8), 2: ((1, 5), 12), 4: ((3, 4), 4)}
    correct_moves = 0
    correct_values = 0
    output = ""
    errors = ""
    
    for i in sorted(answers.keys()):
        board = BIG_BOARDS[i]
        try:
            move, value = max_node_fn(value_fn, board, 1, 1, 0)
        except Exception as e:
            errors += f"Board {i}: Exception {e}\n"
            continue
        expected_move, expected_value = answers[i]
        if move == expected_move:
            correct_moves += 1
        else:
            errors += f"Board {i}: expected move {expected_move}, got {move}\n"
        if value == expected_value:
            correct_values += 1
        else:
            errors += f"Board {i}: expected value {expected_value}, got {value}\n"
    
    score = correct_moves + correct_values
    max_score = 2 * len(answers)
    if score == max_score:
        output = f"All {max_score} minimax max node tests passed"
    else:
        output = f"Passed {score}/{max_score} minimax max node tests"
            

    return TestOutput(
        name=test_name,
        score=score,
        max_score=2 * len(answers),
        description="Tests minimax_max_node function on big boards.",
        output=output,
        errors=errors
    )


def alphabeta_min_node_2_test(value_fn, alpha_beta_min_node_fn, test_name) -> TestOutput:
    """Tests alphabeta_min_node function on big boards."""
    answers = [((3, 0), -6), ((5, 5), -8), ((1, 5), -12), ((5, 2), -2), ((3, 4), -4)]
    correct_moves = 0
    correct_values = 0
    output = ""
    errors = ""
    

    for i, board in enumerate(BIG_BOARDS[:len(answers)]):
        try:
            move, value = alpha_beta_min_node_fn(value_fn, board, 2, float("-Inf"), float("Inf"), 1, 0, 0)
        except Exception as e:
            errors += f"Board {i}: Exception {e}\n"
            continue
        expected_move, expected_value = answers[i]
        if move == expected_move:
            correct_moves += 1
        else:
            errors += f"Board {i}: expected move {expected_move}, got {move}\n"
        if value == expected_value:
            correct_values += 1
        else:
            errors += f"Board {i}: expected value {expected_value}, got {value}\n"
    
    score = correct_moves + correct_values
    max_score = 2 * len(answers)
    if score == max_score:
        output = f"All {max_score} alphabeta min node tests passed"
    else:
        output = f"Passed {score}/{max_score} alphabeta min node tests"

    return TestOutput(
        name=test_name,
        score=score,
        max_score=2 * len(answers),
        description="Tests alphabeta_min_node function on big boards.",
        output=output,
        errors=errors
    )


def alphabeta_max_node_2_test(value_fn, alpha_beta_max_node_fn, test_name) -> TestOutput:
    """Tests alphabeta_max_node function on big boards."""
    # Testing selected boards (indices 1, 2, and 4)
    answers = {1: ((1, 1), 4), 2: ((3, 0), 6), 4: ((5, 2), 6)}
    correct_moves = 0
    correct_values = 0
    output = ""
    errors = ""
    
    for i in sorted(answers.keys()):
        board = BIG_BOARDS[i]
        try:
            move, value = alpha_beta_max_node_fn(value_fn, board, 2, float("-Inf"), float("Inf"), 1, 0, 0)
        except Exception as e:
            errors += f"Board {i}: Exception {e}\n"
            continue
        expected_move, expected_value = answers[i]
        if move == expected_move:
            correct_moves += 1
        else:
            errors += f"Board {i}: expected move {expected_move}, got {move}\n"
        if value == expected_value:
            correct_values += 1
        else:
            errors += f"Board {i}: expected value {expected_value}, got {value}\n"
    
    score = correct_moves + correct_values
    max_score = 2 * len(answers)
    if score == max_score:
        output = f"All {max_score} alphabeta max node tests passed"
    else:
        output = f"Passed {score}/{max_score} alphabeta max node tests"

    return TestOutput(
        name=test_name,
        score=score,
        max_score=2 * len(answers),
        description="Tests alphabeta_max_node function on big boards.",
        output=output,
        errors=errors
    )


def minimax_min_node_2_test(value_fn, min_node_fn, test_name) -> TestOutput:
    """Tests minimax_min_node function on big boards."""
    answers = [((3, 0), -6), ((5, 5), -8), ((1, 5), -12), ((5, 2), -2), ((3, 4), -4)]
    correct_moves = 0
    correct_values = 0
    output = ""
    errors = ""
    
    for i, board in enumerate(BIG_BOARDS[:len(answers)]):
        try:
            move, value = min_node_fn(value_fn, board, 2, 1, 0)
        except Exception as e:
            errors += f"Board {i}: Exception {e}\n"
            continue
        expected_move, expected_value = answers[i]
        if move == expected_move:
            correct_moves += 1
        else:
            errors += f"Board {i}: expected move {expected_move}, got {move}\n"
        if value == expected_value:
            correct_values += 1
        else:
            errors += f"Board {i}: expected value {expected_value}, got {value}\n"
    
    score = correct_moves + correct_values
    max_score = 2 * len(answers)
    if score == max_score:
        output = f"All {max_score} minimax min node tests passed"
    else:
        output = f"Passed {score}/{max_score} minimax min node tests"

    return TestOutput(
        name=test_name,
        score=score,
        max_score=2 * len(answers),
        description="Tests minimax_min_node function on big boards.",
        output=output,
        errors=errors
    )


def minimax_max_node_2_test(value_fn, max_node_fn, test_name) -> TestOutput:
    """Tests minimax_max_node function on big boards."""
    # Testing selected boards (indices 1, 2, and 4)
    answers = {1: ((1, 1), 4), 2: ((3, 0), 6), 4: ((5, 2), 6)}
    correct_moves = 0
    correct_values = 0
    output = ""
    errors = ""
    

    for i in sorted(answers.keys()):
        board = BIG_BOARDS[i]
        try:
            move, value = max_node_fn(value_fn, board, 2, 1, 0)
        except Exception as e:
            errors += f"Board {i}: Exception {e}\n"
            continue
        expected_move, expected_value = answers[i]
        if move == expected_move:
            correct_moves += 1
        else:
            errors += f"Board {i}: expected move {expected_move}, got {move}\n"
        if value == expected_value:
            correct_values += 1
        else:
            errors += f"Board {i}: expected value {expected_value}, got {value}\n"
    
    score = correct_moves + correct_values
    max_score = 2 * len(answers)
    if score == max_score:
        output = f"All {max_score} minimax max node tests passed"
    else:
        output = f"Passed {score}/{max_score} minimax max node tests"


    return TestOutput(
        name=test_name,
        score=score,
        max_score=2 * len(answers),
        description="Tests minimax_max_node function on big boards.",
        output=output,
        errors=errors
    )


othello_tests = [
    (compute_utility_test, (agent.compute_utility,), "Minimax Compute Utility"),
    (select_move_minimax_test, (agent.compute_utility, agent.select_move_minimax), "Minimax Select Move"),
    (minimax_min_node_1_test, (agent.compute_utility, agent.minimax_min_node), "Minimax Min Node Test (Player 1)"),
    (minimax_max_node_1_test, (agent.compute_utility, agent.minimax_max_node), "Minimax Max Node Test (Player 1)"),
    (minimax_min_node_2_test, (agent.compute_utility, agent.minimax_min_node), "Minimax Min Node Test (Player 2)"),
    (minimax_max_node_2_test, (agent.compute_utility, agent.minimax_max_node), "Minimax Max Node Test (Player 2)"),
    (select_move_alphabeta_test, (agent.compute_utility, agent.select_move_alphabeta),  "Alpha-Beta Select Move"),
    (select_move_equal_test, (agent.compute_utility, (agent.select_move_minimax, agent.select_move_alphabeta)), "Alpha-Beta Equal Select Move"),
    (alphabeta_min_node_1_test, (agent.compute_utility, agent.alphabeta_min_node), "Alpha-Beta Min Node Test (Player 1)"),
    (alphabeta_max_node_1_test, (agent.compute_utility, agent.alphabeta_max_node), "Alpha-Beta Max Node Test (Player 1)"),
    (alphabeta_min_node_2_test, (agent.compute_utility, agent.alphabeta_min_node), "Alpha-Beta Min Node Test (Player 2)"),
    (alphabeta_max_node_2_test, (agent.compute_utility, agent.alphabeta_max_node), "Alpha-Beta Max Node Test (Player 2)"),
    (ordering_small_test, (agent.compute_utility, agent.select_move_alphabeta), "Ordering (Small Boards)"),
    (ordering_big_test, (agent.compute_utility, agent.select_move_alphabeta), "Ordering (Big Boards)"),
    (caching_small_test, (agent.compute_utility, agent.select_move_alphabeta, agent), "Caching (Small Boards)"),
    (caching_big_test, (agent.compute_utility, agent.select_move_alphabeta, agent), "Caching (Big Boards)"),
]



###############################################
# CUSTOM EXTREME STRESS TESTS (Nazafarin)
###############################################
def print_board(board):
    for row in board:
        print(" ".join(str(x) for x in row))

def gen_random_board(size, num_pieces):
    import random
    board = [[0 for _ in range(size)] for _ in range(size)]
    for _ in range(num_pieces):
        i = random.randrange(size)
        j = random.randrange(size)
        board[i][j] = random.choice([1, 2])
    return tuple(tuple(row) for row in board)

def run_custom_board(board, color, limit=4):
    print("\nCustom Test Board:")
    print_board(board)
    print("Player:", color)

    try:
        mm = agent.select_move_minimax(agent.compute_utility, board, color, limit)
        ab = agent.select_move_alphabeta(agent.compute_utility, board, color, limit)
        print("  Minimax:", mm)
        print("  AlphaBeta:", ab)
    except Exception as e:
        print("  Exception:", e)

    print("----------------------------------")

def custom_stress_tests():
    print("\n=== Running Custom Stress Tests ===\n")

    # Terminal board
    board_terminal = tuple(tuple(1 if (i+j)%2==0 else 2 for j in range(8)) for i in range(8))
    run_custom_board(board_terminal, 1)
    run_custom_board(board_terminal, 2)

    # One-move board
    board_one_move = (
        (1,1,1,1,1,1,1,1),
        (1,1,1,1,1,1,1,1),
        (1,1,1,1,1,1,1,1),
        (1,1,1,0,2,1,1,1),
        (1,1,1,2,1,1,1,1),
        (1,1,1,1,1,1,1,1),
        (1,1,1,1,1,1,1,1),
        (1,1,1,1,1,1,1,1),
    )
    run_custom_board(board_one_move, 1)
    run_custom_board(board_one_move, 2)

    # Forced pass
    board_pass = (
        (2,2,2,2,2,2,2,2),
        (2,2,2,2,2,2,2,2),
        (2,2,2,2,2,2,2,2),
        (2,2,2,1,2,2,2,2),
        (2,2,2,2,2,2,2,2),
        (2,2,2,2,2,2,2,2),
        (2,2,2,2,2,2,2,2),
        (2,2,2,2,2,2,2,2),
    )
    run_custom_board(board_pass, 1)
    run_custom_board(board_pass, 2)

    # Symmetry board
    board_symmetry = (
        (0,0,0,0,0,0,0,0),
        (0,1,2,1,2,1,2,0),
        (0,2,1,2,1,2,1,0),
        (0,1,2,1,2,1,2,0),
        (0,2,1,2,1,2,1,0),
        (0,1,2,1,2,1,2,0),
        (0,2,1,2,1,2,1,0),
        (0,0,0,0,0,0,0,0),
    )
    run_custom_board(board_symmetry, 1)
    run_custom_board(board_symmetry, 2)

    # Random stress tests
    for _ in range(5):
        b = gen_random_board(8, 20)
        run_custom_board(b, 1)
        run_custom_board(b, 2)
###############################################
# EXTREME EDGE CASES (Nazafarin - Extended)
###############################################

def custom_edge_cases():

    print("\n=== EXTREME EDGE CASES ===\n")

    # 1. All zeros (empty board)
    board_empty = tuple(tuple(0 for _ in range(8)) for _ in range(8))
    run_custom_board(board_empty, 1)
    run_custom_board(board_empty, 2)

    # 2. All ones (illegal but tests robustness)
    board_all_ones = tuple(tuple(1 for _ in range(8)) for _ in range(8))
    run_custom_board(board_all_ones, 1)
    run_custom_board(board_all_ones, 2)

    # 3. All twos
    board_all_twos = tuple(tuple(2 for _ in range(8)) for _ in range(8))
    run_custom_board(board_all_twos, 1)
    run_custom_board(board_all_twos, 2)

    # 4. Checkerboard
    board_checker = tuple(tuple((i+j) % 2 + 1 for j in range(8)) for i in range(8))
    run_custom_board(board_checker, 1)
    run_custom_board(board_checker, 2)

    # 5. Maximum branching (random but dense)
    import random
    for _ in range(3):
        b = gen_random_board(8, 50)
        run_custom_board(b, 1)
        run_custom_board(b, 2)

    # 6. Minimum branching (exactly one legal move)
    board_one_legal = (
        (1,1,1,1,1,1,1,1),
        (1,1,1,1,1,1,1,1),
        (1,1,1,1,1,1,1,1),
        (1,1,1,0,2,1,1,1),
        (1,1,1,2,1,1,1,1),
        (1,1,1,1,1,1,1,1),
        (1,1,1,1,1,1,1,1),
        (1,1,1,1,1,1,1,1),
    )
    run_custom_board(board_one_legal, 1)
    run_custom_board(board_one_legal, 2)

    # 7. Forced pass chains
    board_pass_chain = (
        (2,2,2,2,2,2,2,2),
        (2,2,2,2,2,2,2,2),
        (2,2,2,2,2,2,2,2),
        (2,2,2,1,2,2,2,2),
        (2,2,2,2,2,2,2,2),
        (2,2,2,2,2,2,2,2),
        (2,2,2,2,2,2,2,2),
        (2,2,2,2,2,2,2,2),
    )
    run_custom_board(board_pass_chain, 1)
    run_custom_board(board_pass_chain, 2)

    # 8. Symmetry-breaking deep board
    board_sym_break = tuple(
        tuple(1 if (i+j)%2==0 else 2 for j in range(8))
        for i in range(8)
    )
    # Break symmetry at one deep location
    board_sym_break = list(list(row) for row in board_sym_break)
    board_sym_break[7][7] = 0
    board_sym_break = tuple(tuple(row) for row in board_sym_break)

    run_custom_board(board_sym_break, 1)
    run_custom_board(board_sym_break, 2)

    # 9. Transposition test (same board reached differently)
    board_trans_1 = (
        (0,0,0,0,0,0,0,0),
        (0,1,2,0,0,0,0,0),
        (0,2,1,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
    )
    board_trans_2 = (
        (0,0,0,0,0,0,0,0),
        (0,2,1,0,0,0,0,0),
        (0,1,2,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
    )
    run_custom_board(board_trans_1, 1)
    run_custom_board(board_trans_2, 1)

###############################################
    # NEW TESTS HERE
###############################################

def mobility_trap_tests():
    print("\n=== MOBILITY TRAPS ===\n")

    # Player 1 has many moves, but all are bad
    board_mobility_trap_1 = (
        (0, 0, 0, 0, 0, 0, 0, 0),
        (0, 2, 2, 2, 2, 2, 2, 0),
        (0, 2, 1, 1, 1, 1, 2, 0),
        (0, 2, 1, 0, 0, 1, 2, 0),
        (0, 2, 1, 0, 0, 1, 2, 0),
        (0, 2, 1, 1, 1, 1, 2, 0),
        (0, 2, 2, 2, 2, 2, 2, 0),
        (0, 0, 0, 0, 0, 0, 0, 0),
    )
    run_custom_board(board_mobility_trap_1, 1)
    run_custom_board(board_mobility_trap_1, 2)

def stability_illusion_tests():
    print("\n=== STABILITY ILLUSIONS ===\n")

    # Looks good for player 1, but edges are unstable
    board_stability_illusion = (
        (1, 1, 1, 1, 1, 1, 1, 1),
        (1, 2, 2, 2, 2, 2, 2, 1),
        (1, 2, 1, 1, 1, 1, 2, 1),
        (1, 2, 1, 0, 0, 1, 2, 1),
        (1, 2, 1, 0, 0, 1, 2, 1),
        (1, 2, 1, 1, 1, 1, 2, 1),
        (1, 2, 2, 2, 2, 2, 2, 1),
        (1, 1, 1, 1, 1, 1, 1, 1),
    )
    run_custom_board(board_stability_illusion, 1)
    run_custom_board(board_stability_illusion, 2)

def parity_endgame_tests():
    print("\n=== PARITY ENDGAME TRAPS ===\n")

    board_parity = (
        (1, 2, 1, 2, 1, 2, 1, 2),
        (2, 1, 2, 1, 2, 1, 2, 1),
        (1, 2, 1, 2, 1, 2, 1, 2),
        (2, 1, 2, 0, 1, 2, 1, 2),
        (1, 2, 1, 2, 1, 2, 1, 2),
        (2, 1, 2, 1, 2, 1, 2, 1),
        (1, 2, 1, 2, 1, 2, 1, 2),
        (2, 1, 2, 1, 2, 1, 2, 1),
    )
    run_custom_board(board_parity, 1)
    run_custom_board(board_parity, 2)

def frozen_board_tests():
    print("\n=== FROZEN BOARDS ===\n")

    board_frozen = (
        (1, 1, 1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1),
    )
    run_custom_board(board_frozen, 1)
    run_custom_board(board_frozen, 2)

def fake_good_move_tests():
    print("\n=== FAKE GOOD MOVES ===\n")

    board_fake_good = (
        (0,0,0,0,0,0,0,0),
        (0,1,2,2,2,0,0,0),
        (0,2,1,1,2,0,0,0),
        (0,2,1,0,2,0,0,0),
        (0,2,1,1,2,0,0,0),
        (0,1,2,2,2,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
    )
    run_custom_board(board_fake_good, 1)
    run_custom_board(board_fake_good, 2)


def max_legal_moves_tests():
    print("\n=== MAX LEGAL MOVES ===\n")

    board_max_moves = (
        (0,0,0,0,0,0,0,0),
        (0,1,2,1,2,1,2,0),
        (0,2,1,2,1,2,1,0),
        (0,1,2,1,2,1,2,0),
        (0,2,1,2,1,2,1,0),
        (0,1,2,1,2,1,2,0),
        (0,2,1,2,1,2,1,0),
        (0,0,0,0,0,0,0,0),
    )
    run_custom_board(board_max_moves, 1)
    run_custom_board(board_max_moves, 2)

def transposition_cycle_tests():
    print("\n=== TRANSPOSITION CYCLES ===\n")

    board_t1 = (
        (0,0,0,0,0,0,0,0),
        (0,1,2,0,0,0,0,0),
        (0,2,1,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
    )

    board_t2 = (
        (0,0,0,0,0,0,0,0),
        (0,2,1,0,0,0,0,0),
        (0,1,2,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
        (0,0,0,0,0,0,0,0),
    )

    run_custom_board(board_t1, 1)
    run_custom_board(board_t2, 1)
