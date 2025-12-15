from __future__ import annotations

import numpy as np
import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical, Container
from textual.widgets import Header, Footer, Static, Input, Button, DataTable
from textual import on


# ------------------------------
# Data + ML
# ------------------------------

def extrair_numero(valor):
    try:
        return float(valor)
    except Exception:
        import re
        nums = re.findall(r"\d+", str(valor))
        return float(nums[0]) if nums else np.nan


def carregar_e_treinar(csv_path: Path):
    df = pd.read_csv(csv_path)

    pokemon = df.copy()
    cols_rm = ["name", "japanese_name", "classfication", "abilities"]
    pokemon.drop(columns=[c for c in cols_rm if c in pokemon.columns], inplace=True)

    if "capture_rate" in pokemon.columns:
        pokemon["capture_rate"] = pokemon["capture_rate"].apply(extrair_numero)

    num_cols = pokemon.select_dtypes(include=["int64", "float64"]).columns
    cat_cols = pokemon.select_dtypes(include=["object"]).columns

    for col in num_cols:
        pokemon[col] = pokemon[col].fillna(pokemon[col].median())

    for col in cat_cols:
        moda = pokemon[col].mode()
        if not moda.empty:
            pokemon[col] = pokemon[col].fillna(moda[0])

    y = pokemon["generation"]
    X = pokemon.drop(columns=["generation"])
    X = pd.get_dummies(X, columns=["type1", "type2"], drop_first=True)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, stratify=y, random_state=42
    )

    tree = DecisionTreeClassifier(max_depth=10, random_state=42).fit(X_train, y_train)
    forest = RandomForestClassifier(n_estimators=300, random_state=42).fit(X_train, y_train)

    scaler = StandardScaler()
    X_train_s = scaler.fit_transform(X_train)
    X_test_s = scaler.transform(X_test)

    mlp = MLPClassifier(
        hidden_layer_sizes=(128, 64),
        activation="relu",
        max_iter=1500,
        solver="adam",
        random_state=42,
    ).fit(X_train_s, y_train)

    accs = {
        "Decision Tree": float(accuracy_score(y_test, tree.predict(X_test))),
        "Random Forest": float(accuracy_score(y_test, forest.predict(X_test))),
        "MLP": float(accuracy_score(y_test, mlp.predict(X_test_s))),
    }

    models = {"tree": tree, "forest": forest, "mlp": mlp, "scaler": scaler}

    name_to_idx = {
        str(n).strip().lower(): int(i)
        for i, n in zip(df.index, df["name"])
        if pd.notna(n)
    }

    return df, X, accs, models, name_to_idx


# ------------------------------
# UI Theme: light pink background + soft yellow surfaces + blue borders
# ------------------------------

PALETTE_CSS = """
Screen {
    background: #FFF7FB;   /* very light pink */
    color: #1F2937;
}

Header {
    background: #FFFBEA;   /* soft yellow */
    color: #111827;
}

Footer {
    background: #FFFBEA;
    color: #111827;
}

#sidebar {
    width: 32;
    min-width: 28;
    background: #FFFBEA;               /* yellow surface */
    border: round #7FA6E6;             /* blue border */
    padding: 1 2;
}

#brand {
    height: 2;
    content-align: left middle;
    text-style: bold;
    color: #111827;
}

#tagline {
    height: 2;
    content-align: left middle;
    color: #475569;
}

#actions {
    margin-top: 1;
    height: auto;
}

Button {
    width: 100%;
    margin: 0 0 1 0;
    border: round #7FA6E6;             /* blue border */
    background: #FFF1F7;               /* very light pink */
    color: #111827;
}

Button:hover {
    background: #FFE8F2;
}

#btn_quit {
    background: #FFF2E5;               /* warm/soft */
    border: round #7FA6E6;
}

#hint {
    margin-top: 1;
    color: #64748B;
}

#main {
    background: #FFFFFF;
    border: round #7FA6E6;             /* blue border */
    padding: 1 2;
}

#topbar {
    height: auto;
    margin-bottom: 1;
}

Input {
    width: 1fr;
    border: round #CBD5E1;
    background: #FFFFFF;
    color: #111827;
}

#go {
    width: 12;
    margin-left: 1;
    border: round #7FA6E6;
    background: #FFFBEA;               /* yellow button */
}

#go:hover {
    background: #FFF6C9;
}

#card {
    background: #FFFBEA;               /* yellow surface */
    border: round #7FA6E6;             /* blue border */
    padding: 1 2;
    height: auto;
}

#card_title {
    text-style: bold;
    color: #111827;
    height: 1;
}

#card_body {
    color: #111827;
    height: auto;
    margin-top: 1;
}

DataTable {
    margin-top: 1;
    border: round #CBD5E1;
    background: #FFFFFF;
}
"""


class PokedexTUI(App):
    CSS = PALETTE_CSS
    BINDINGS = [
        ("q", "quit", "Quit"),
        ("r", "random", "Random"),
        ("s", "focus_search", "Search"),
        ("enter", "run_search", "Run search"),
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        base = Path(__file__).resolve().parent
        csv_path = base / "pokemon.csv"
        self.df, self.X, self.accs, self.models, self.name_to_idx = carregar_e_treinar(csv_path)

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)

        with Horizontal():
            with Vertical(id="sidebar"):
                yield Static("Pokedex ML", id="brand")
                yield Static("pastel ui (yellow/blue + light pink)", id="tagline")

                with Container(id="actions"):
                    yield Button("Random pokemon", id="btn_random")
                    yield Button("Search by name", id="btn_search")
                    yield Button("Model scores", id="btn_scores")
                    yield Button("Quit", id="btn_quit")

                yield Static("Keys: r random • s search • enter search • q quit", id="hint")

            with Vertical(id="main"):
                with Horizontal(id="topbar"):
                    yield Input(placeholder="Type a pokemon name...", id="search_input")
                    yield Button("Search", id="go")

                with Container(id="card"):
                    yield Static("Welcome", id="card_title")
                    yield Static("", id="card_body")

                yield DataTable(id="table")

        yield Footer()

    def on_mount(self) -> None:
        self._set_card("Welcome", self._welcome_text())

        table = self.query_one("#table", DataTable)
        table.add_columns("Model", "Value", "Note")
        table.zebra_stripes = True

        self._show_scores_table()
        self.query_one("#search_input", Input).focus()

    # ----- helpers -----

    def _welcome_text(self) -> str:
        lines = "\n".join([f"{k}: {v:.3f}" for k, v in self.accs.items()])
        return (
            "Use the sidebar buttons or keyboard shortcuts.\n"
            "Search and predictions update the table below.\n\n"
            "Current split (70/30) accuracies:\n"
            f"{lines}"
        )

    def _set_card(self, title: str, body: str) -> None:
        self.query_one("#card_title", Static).update(title)
        self.query_one("#card_body", Static).update(body)

    def _set_table_rows(self, rows: list[tuple[str, str, str]]) -> None:
        table = self.query_one("#table", DataTable)
        table.clear()
        for a, b, c in rows:
            table.add_row(str(a), str(b), str(c))

    def _predict_at_index(self, idx: int):
        sample = self.X.iloc[idx:idx + 1]
        sample_scaled = self.models["scaler"].transform(sample)

        dt = int(self.models["tree"].predict(sample)[0])
        rf = int(self.models["forest"].predict(sample)[0])
        mlp = int(self.models["mlp"].predict(sample_scaled)[0])

        real = int(self.df.loc[idx, "generation"])
        return real, dt, rf, mlp

    def _render_result(self, idx: int) -> None:
        row = self.df.loc[idx]
        real, dt, rf, mlp = self._predict_at_index(idx)

        def ok(p): return "correct" if p == real else "wrong"

        self._set_card(
            f"{row['name']}",
            f"Type: {row['type1']} / {row['type2']}\nTrue generation: {real}",
        )

        self._set_table_rows([
            ("Decision Tree", dt, ok(dt)),
            ("Random Forest", rf, ok(rf)),
            ("MLP", mlp, ok(mlp)),
        ])

    def _show_scores_table(self) -> None:
        self._set_card("Model scores", "Accuracies on the current 70/30 split.")
        self._set_table_rows([(k, f"{v:.3f}", "") for k, v in self.accs.items()])

    # ----- actions -----

    def action_quit(self) -> None:
        self.exit()

    def action_random(self) -> None:
        idx = int(np.random.randint(0, len(self.df)))
        self._render_result(idx)

    def action_focus_search(self) -> None:
        self.query_one("#search_input", Input).focus()
        self._set_card("Search", "Type a name and press Enter (or click Search).")

    def action_run_search(self) -> None:
        self._do_search()

    # ----- events -----

    @on(Button.Pressed, "#btn_random")
    def _btn_random(self) -> None:
        self.action_random()

    @on(Button.Pressed, "#btn_search")
    def _btn_search(self) -> None:
        self.action_focus_search()

    @on(Button.Pressed, "#btn_scores")
    def _btn_scores(self) -> None:
        self._show_scores_table()

    @on(Button.Pressed, "#btn_quit")
    def _btn_quit(self) -> None:
        self.exit()

    @on(Button.Pressed, "#go")
    def _go(self) -> None:
        self._do_search()

    @on(Input.Submitted, "#search_input")
    def _enter_search(self) -> None:
        self._do_search()

    def _do_search(self) -> None:
        name = self.query_one("#search_input", Input).value.strip().lower()
        if not name:
            self._set_card("Search", "Type a name first.")
            self._set_table_rows([])
            return

        idx = self.name_to_idx.get(name)
        if idx is None:
            # fallback: substring
            candidates = [k for k in self.name_to_idx.keys() if name in k]
            if candidates:
                best = sorted(candidates, key=len)[0]
                idx = self.name_to_idx[best]
                self._set_card("Search", f"No exact match. Using: {best}")
                self._render_result(idx)
                return

            self._set_card("Search", "Not found. Try another spelling.")
            self._set_table_rows([])
            return

        self._render_result(idx)


if __name__ == "__main__":
    PokedexTUI().run()