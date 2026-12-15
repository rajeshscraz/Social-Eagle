import math
import streamlit as st

st.set_page_config(
    page_title="Calculator Studio",
    page_icon="🧮",
    layout="centered",
)

st.markdown(
    """
    <style>
        .block-container {
            max-width: 440px;
            padding-top: 2rem;
            padding-bottom: 2.5rem;
        }
        .calc-header {
            text-align: center;
            margin-bottom: 1rem;
        }
        .calc-header h1 {
            font-size: 1.75rem;
            font-weight: 700;
            margin-bottom: 0.2rem;
        }
        .calc-header p {
            color: #6b7280;
            font-size: 0.9rem;
            margin: 0;
        }
        .calc-display {
            background: linear-gradient(135deg, #111827 0%, #1f2937 100%);
            color: #f9fafb;
            border-radius: 16px;
            padding: 1.1rem 1.35rem;
            margin-bottom: 1rem;
            box-shadow: 0 10px 25px rgba(17, 24, 39, 0.14);
            border: 1px solid rgba(255, 255, 255, 0.08);
        }
        .calc-expr {
            font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
            font-size: 0.88rem;
            color: #9ca3af;
            min-height: 1.25rem;
            text-align: right;
            overflow-x: auto;
            white-space: nowrap;
        }
        .calc-value {
            font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
            font-size: 2.1rem;
            font-weight: 700;
            text-align: right;
            margin-top: 0.25rem;
            overflow-x: auto;
            white-space: nowrap;
        }
        .calc-error {
            color: #f87171;
            font-size: 1.25rem;
        }
        div[data-testid="stButton"] > button {
            width: 100%;
            height: 3.15rem;
            border-radius: 12px;
            font-weight: 600;
            font-size: 1.05rem;
            border: 1px solid rgba(107, 114, 128, 0.22);
            transition: transform 0.08s ease, box-shadow 0.12s ease;
        }
        div[data-testid="stButton"] > button:active {
            transform: scale(0.97);
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def format_num(val: float) -> str:
    if not math.isfinite(val):
        return "Undefined"
    rounded = round(val, 10)
    if rounded == 0:
        return "0"
    if rounded.is_integer():
        return str(int(rounded))
    return f"{rounded:g}"


def apply_operation(left: float, op: str, right: float) -> float:
    if op == "+":
        return left + right
    if op == "-":
        return left - right
    if op == "×":
        return left * right
    if op == "÷":
        if right == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return left / right
    if op == "^":
        return left**right
    raise ValueError(f"Unknown operator: {op}")


def init_state() -> None:
    defaults = {
        "current": "0",
        "prev": None,
        "op": None,
        "expr": "",
        "entering_new_operand": False,
        "error": None,
        "history": [],
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def clear_all() -> None:
    st.session_state.current = "0"
    st.session_state.prev = None
    st.session_state.op = None
    st.session_state.expr = ""
    st.session_state.entering_new_operand = False
    st.session_state.error = None


def backspace() -> None:
    st.session_state.error = None
    if st.session_state.entering_new_operand:
        st.session_state.current = "0"
        st.session_state.entering_new_operand = False
        return
    curr = st.session_state.current
    if len(curr) <= 1 or (len(curr) == 2 and curr.startswith("-")):
        st.session_state.current = "0"
    else:
        st.session_state.current = curr[:-1]


def press_digit(digit: str) -> None:
    st.session_state.error = None
    if st.session_state.entering_new_operand or st.session_state.current == "0":
        st.session_state.current = digit
        st.session_state.entering_new_operand = False
    else:
        st.session_state.current += digit


def press_decimal() -> None:
    st.session_state.error = None
    if st.session_state.entering_new_operand:
        st.session_state.current = "0."
        st.session_state.entering_new_operand = False
        return
    if "." not in st.session_state.current:
        st.session_state.current += "."


def toggle_sign() -> None:
    st.session_state.error = None
    curr = st.session_state.current
    if curr == "0":
        return
    st.session_state.current = curr[1:] if curr.startswith("-") else "-" + curr


def press_percent() -> None:
    st.session_state.error = None
    try:
        val = float(st.session_state.current) / 100.0
        st.session_state.current = format_num(val)
    except ValueError:
        st.session_state.error = "Invalid number"


def press_operator(next_op: str) -> None:
    st.session_state.error = None
    try:
        curr_val = float(st.session_state.current)
    except ValueError:
        st.session_state.error = "Invalid number"
        return

    if (
        st.session_state.prev is not None
        and st.session_state.op is not None
        and not st.session_state.entering_new_operand
    ):
        try:
            result = apply_operation(st.session_state.prev, st.session_state.op, curr_val)
            st.session_state.prev = result
            st.session_state.current = format_num(result)
            st.session_state.expr = f"{format_num(result)} {next_op}"
        except (ZeroDivisionError, OverflowError, ValueError) as exc:
            st.session_state.error = str(exc)
            return
    else:
        st.session_state.prev = curr_val
        st.session_state.expr = f"{format_num(curr_val)} {next_op}"

    st.session_state.op = next_op
    st.session_state.entering_new_operand = True


def press_equals() -> None:
    st.session_state.error = None
    if st.session_state.prev is None or st.session_state.op is None:
        return

    try:
        right_val = float(st.session_state.current)
        left_val = st.session_state.prev
        op = st.session_state.op
        result = apply_operation(left_val, op, right_val)
        formatted_res = format_num(result)
        full_expr = f"{format_num(left_val)} {op} {format_num(right_val)}"

        st.session_state.history.insert(0, f"{full_expr} = {formatted_res}")
        st.session_state.history = st.session_state.history[:10]

        st.session_state.expr = f"{full_expr} ="
        st.session_state.current = formatted_res
        st.session_state.prev = None
        st.session_state.op = None
        st.session_state.entering_new_operand = True
    except (ZeroDivisionError, OverflowError, ValueError) as exc:
        st.session_state.error = str(exc)


def clear_history() -> None:
    st.session_state.history = []


init_state()

st.markdown(
    """
    <div class="calc-header">
        <h1>Calculator Studio</h1>
        <p>Clean arithmetic with live expression &amp; history</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if st.session_state.error:
    display_html = f'<div class="calc-value calc-error">{st.session_state.error}</div>'
else:
    display_html = f'<div class="calc-value">{st.session_state.current}</div>'

st.markdown(
    f"""
    <div class="calc-display">
        <div class="calc-expr">{st.session_state.expr}</div>
        {display_html}
    </div>
    """,
    unsafe_allow_html=True,
)

rows = [
    [
        ("AC", "secondary", clear_all, ()),
        ("⌫", "secondary", backspace, ()),
        ("%", "secondary", press_percent, ()),
        ("÷", "primary", press_operator, ("÷",)),
    ],
    [
        ("7", "secondary", press_digit, ("7",)),
        ("8", "secondary", press_digit, ("8",)),
        ("9", "secondary", press_digit, ("9",)),
        ("×", "primary", press_operator, ("×",)),
    ],
    [
        ("4", "secondary", press_digit, ("4",)),
        ("5", "secondary", press_digit, ("5",)),
        ("6", "secondary", press_digit, ("6",)),
        ("-", "primary", press_operator, ("-",)),
    ],
    [
        ("1", "secondary", press_digit, ("1",)),
        ("2", "secondary", press_digit, ("2",)),
        ("3", "secondary", press_digit, ("3",)),
        ("+", "primary", press_operator, ("+",)),
    ],
    [
        ("+/-", "secondary", toggle_sign, ()),
        ("0", "secondary", press_digit, ("0",)),
        (".", "secondary", press_decimal, ()),
        ("=", "primary", press_equals, ()),
    ],
]

for r_idx, row in enumerate(rows):
    cols = st.columns(4, gap="small")
    for c_idx, (label, btn_type, callback, args) in enumerate(row):
        with cols[c_idx]:
            st.button(
                label,
                key=f"btn_{r_idx}_{c_idx}_{label}",
                type=btn_type,
                on_click=callback,
                args=args,
                use_container_width=True,
            )

st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)
extra_cols = st.columns([1, 1], gap="small")
with extra_cols[0]:
    st.button(
        "xʸ Power",
        key="btn_power",
        on_click=press_operator,
        args=("^",),
        use_container_width=True,
    )
with extra_cols[1]:
    st.button(
        "Clear History",
        key="btn_clear_hist",
        on_click=clear_history,
        use_container_width=True,
    )

with st.expander("Recent Calculations", expanded=bool(st.session_state.history)):
    if st.session_state.history:
        for item in st.session_state.history:
            st.caption(item)
    else:
        st.caption("No calculations yet.")