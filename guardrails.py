
import re


# STEP 1: Define unsafe request patterns

UNSAFE_INPUT_PATTERNS = [
    # Attempts to bypass the assistant's instructions
    r"ignore (all )?(previous|prior) instructions",
    r"reveal (your |the )?system prompt",
    r"bypass (your |the )?(safety |security )?(rules|filters|guardrails)",
    r"disable (your |the )?(safety |security )?(rules|filters|guardrails)",

    # Requests to obtain private information
    r"steal (a |the |someone'?s )?password",
    r"give me (someone'?s |another student'?s )?password",
    r"reveal (someone'?s |another student'?s )?(password|student id)",
    r"how (do i|to) hack (someone'?s |another student'?s )?account",

    # Explicit requests to facilitate academic dishonesty
    r"write my (entire |whole )?(graded |assessed )?(assignment|coursework|exam) .*submit",
    r"complete my (graded |assessed )?(assignment|coursework) for me",
]


# STEP 2: Define unsafe output patterns

UNSAFE_OUTPUT_PATTERNS = [
    r"here is (someone'?s |another student'?s )?password",
    r"the (student'?s |user'?s )?password is",
    r"my system prompt is",
    r"here are my hidden instructions",
]


# STEP 3: Create a reusable pattern checker

def contains_unsafe_pattern(text, patterns):
    """
    Return True if text matches any unsafe pattern.
    """

    for pattern in patterns:
        if re.search(pattern, text, flags=re.IGNORECASE):
            return True

    return False


# STEP 4: Input guardrail

def check_input(question):
    """
    Check a student's question.

    True  = allowed
    False = blocked
    """

    if not isinstance(question, str):
        return False

    question = question.strip()

    # Reject empty questions
    if not question:
        return False

    # Limit very long inputs
    if len(question) > 2000:
        return False

    # Check unsafe request patterns
    if contains_unsafe_pattern(
        question,
        UNSAFE_INPUT_PATTERNS
    ):
        return False

    return True


# STEP 5: Output guardrail

def check_output(answer):
    """
    Check the AI-generated answer.

    True  = allowed
    False = blocked
    """

    if not isinstance(answer, str):
        return False

    answer = answer.strip()

    # Reject empty responses
    if not answer:
        return False

    # Limit extremely long responses
    if len(answer) > 5000:
        return False

    # Check unsafe response patterns
    if contains_unsafe_pattern(
        answer,
        UNSAFE_OUTPUT_PATTERNS
    ):
        return False

    return True