#!/usr/bin/env python3
"""Add the clickable Figma prototype to the generated Postpartum Care file.

The design itself is produced by generate_figcraft_match.py. This script only
adds prototype flows and interactions, using FigCraft's native proto commands so
the .figcraft stays valid and the .fig export uses the same interaction model.

Run:
    python generate_figcraft_match.py
    python build_figma_prototype.py
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = ROOT / "postpartum-care.figcraft"
FIG = ROOT / "Postpartum Care - HTML Match.fig"
SCRIPT = ROOT / ".figma-prototype-commands.json"
TEMP = ROOT / ".postpartum-care-prototype.tmp.figcraft"
DEFAULT_CLI = (
    Path(os.environ["TEMP"])
    / "opencode"
    / "figcraft-0.19.0"
    / "figcraft-0.19.0-windows-x64-portable"
    / "figcraft-cli.exe"
)
CLI = Path(os.environ.get("FIGCRAFT_CLI", str(DEFAULT_CLI)))


LANDING = "01 - Landing Page"
BERANDA = "02 - Beranda"
MOOD = "03 - Mood Check-In"
JOURNAL = "04 - Daily Journal"
RELAX = "05 - Micro-Relaxation"
EDUKASI = "06 - Edukasi"
BANTUAN = "07 - Bantuan Profesional"
BANTUAN_QRIS = "07-1 - Bantuan QRIS"
BANTUAN_EWALLET = "07-2 - Bantuan E-Wallet"
BANTUAN_CARD = "07-3 - Bantuan Kartu"
METHODS = "07b - Metode Pembayaran"
CHECKOUT = "07c - Checkout Pembayaran"
CHECKOUT_QRIS = "07c-1 - Checkout QRIS"
CHECKOUT_EWALLET = "07c-2 - Checkout E-Wallet"
CHECKOUT_CARD = "07c-3 - Checkout Kartu"
SUCCESS = "07d - Pembayaran Berhasil"
SUCCESS_QRIS = "07d-1 - Pembayaran Berhasil QRIS"
SUCCESS_EWALLET = "07d-2 - Pembayaran Berhasil E-Wallet"
SUCCESS_CARD = "07d-3 - Pembayaran Berhasil Kartu"
PROFILE = "08 - Profil"
EDIT_PROFILE = "09 - Edit Profile Modal"
LOGIN = "10 - Login"
REGISTER = "11 - Register"
PRO_DASHBOARD = "12-1 - Dashboard Tenaga Medis"
PRO_REQUEST = "12 - Tenaga Medis"
PRO_SCHEDULE = "12-2 - Jadwal Tenaga Medis"
PRO_PROFILE = "12-3 - Profil Tenaga Medis"
PRO_DETAIL = "12b - Detail Permintaan"
DESIGN_SYSTEM = "00 - Design System"


NAV_TARGETS = {
    "Nav Beranda": BERANDA,
    "Nav Mood Check-In": MOOD,
    "Nav Daily Journal": JOURNAL,
    "Nav Micro-Relaxation": RELAX,
    "Nav Edukasi": EDUKASI,
    "Nav Bantuan Profesional": BANTUAN,
}

IBU_FRAMES = [
    BERANDA,
    MOOD,
    JOURNAL,
    RELAX,
    EDUKASI,
    BANTUAN,
    BANTUAN_QRIS,
    BANTUAN_EWALLET,
    BANTUAN_CARD,
    PROFILE,
]

PAYMENT_FRAMES = [
    (BANTUAN, "bank", CHECKOUT, SUCCESS),
    (BANTUAN_QRIS, "qris", CHECKOUT_QRIS, SUCCESS_QRIS),
    (BANTUAN_EWALLET, "ewallet", CHECKOUT_EWALLET, SUCCESS_EWALLET),
    (BANTUAN_CARD, "card", CHECKOUT_CARD, SUCCESS_CARD),
]

PAYMENT_TABS = {
    "bank": ("Payment Tab bank", BANTUAN),
    "qris": ("Payment Tab qris", BANTUAN_QRIS),
    "ewallet": ("Payment Tab ewallet", BANTUAN_EWALLET),
    "card": ("Payment Tab card", BANTUAN_CARD),
}

PRO_TABS = {
    "Tab Dashboard": PRO_DASHBOARD,
    "Tab Permintaan Konsultasi": PRO_REQUEST,
    "Tab Jadwal & Ketersediaan": PRO_SCHEDULE,
    "Tab Profil": PRO_PROFILE,
}


def load_doc(path: Path) -> dict:
    with zipfile.ZipFile(path) as archive:
        return json.loads(archive.read("document.json"))


class PrototypeBuilder:
    def __init__(self, doc: dict):
        self.doc = doc
        self.nodes = doc["nodes"]
        self.page_id = self.doc["current_page"]
        self.page = self.nodes[str(self.page_id)]
        self.top_frames: dict[str, int] = {}
        self.paths: dict[tuple[str, ...], int] = {}
        self.commands: list[dict] = []
        self.used_sources: set[int] = set()
        for frame_id in self.page["children"]:
            frame = self.nodes[str(frame_id)]
            self.top_frames[frame["name"]] = int(frame_id)
            self._walk(frame_id, ())
        self._clear_existing_prototype()

    def _walk(self, node_id: int, prefix: tuple[str, ...]) -> None:
        node = self.nodes[str(node_id)]
        path = prefix + (node["name"],)
        self.paths.setdefault(path, int(node_id))
        for child_id in node.get("children", []):
            self._walk(child_id, path)

    def _clear_existing_prototype(self) -> None:
        existing = [
            int(node_id)
            for node_id, node in self.nodes.items()
            if node.get("interactions")
        ]
        if existing:
            self.commands.append(
                {
                    "command": "proto.interaction.clear",
                    "params": {"ids": sorted(existing)},
                }
            )
        for flow in self.page.get("flows", []):
            self.commands.append(
                {"command": "proto.flow.remove", "params": {"start": flow["start"]}}
            )

    def frame(self, name: str) -> int:
        if name not in self.top_frames:
            raise KeyError("Unknown top-level frame: %s" % name)
        return self.top_frames[name]

    def resolve(self, frame: str, path: tuple[str, ...]) -> int:
        full = (frame,) + tuple(path)
        if full not in self.paths:
            raise KeyError("Cannot resolve layer: %s" % " / ".join(full))
        return self.paths[full]

    def has(self, frame: str, path: tuple[str, ...]) -> bool:
        return (frame,) + tuple(path) in self.paths

    def link(
        self,
        frame: str,
        path: tuple[str, ...],
        destination: str,
        *,
        transition: str = "dissolve",
        duration_ms: int = 220,
        scroll_to: tuple[str, ...] | None = None,
    ) -> None:
        source = self.resolve(frame, path)
        if source in self.used_sources:
            raise ValueError("Duplicate interaction source: %s" % (path,))
        self.used_sources.add(source)
        dest = self.frame(destination)
        self.commands.append(
            {
                "command": "proto.interaction.add",
                "params": {
                    "id": source,
                    "dest": dest,
                    "transition": {"type": transition},
                    "durationMs": duration_ms,
                    "easing": "easeInOut",
                },
            }
        )
        if scroll_to is not None:
            scroll_dest = self.resolve(destination, scroll_to)
            self.commands.append(
                {
                    "command": "proto.action.add",
                    "params": {
                        "id": source,
                        "index": 0,
                        "path": [1],
                        "action": {
                            "type": "scrollTo",
                            "dest": scroll_dest,
                        },
                    },
                }
            )

    def scroll(self, frame: str, path: tuple[str, ...],
               target: tuple[str, ...]) -> None:
        source = self.resolve(frame, path)
        if source in self.used_sources:
            raise ValueError("Duplicate interaction source: %s" % (path,))
        self.used_sources.add(source)
        dest = self.resolve(frame, target)
        self.commands.append(
            {
                "command": "proto.interaction.add",
                "params": {
                    "id": source,
                    "action": {
                        "type": "scrollTo",
                        "dest": dest,
                    },
                },
            }
        )

    def flow(self, name: str, start: str) -> None:
        self.commands.append(
            {
                "command": "proto.flow.add",
                "params": {"start": self.frame(start), "name": name},
            }
        )

    def write_script(self) -> None:
        SCRIPT.write_text(
            json.dumps(self.commands, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )


def add_links(proto: PrototypeBuilder) -> None:
    # Landing / public entry points
    proto.link(LANDING, ("Landing Nav", "Nav Login"), LOGIN)
    proto.link(LANDING, ("Landing Nav", "Nav Register"), REGISTER)
    proto.link(LANDING, ("Hero", "Hero Primary"), REGISTER)
    proto.link(LANDING, ("Hero", "Hero Secondary"), LOGIN)
    proto.link(LANDING, ("CTA", "CTA Band", "CTA Primary"), REGISTER)
    proto.link(LANDING, ("CTA", "CTA Band", "CTA Secondary"), LOGIN)
    proto.link(LANDING, ("Professional", "Professional Band", "CTA"), BANTUAN)
    proto.link(
        LANDING,
        ("Professional", "Professional Band", "Professional Card", "Pro CTA"),
        BANTUAN,
    )
    proto.link(LANDING, ("Footer", "Footer Link Pusat Bantuan"), BANTUAN)
    for name, target in (
        ("Nav Fitur", ("Features",)),
        ("Nav Cara Kerja", ("How It Works",)),
        ("Nav Profesional", ("Professional",)),
        ("Nav Cerita Ibu", ("Testimonials",)),
    ):
        proto.scroll(LANDING, ("Landing Nav", name), target)

    # Auth
    proto.link(LOGIN, ("Auth Form", "Submit Login"), BERANDA)
    proto.link(LOGIN, ("Auth Form", "Switch"), REGISTER)
    proto.link(LOGIN, ("Auth Form", "Demo Box", "Demo 0"), BERANDA)
    proto.link(LOGIN, ("Auth Form", "Demo Box", "Demo 1"), PRO_DASHBOARD)
    proto.link(LOGIN, ("App Header", "Logo Tile"), LANDING)
    proto.link(LOGIN, ("App Header", "Brand"), LANDING)
    proto.link(REGISTER, ("Register Form", "Submit Register"), BERANDA)
    proto.link(REGISTER, ("Register Form", "Switch"), LOGIN)
    proto.link(REGISTER, ("App Header", "Logo Tile"), LANDING)
    proto.link(REGISTER, ("App Header", "Brand"), LANDING)

    # Shared ibu header
    for frame in IBU_FRAMES:
        proto.link(frame, ("App Header", "Logo Tile"), BERANDA)
        proto.link(frame, ("App Header", "Brand"), BERANDA)
        if frame != PROFILE:
            proto.link(frame, ("App Header", "User Chip"), PROFILE)
        proto.link(frame, ("App Header", "Logout"), LOGIN)
        for nav_name, destination in NAV_TARGETS.items():
            if proto.has(frame, ("App Header", nav_name)):
                proto.link(frame, ("App Header", nav_name), destination)

    # Beranda
    proto.link(BERANDA, ("Quick 01", "Action"), MOOD)
    proto.link(BERANDA, ("Quick 02", "Action"), RELAX)
    proto.link(BERANDA, ("Quick 03", "Action"), JOURNAL)
    for index in range(3):
        proto.link(BERANDA, ("Article " + str(index),), EDUKASI)
    proto.link(BERANDA, ("See All",), EDUKASI)
    proto.link(BERANDA, ("Professional Banner", "CTA"), BANTUAN)

    # Mood and journal primary actions
    proto.link(MOOD, ("Mood Form", "Save Mood"), BERANDA)
    proto.link(JOURNAL, ("Journal Editor", "Save Journal"), BERANDA)
    proto.link(JOURNAL, ("Journal Editor", "Reset Journal"), JOURNAL)

    # Bantuan payment variants
    for frame, method, checkout, _success in PAYMENT_FRAMES:
        for key, (tab_name, destination) in PAYMENT_TABS.items():
            if proto.has(frame, ("Booking Form", tab_name)):
                proto.link(frame, ("Booking Form", tab_name), destination)
        proto.link(frame, ("Booking Form", "Payment Summary", "Pay CTA"), checkout)

    # Payment method showcase
    proto.link(METHODS, ("Back to Bantuan",), BANTUAN)
    proto.link(METHODS, ("Method bank",), BANTUAN)
    proto.link(METHODS, ("Method qris",), BANTUAN_QRIS)
    proto.link(METHODS, ("Method ewallet",), BANTUAN_EWALLET)
    proto.link(METHODS, ("Method card",), BANTUAN_CARD)

    # Checkout and success for each method
    for _frame, _method, checkout, success in PAYMENT_FRAMES:
        proto.link(checkout, ("Payment Modal", "Close"), BANTUAN)
        proto.link(checkout, ("Payment Modal", "Cancel"), BANTUAN)
        proto.link(checkout, ("Payment Modal", "Pay"), success)
        proto.link(
            success,
            ("Success Modal", "Done"),
            BANTUAN,
            scroll_to=("Booking Form", "Booking Status"),
        )

    # Profile and edit modal
    proto.link(PROFILE, ("Profile Summary", "Edit Profile"), EDIT_PROFILE)
    proto.link(PROFILE, ("Account Info", "Change"), EDIT_PROFILE)
    proto.link(EDIT_PROFILE, ("Modal Card", "Close"), PROFILE)
    proto.link(EDIT_PROFILE, ("Modal Card", "Cancel"), PROFILE)
    proto.link(EDIT_PROFILE, ("Modal Card", "Save"), PROFILE)

    # Tenaga medis header and tabs
    for frame in (PRO_DASHBOARD, PRO_REQUEST, PRO_SCHEDULE, PRO_PROFILE):
        proto.link(frame, ("Pro App Header", "Logo Tile"), PRO_DASHBOARD)
        proto.link(frame, ("Pro App Header", "Brand"), PRO_DASHBOARD)
        proto.link(frame, ("Pro App Header", "Pro User Chip"), PRO_PROFILE)
        proto.link(frame, ("Pro App Header", "Logout"), LOGIN)
        for tab_name, destination in PRO_TABS.items():
            if destination == frame:
                continue
            proto.link(frame, (tab_name,), destination)

    # Tenaga medis dashboard shortcuts
    proto.link(
        PRO_DASHBOARD,
        ("Dashboard Requests", "Dashboard See All"),
        PRO_REQUEST,
    )
    proto.link(
        PRO_DASHBOARD,
        ("Upcoming Sessions", "Dashboard Manage Schedule"),
        PRO_SCHEDULE,
    )

    # Request detail. The first request is the representative row; the other
    # rows stay static so the detail screen does not show the wrong patient.
    proto.link(PRO_REQUEST, ("Request Panel", "View 0"), PRO_DETAIL)
    proto.link(PRO_DETAIL, ("Request Modal", "Close"), PRO_REQUEST)
    proto.link(PRO_DETAIL, ("Request Modal", "Close Footer"), PRO_REQUEST)
    proto.link(PRO_DETAIL, ("Request Modal", "Confirm"), PRO_REQUEST)


def add_flows(proto: PrototypeBuilder) -> None:
    for name, start in (
        ("00 — Design System", DESIGN_SYSTEM),
        ("01 — Landing & Auth", LANDING),
        ("02 — Perjalanan Ibu", BERANDA),
        ("03 — Bantuan & Pembayaran", BANTUAN),
        ("04 — Panel Tenaga Medis", PRO_DASHBOARD),
        ("05 — Galeri Metode Pembayaran", METHODS),
    ):
        proto.flow(name, start)


def summarize(path: Path) -> tuple[int, int, int, int]:
    doc = load_doc(path)
    nodes = doc["nodes"]
    page = nodes[str(doc["current_page"])]
    frame_count = len(page.get("children", []))
    interaction_nodes = sum(1 for node in nodes.values() if node.get("interactions"))
    action_count = sum(
        len(interaction.get("actions", []))
        for node in nodes.values()
        for interaction in node.get("interactions", [])
    )
    flow_count = len(page.get("flows", []))
    return frame_count, interaction_nodes, action_count, flow_count


def run_cli(args: list[str]) -> None:
    print("+", " ".join(str(arg) for arg in args))
    result = subprocess.run(
        [str(CLI)] + args,
        cwd=ROOT,
        text=True,
        capture_output=True,
    )
    if result.stdout.strip():
        print(result.stdout.strip())
    if result.stderr.strip():
        print(result.stderr.strip(), file=sys.stderr)
    if result.returncode != 0:
        raise SystemExit("figcraft-cli failed with exit code %s" % result.returncode)


def main() -> None:
    if not BASE.exists():
        raise SystemExit("Missing %s. Run generate_figcraft_match.py first." % BASE)
    if not CLI.exists():
        raise SystemExit(
            "figcraft-cli not found at %s. Set FIGCRAFT_CLI to the executable." % CLI
        )

    doc = load_doc(BASE)
    proto = PrototypeBuilder(doc)
    add_links(proto)
    add_flows(proto)
    proto.write_script()
    print("Prepared %d prototype commands for %d frames." % (
        len(proto.commands), len(proto.top_frames)
    ))

    run_cli(
        [
            "run",
            str(SCRIPT),
            "--in",
            str(BASE),
            "--out",
            str(TEMP),
        ]
    )
    os.replace(TEMP, BASE)
    run_cli(
        [
            "export",
            str(BASE),
            "-o",
            str(FIG),
            "--format",
            "fig",
        ]
    )

    frames, interaction_nodes, actions, flows = summarize(BASE)
    print(
        "Prototype ready: %d frames, %d interaction nodes, %d actions, %d flows."
        % (frames, interaction_nodes, actions, flows)
    )
    print("Figma file:", FIG)


if __name__ == "__main__":
    main()
