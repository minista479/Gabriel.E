import flet as ft
import json
import os
import re
import urllib.parse
from datetime import datetime

from flet_video import MaterialVideoControls, Video, VideoMedia
from flet_pdfview import PdfColumn

# ── Profile ───────────────────────────────────────────────────────────────────
PROFILE_NAME     = "Gabriel.E"
PROFILE_ROLE     = "Offline Data Engineer & Local Storage Specialist"
PROFILE_STUDENT  = "Student ID: 224110411"
PROFILE_COURSE   = "Computer Programming I — Individual Assessment Portfolio"
PROFILE_EMAIL    = "gabrielericksen8@gmail.com"
PROFILE_GITHUB   = "https://github.com/minista479"
PROFILE_LINKEDIN = "https://www.linkedin.com/"
DEMO_VIDEO_FILE  = "contibution.vid .mp4"
DEMO_VIDEO_LABEL = DEMO_VIDEO_FILE

# ── Palette  (UNAM official: navy + academic gold) ───────────────────────────
BG         = "#001228"
COPPER     = "#C8A84B"
GOLD       = "#E8C96E"
GREEN      = "#4A9B8E"
CYAN       = "#7BB8D4"
BROWN_HERO = "#001F4D"
CREAM_TEXT = "#F0EDE6"
GOLD_BADGE = "#C8A84B"
PAGE_BG    = "#000E24"
CARD_BG    = "#001533"
CARD_BORDER= "#0D3060"

ANIM_CSS = """
<style>
@keyframes fadeUp {
  from { opacity: 0; transform: translateY(28px); }
  to   { opacity: 1; transform: translateY(0); }
}
flet-app > div > div > div {
  animation: fadeUp 0.55s cubic-bezier(0.22,1,0.36,1) both;
}
</style>
"""


def main(page: ft.Page):
    # ── base path ──────────────────────────────────────────────────────────
    BASE = os.path.dirname(os.path.abspath(__file__))

    def local_url(path: str) -> str:
        filename = os.path.basename(path)
        return f"/{urllib.parse.quote(filename)}"

    def cert_path(filename: str) -> str:
        return os.path.join(BASE, "assets", filename)

    def video_resource(filename: str) -> str:
        path = cert_path(filename)
        if getattr(page, "web", False):
            return local_url(path)
        return path

    def launch(url: str):
        if url.startswith("http://") or url.startswith("https://"):
            page.launch_url(url, web_popup_window_name=ft.UrlTarget.BLANK)
            return
        if os.path.exists(url):
            try:
                os.startfile(url)
            except Exception:
                page.launch_url(url, web_popup_window_name=ft.UrlTarget.BLANK)
            return
        page.launch_url(url, web_popup_window_name=ft.UrlTarget.BLANK)

    def preview_certificate(pdf_path: str, title: str):
        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text(title, color=CREAM_TEXT, weight=ft.FontWeight.W_700),
            content=ft.Container(
                width=980,
                height=720,
                padding=0,
                content=PdfColumn(
                    src=pdf_path,
                    expand=True,
                    dpi=180,
                    enable_zoom=True,
                    fitImage=ft.BoxFit.CONTAIN,
                ),
            ),
            actions=[
                ft.TextButton(
                    "Close",
                    on_click=lambda _: setattr(dialog, "open", False) or page.update(),
                )
            ],
            actions_alignment=ft.MainAxisAlignment.END,
            bgcolor=CARD_BG,
            inset_padding=20,
        )
        page.overlay.append(dialog)
        dialog.open = True
        page.update()

    def img(filename: str, width=None, height=None,
            fit=ft.BoxFit.COVER, **kwargs):
        return ft.Image(src=filename, width=width, height=height,
                        fit=fit, **kwargs)

    def demo_video_player(width=1060, height=640):
        return Video(
            playlist=[
                VideoMedia(video_resource(DEMO_VIDEO_FILE))
            ],
            title=DEMO_VIDEO_LABEL,
            width=width,
            height=height,
            fit=ft.BoxFit.CONTAIN,
            fill_color="#050A12",
            autoplay=False,
            controls=MaterialVideoControls(),
        )

    def preview_demo_video(_=None):
        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text(
                DEMO_VIDEO_LABEL,
                color=CREAM_TEXT,
                weight=ft.FontWeight.W_700,
            ),
            content=ft.Container(
                width=980,
                height=620,
                padding=0,
                border_radius=8,
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                content=demo_video_player(width=980, height=620),
            ),
            actions=[
                ft.TextButton(
                    "Close",
                    on_click=lambda _: setattr(dialog, "open", False) or page.update(),
                )
            ],
            actions_alignment=ft.MainAxisAlignment.END,
            bgcolor=CARD_BG,
            inset_padding=20,
        )
        page.overlay.append(dialog)
        dialog.open = True
        page.update()

    page.title             = f"{PROFILE_NAME} Portfolio"
    page.theme_mode        = ft.ThemeMode.DARK
    page.theme             = ft.Theme(color_scheme_seed=COPPER)
    page.bgcolor           = PAGE_BG
    page.padding           = 0
    page.spacing           = 0
    page.scroll            = ft.ScrollMode.AUTO
    page.window.min_width  = 1000
    page.window.min_height = 720

    try:
        page.overlay.append(
            ft.Container(content=ft.Html(ANIM_CSS), visible=True, width=0, height=0)
        )
    except Exception:
        pass

    active_key = "home"

    def snack(message: str):
        page.snack_bar = ft.SnackBar(ft.Text(message), open=True)
        page.update()

    def card(content, width=None):
        return ft.Container(
            content=content, width=width, padding=26, border_radius=10,
            bgcolor=CARD_BG, border=ft.Border.all(1, CARD_BORDER),
            animate_opacity=ft.Animation(400, ft.AnimationCurve.EASE_OUT),
        )

    def heading(title: str, subtitle: str):
        return ft.Column(
            [
                ft.Text(title, size=44, weight=ft.FontWeight.W_800, color=CREAM_TEXT,
                        text_align=ft.TextAlign.CENTER),
                ft.Container(width=110, height=5, bgcolor=COPPER, border_radius=2),
                ft.Text(subtitle, size=20,
                        color=ft.Colors.with_opacity(0.65, CREAM_TEXT),
                        text_align=ft.TextAlign.CENTER),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10,
        )

    def shell(content):
        return ft.Container(
            expand=True, bgcolor=PAGE_BG,
            padding=ft.Padding(left=40, right=40, top=42, bottom=42),
            content=ft.Column(
                [content],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER, spacing=0,
            ),
            animate_opacity=ft.Animation(350, ft.AnimationCurve.EASE_OUT),
        )

    def open_project(name: str):
        snack(f"{name} — full write-up coming soon.")

    LOG_FILE = os.path.join(BASE, "contact_messages.json")

    def _load_messages() -> list:
        try:
            if os.path.exists(LOG_FILE):
                with open(LOG_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
        except Exception:
            pass
        return []

    def _save_message(entry: dict):
        msgs = _load_messages()
        msgs.append(entry)
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            json.dump(msgs, f, indent=2, ensure_ascii=False)

    def _valid_email(addr: str) -> bool:
        return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", addr.strip()))

    def _mailto_url(sender_name: str, sender_email: str, body: str) -> str:
        subject = f"Portfolio contact from {sender_name}"
        params  = urllib.parse.urlencode(
            {"subject": subject, "body": body, "reply-to": sender_email},
            quote_via=urllib.parse.quote,
        )
        return f"mailto:{PROFILE_EMAIL}?{params}"

    def contact_submit(_):
        name    = (name_field.value    or "").strip()
        email   = (email_field.value   or "").strip()
        message = (message_field.value or "").strip()
        if not name:
            snack("Please enter your name."); return
        if not email or not _valid_email(email):
            snack("Please enter a valid email address."); return
        if not message:
            snack("Please write a message."); return
        entry = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "name": name, "email": email, "message": message,
        }
        try:
            _save_message(entry)
        except Exception as exc:
            snack(f"Could not save message locally: {exc}"); return
        launch(_mailto_url(name, email, message))
        _refresh_inbox()
        snack(f"Thanks, {name}! Your email client should open now.")
        name_field.value = email_field.value = message_field.value = ""
        page.update()

    # ── data ──────────────────────────────────────────────────────────────────
    skills = [
        ("Python",            "Data processing, automation, and engineering apps.",
         ft.Icons.TERMINAL,        CYAN),
        ("Flet",              "Interactive desktop interfaces built with Python.",
         ft.Icons.WEB_ASSET,       COPPER),
        ("MATLAB",            "Engineering calculations, plots, and simulations.",
         ft.Icons.AUTO_GRAPH,      GOLD),
        ("HTML / CSS",        "Responsive layouts and visual presentation.",
         ft.Icons.DESIGN_SERVICES, GREEN),
        ("Materials Science", "Phase diagrams, heat treatment, corrosion, and properties.",
         ft.Icons.SCIENCE,         COPPER),
        ("GitHub",            "Version control and project publishing.",
         ft.Icons.CODE,            CYAN),
    ]

    projects = [
        (
            "MineShield APK",
            "A mining-focused mobile application built by a 19-member team to support safety "
            "awareness, hazard reporting, fall detection, SOS alerts, and offline sync in "
            "underground mining environments.",
            ft.Icons.SECURITY, COPPER, "Mobile Application",
            ["Android", "React Native", "Firebase", "Expo"],
            cert_path("MineShield.apk"),
        ),
        (
            "Engineering Calculator",
            "Calculator built for quick technical calculations and clean input/output flow.",
            ft.Icons.CALCULATE, CYAN, "Desktop Tool", ["MATLAB", "Flet"], None,
        ),
    ]

    certificates = [
        ("Calculations with Vectors and Matrices",
         "Vector and matrix operations for engineering problems.",
         cert_path("Calculations with Vectors and Matrices.pdf")),
        ("Core MATLAB Skills",
         "Learning path — all 5 modules completed at 100%.",
         cert_path("Core Matlab skills.pdf")),
        ("Explore Data with MATLAB Plots",
         "Data visualisation, plotting, and chart customisation.",
         cert_path("Explore Data with Matlab Plots.pdf")),
        ("Make and Manipulate Matrices",
         "Matrix construction and manipulation techniques.",
         cert_path("Make and Manipulate Matrices.pdf")),
        ("MATLAB Desktop Tools & Troubleshooting Scripts",
         "Debugging, live scripts, & the MATLAB desktop environment.",
         cert_path("Matlab Desktop Tools and Troubleshooting Scripts.pdf")),
        ("MATLAB Onramp",
         "Foundational scripting and variable handling — completed at 100%.",
         cert_path("matlab onramp.pdf")),
    ]

    timeline = [
        ("Weeks 5-6",
         "Researched AsyncStorage and mapped how Mineshield could keep key data available offline."),
        ("Weeks 7-8",
         "Built the offline queue flow so actions could be saved locally before network sync."),
        ("Weeks 9-10",
         "Tested airplane-mode behaviour and refined recovery paths for unreliable field connectivity."),
        ("Final Week",
         "Delivered offlineService.js, the useOfflineSync hook, and documentation for the offline sync work."),
    ]

    # ════════════════════════════════════════════════════════════════════════
    # HOME PAGE
    # ════════════════════════════════════════════════════════════════════════
    home_page = ft.Container(
        bgcolor=BROWN_HERO, expand=True, padding=0,
        animate_opacity=ft.Animation(400, ft.AnimationCurve.EASE_OUT),
        content=ft.Column(
            [
                ft.Container(
                    padding=ft.Padding(left=60, right=60, top=32, bottom=24),
                    content=ft.ResponsiveRow(
                        [
                            ft.Container(
                                col={"sm": 12, "md": 7},
                                content=ft.Column(
                                    [
                                        ft.Text(
                                            "Welcome to\nthe making\nof an engineer.",
                                            size=42,
                                            weight=ft.FontWeight.W_300,
                                            color=CREAM_TEXT,
                                            no_wrap=False,
                                            overflow=ft.TextOverflow.VISIBLE,
                                        ),
                                        ft.Container(
                                            width=80, height=4,
                                            bgcolor=COPPER, border_radius=2,
                                        ),
                                        ft.Container(
                                            padding=ft.Padding(
                                                left=18, right=18, top=7, bottom=7),
                                            border_radius=24,
                                            border=ft.Border.all(
                                                1, ft.Colors.with_opacity(
                                                    0.45, GOLD_BADGE)),
                                            content=ft.Text(
                                                "Metallurgical Engineering  ·  UNAM JEDS",
                                                size=13, color=CREAM_TEXT,
                                                weight=ft.FontWeight.W_400),
                                        ),
                                        ft.Row(
                                            [
                                                ft.Text("Python", size=13,
                                                        color=ft.Colors.with_opacity(
                                                            0.55, CREAM_TEXT)),
                                                ft.Text("·", size=13,
                                                        color=ft.Colors.with_opacity(
                                                            0.30, GOLD_BADGE)),
                                                ft.Text("MATLAB", size=13,
                                                        color=ft.Colors.with_opacity(
                                                            0.55, CREAM_TEXT)),
                                                ft.Text("·", size=13,
                                                        color=ft.Colors.with_opacity(
                                                            0.30, GOLD_BADGE)),
                                                ft.Text("Offline Systems(in Mineshield App)", size=13,
                                                        color=ft.Colors.with_opacity(
                                                            0.55, CREAM_TEXT)),
                                            ],
                                            spacing=8, wrap=True,
                                        ),
                                        ft.TextButton(
                                            content=ft.Row(
                                                [
                                                    ft.Text(
                                                        "↳  See my work", size=16,
                                                        color=ft.Colors.with_opacity(
                                                            0.75, CREAM_TEXT),
                                                        weight=ft.FontWeight.W_400,
                                                    )
                                                ],
                                                tight=True,
                                            ),
                                            on_click=lambda _: show_page("projects"),
                                            style=ft.ButtonStyle(
                                                overlay_color=ft.Colors.with_opacity(
                                                    0.06, GOLD_BADGE),
                                                padding=ft.Padding(0, 0, 0, 0),
                                            ),
                                        ),
                                    ],
                                    spacing=10,
                                ),
                            ),
                            ft.Container(
                                col={"sm": 12, "md": 5},
                                alignment=ft.Alignment(0.5, 0),
                                content=ft.Container(
                                    width=250, height=450,
                                    border_radius=ft.BorderRadius(
                                        top_left=125, top_right=125,
                                        bottom_left=125, bottom_right=125),
                                    border=ft.Border.all(
                                        2, ft.Colors.with_opacity(0.55, GOLD_BADGE)),
                                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                                    content=img("my_picture.jpeg",
                                                width=250, height=450),
                                ),
                            ),
                        ],
                        spacing=0, run_spacing=24, columns=12,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                ),
                ft.Container(
                    padding=ft.Padding(left=60, right=60, top=0, bottom=24),
                    content=ft.Row(
                        [
                            ft.Container(
                                padding=ft.Padding(
                                    left=14, right=14, top=10, bottom=10),
                                border_radius=10,
                                border=ft.Border.all(
                                    1, ft.Colors.with_opacity(0.22, CYAN)),
                                bgcolor=ft.Colors.with_opacity(0.08, CYAN),
                                tooltip="Python — view Skills",
                                on_click=lambda _: show_page("skills"),
                                content=ft.Column(
                                    [
                                        ft.Container(
                                            width=52, height=52,
                                            border_radius=10,
                                            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                                            content=img(
                                                "python_logo.jpeg",
                                                width=52, height=52,
                                                fit=ft.BoxFit.CONTAIN,
                                            ),
                                        ),
                                        ft.Text(
                                            "Python", size=12,
                                            color=ft.Colors.with_opacity(
                                                0.60, CREAM_TEXT),
                                            weight=ft.FontWeight.W_600,
                                        ),
                                    ],
                                    spacing=6,
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                ),
                            ),
                            ft.Container(
                                padding=ft.Padding(
                                    left=14, right=14, top=10, bottom=10),
                                border_radius=10,
                                border=ft.Border.all(
                                    1, ft.Colors.with_opacity(0.22, GOLD_BADGE)),
                                bgcolor=ft.Colors.with_opacity(0.08, GOLD_BADGE),
                                tooltip="MineShield — view in Projects",
                                on_click=lambda _: show_page("projects"),
                                content=ft.Column(
                                    [
                                        ft.Container(
                                            width=52, height=52,
                                            border_radius=10,
                                            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                                            content=img(
                                                "mineshield.jpeg",
                                                width=52, height=52,
                                                fit=ft.BoxFit.COVER,
                                            ),
                                        ),
                                        ft.Text(
                                            "MineShield", size=12,
                                            color=ft.Colors.with_opacity(
                                                0.60, CREAM_TEXT),
                                            weight=ft.FontWeight.W_600,
                                        ),
                                    ],
                                    spacing=6,
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                ),
                            ),
                            ft.Container(
                                padding=ft.Padding(
                                    left=14, right=14, top=10, bottom=10),
                                border_radius=10,
                                border=ft.Border.all(
                                    1, ft.Colors.with_opacity(0.22, GOLD)),
                                bgcolor=ft.Colors.with_opacity(0.08, GOLD),
                                tooltip="Engineering Calculator — view in Projects",
                                on_click=lambda _: show_page("projects"),
                                content=ft.Column(
                                    [
                                        ft.Container(
                                            width=52, height=52,
                                            border_radius=10,
                                            bgcolor=ft.Colors.with_opacity(0.18, GOLD),
                                            border=ft.Border.all(
                                                1, ft.Colors.with_opacity(0.35, GOLD)),
                                            alignment=ft.Alignment(0, 0),
                                            content=ft.Icon(
                                                ft.Icons.CALCULATE,
                                                color=GOLD, size=30),
                                        ),
                                        ft.Text(
                                            "Eng. Calculator", size=12,
                                            color=ft.Colors.with_opacity(
                                                0.60, CREAM_TEXT),
                                            weight=ft.FontWeight.W_600,
                                        ),
                                    ],
                                    spacing=6,
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                ),
                            ),
                            ft.Container(expand=True),
                        ],
                        spacing=14,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                ),
            ],
            spacing=0,
        ),
    )

    # ════════════════════════════════════════════════════════════════════════
    # ABOUT PAGE
    # ════════════════════════════════════════════════════════════════════════
    about_page = shell(
        ft.Column(
            [
                ft.Container(
                    alignment=ft.Alignment(0, 0),
                    content=ft.Container(
                        width=200, height=200, border_radius=95,
                        border=ft.Border.all(3, ft.Colors.with_opacity(0.65, COPPER)),
                        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                        content=img("my picture.jpeg", width=200, height=200),
                    ),
                ),
                heading("About Me", "Engineering curiosity with a programmer's toolkit."),
                card(
                    ft.Column(
                        [
                            ft.Text(
                                "I am Gabriel Elia, a Metallurgical Engineering student building a "
                                "portfolio that connects materials science, MATLAB, Python, and "
                                "practical problem solving.",
                                size=24, color=ft.Colors.with_opacity(0.90, CREAM_TEXT),
                                text_align=ft.TextAlign.CENTER,
                            ),
                            ft.Text(
                                "This portfolio highlights programming progress, verified MATLAB "
                                "certificates, technical writing, and project evidence.",
                                size=19, color=ft.Colors.with_opacity(0.60, CREAM_TEXT),
                                text_align=ft.TextAlign.CENTER,
                            ),
                            ft.Row(
                                [
                                    ft.Container(
                                        padding=ft.Padding(
                                            left=14, right=14, top=10, bottom=10),
                                        bgcolor=ft.Colors.with_opacity(0.14, CYAN),
                                        border_radius=8,
                                        content=ft.Text("Metallurgy", size=15,
                                                        weight=ft.FontWeight.W_600,
                                                        color=CYAN)),
                                    ft.Container(
                                        padding=ft.Padding(
                                            left=14, right=14, top=10, bottom=10),
                                        bgcolor=ft.Colors.with_opacity(0.14, GOLD),
                                        border_radius=8,
                                        content=ft.Text("MATLAB", size=15,
                                                        weight=ft.FontWeight.W_600,
                                                        color=GOLD)),
                                    ft.Container(
                                        padding=ft.Padding(
                                            left=14, right=14, top=10, bottom=10),
                                        bgcolor=ft.Colors.with_opacity(0.14, COPPER),
                                        border_radius=8,
                                        content=ft.Text("Python", size=15,
                                                        weight=ft.FontWeight.W_600,
                                                        color=COPPER)),
                                ],
                                wrap=True, spacing=10,
                                alignment=ft.MainAxisAlignment.CENTER,
                            ),
                            ft.FilledButton(
                                "Connect on LinkedIn",
                                icon=ft.Icons.LINK,
                                on_click=lambda _: launch(PROFILE_LINKEDIN),
                                style=ft.ButtonStyle(
                                    bgcolor=ft.Colors.with_opacity(0.18, CYAN),
                                    color=CYAN,
                                ),
                            ),
                        ],
                        spacing=16,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    width=1120,
                ),
            ],
            spacing=22, horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    # ════════════════════════════════════════════════════════════════════════
    # SKILLS PAGE
    # ════════════════════════════════════════════════════════════════════════
    def build_skill_card(title, desc, icon, color, delay_ms):
        return ft.Container(
            col={"sm": 12, "md": 6, "lg": 4},
            content=ft.Container(
                padding=26, border_radius=10, bgcolor=CARD_BG,
                border=ft.Border.all(1, CARD_BORDER),
                animate_opacity=ft.Animation(400 + delay_ms, ft.AnimationCurve.EASE_OUT),
                content=ft.Column(
                    [
                        ft.Icon(icon, color=color, size=48),
                        ft.Text(title, size=25, weight=ft.FontWeight.W_800, color=CREAM_TEXT),
                        ft.Text(desc, size=17,
                                color=ft.Colors.with_opacity(0.60, CREAM_TEXT)),
                    ],
                    spacing=10,
                ),
            ),
        )

    skills_page = shell(
        ft.Column(
            [
                heading("Skills",
                        "Tools for turning engineering ideas into working software."),
                ft.ResponsiveRow(
                    [build_skill_card(t, d, i, c, idx * 80)
                     for idx, (t, d, i, c) in enumerate(skills)],
                    spacing=14, run_spacing=14, columns=12,
                ),
            ],
            spacing=22, horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    # ════════════════════════════════════════════════════════════════════════
    # PROJECTS PAGE
    # ════════════════════════════════════════════════════════════════════════
    def build_project_card(title, desc, icon, color, category, technologies, apk_path):
        tech_chips = ft.Row(
            [
                ft.Container(
                    padding=ft.Padding(left=10, right=10, top=5, bottom=5),
                    bgcolor=ft.Colors.with_opacity(0.14, color), border_radius=6,
                    border=ft.Border.all(1, ft.Colors.with_opacity(0.30, color)),
                    content=ft.Text(tech, size=12, color=color,
                                    weight=ft.FontWeight.W_600),
                )
                for tech in technologies
            ],
            wrap=True, spacing=6, run_spacing=6,
        )
        category_badge = ft.Container(
            padding=ft.Padding(left=10, right=10, top=4, bottom=4),
            bgcolor=ft.Colors.with_opacity(0.10, GOLD_BADGE), border_radius=12,
            border=ft.Border.all(1, ft.Colors.with_opacity(0.30, GOLD_BADGE)),
            content=ft.Text(category, size=12,
                            color=ft.Colors.with_opacity(0.75, CREAM_TEXT),
                            weight=ft.FontWeight.W_500),
        )
        buttons = [
            ft.OutlinedButton(
                "View Project", icon=ft.Icons.OPEN_IN_FULL,
                on_click=lambda _, p=title: open_project(p),
                style=ft.ButtonStyle(
                    color=GOLD,
                    side=ft.BorderSide(1, ft.Colors.with_opacity(0.45, GOLD))),
            ),
        ]
        if apk_path:
            buttons.append(
                ft.FilledButton(
                    "Download APK", icon=ft.Icons.DOWNLOAD,
                    on_click=lambda _, p=apk_path: launch(local_url(p)),
                    style=ft.ButtonStyle(
                        bgcolor=ft.Colors.with_opacity(0.20, COPPER), color=COPPER),
                )
            )
        return ft.Container(
            animate_opacity=ft.Animation(500, ft.AnimationCurve.EASE_OUT),
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Container(
                                width=62, height=62, border_radius=12,
                                bgcolor=ft.Colors.with_opacity(0.18, color),
                                border=ft.Border.all(
                                    1, ft.Colors.with_opacity(0.35, color)),
                                alignment=ft.Alignment(0, 0),
                                content=ft.Icon(icon, color=color, size=32)),
                            ft.Column([category_badge], spacing=4,
                                      alignment=ft.MainAxisAlignment.CENTER),
                        ],
                        spacing=12, vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    ft.Text(title, size=22, weight=ft.FontWeight.W_800, color=CREAM_TEXT),
                    ft.Text(desc, size=15,
                            color=ft.Colors.with_opacity(0.65, CREAM_TEXT)),
                    ft.Container(height=4),
                    tech_chips,
                    ft.Container(height=4),
                    ft.Row(buttons, spacing=10, wrap=True),
                ],
                spacing=10,
            ),
            padding=24, border_radius=10, bgcolor=CARD_BG,
            border=ft.Border.all(1, CARD_BORDER),
        )

    projects_page = shell(
        ft.Column(
            [
                heading("Projects", "MineShield App and Engineering Calculator"),
                ft.Container(
                    width=1120,
                    content=ft.Row(
                        [
                            ft.Container(
                                width=540,
                                content=build_project_card(t, d, i, c, cat, tech, apk))
                            for t, d, i, c, cat, tech, apk in projects
                        ],
                        spacing=14, alignment=ft.MainAxisAlignment.CENTER, wrap=True,
                    ),
                ),
            ],
            spacing=22, horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    # ════════════════════════════════════════════════════════════════════════
    # MATLAB / CERTIFICATES PAGE
    # ════════════════════════════════════════════════════════════════════════
    def build_cert_card(title, desc, pdf_path, delay_ms=0):
        return ft.Container(
            padding=26, border_radius=10, bgcolor=CARD_BG,
            border=ft.Border.all(1, CARD_BORDER),
            animate_opacity=ft.Animation(450 + delay_ms, ft.AnimationCurve.EASE_OUT),
            content=ft.Column(
                [
                    ft.Icon(ft.Icons.MILITARY_TECH, color=GOLD, size=52),
                    ft.Text(title, size=22, weight=ft.FontWeight.W_800, color=CREAM_TEXT),
                    ft.Text(desc, size=15,
                            color=ft.Colors.with_opacity(0.60, CREAM_TEXT)),
                    ft.FilledButton(
                        "View Certificate", icon=ft.Icons.PICTURE_AS_PDF,
                        on_click=lambda _, p=pdf_path, t=title: preview_certificate(p, t),
                        style=ft.ButtonStyle(
                            bgcolor=ft.Colors.with_opacity(0.18, GOLD), color=GOLD),
                    ),
                ],
                spacing=12,
                alignment=ft.MainAxisAlignment.START,
            ),
        )

    matlab_page = shell(
        ft.Column(
            [
                heading("MATLAB Certificates",
                        "Verified via MathWorks Training Services — all modules at 100%."),
                ft.ResponsiveRow(
                    [
                        ft.Container(
                            col={"sm": 12, "md": 6, "lg": 4},
                            content=build_cert_card(t, d, p, idx * 70),
                        )
                        for idx, (t, d, p) in enumerate(certificates)
                    ],
                    spacing=14, run_spacing=14, columns=12,
                ),
            ],
            spacing=22, horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    # ════════════════════════════════════════════════════════════════════════
    # GITHUB PAGE
    # ════════════════════════════════════════════════════════════════════════
    upload_commits = [
        ("Add files via upload", "minista479", "May 31, 2026", "066d88d"),
        ("Add files via upload", "minista479", "May 31, 2026", "b9791e5"),
        ("Add files via upload", "minista479", "May 31, 2026", "74185bc"),
        ("Add files via upload", "minista479", "May 31, 2026", "a654535"),
        ("Add files via upload", "minista479", "May 31, 2026", "42dd1c1"),
    ]

    def build_commit_card(number, message, author, date, sha, delay_ms=0):
        return ft.Container(
            padding=ft.Padding(left=18, right=18, top=14, bottom=14),
            border_radius=10, bgcolor=CARD_BG, border=ft.Border.all(1, CARD_BORDER),
            animate_opacity=ft.Animation(400 + delay_ms, ft.AnimationCurve.EASE_OUT),
            content=ft.Row(
                [
                    ft.Container(
                        width=44, height=44, border_radius=9,
                        bgcolor=ft.Colors.with_opacity(0.16, COPPER),
                        border=ft.Border.all(1, ft.Colors.with_opacity(0.35, COPPER)),
                        alignment=ft.Alignment(0, 0),
                        content=ft.Text(f"#{number}", size=14, color=COPPER,
                                        weight=ft.FontWeight.W_800)),
                    ft.Column(
                        [
                            ft.Text(message, size=15, weight=ft.FontWeight.W_700,
                                    color=CREAM_TEXT,
                                    overflow=ft.TextOverflow.ELLIPSIS, max_lines=1),
                            ft.Row(
                                [
                                    ft.Icon(ft.Icons.PERSON_OUTLINE, size=13,
                                            color=ft.Colors.with_opacity(0.48, CREAM_TEXT)),
                                    ft.Text(f"{author}  .  {date}", size=12,
                                            color=ft.Colors.with_opacity(0.48, CREAM_TEXT)),
                                ],
                                spacing=4,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                        ],
                        spacing=3, expand=True,
                    ),
                    ft.Column(
                        [
                            ft.Container(
                                padding=ft.Padding(left=9, right=9, top=3, bottom=3),
                                border_radius=12,
                                bgcolor=ft.Colors.with_opacity(0.16, GREEN),
                                border=ft.Border.all(
                                    1, ft.Colors.with_opacity(0.40, GREEN)),
                                content=ft.Text("  Verified", size=11, color=GREEN,
                                                weight=ft.FontWeight.W_700),
                            ),
                            ft.Text(sha, size=12, font_family="monospace",
                                    color=ft.Colors.with_opacity(0.55, CYAN)),
                        ],
                        spacing=5, horizontal_alignment=ft.CrossAxisAlignment.END,
                    ),
                ],
                spacing=14, vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
        )

    def build_stat_card(icon, value, label, color, delay_ms=0):
        return ft.Container(
            col={"sm": 12, "md": 4},
            content=ft.Container(
                padding=ft.Padding(left=22, right=22, top=20, bottom=20),
                border_radius=10, bgcolor=CARD_BG,
                border=ft.Border.all(1, CARD_BORDER),
                animate_opacity=ft.Animation(400 + delay_ms, ft.AnimationCurve.EASE_OUT),
                content=ft.Column(
                    [
                        ft.Icon(icon, color=color, size=36),
                        ft.Text(value, size=38, weight=ft.FontWeight.W_900,
                                color=CREAM_TEXT),
                        ft.Text(label, size=14,
                                color=ft.Colors.with_opacity(0.55, CREAM_TEXT)),
                    ],
                    spacing=6, horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            ),
        )

    github_page = shell(
        ft.Column(
            [
                heading("GitHub",
                        "Version-controlled contributions to the MineShield project."),

                ft.Container(
                    width=1120,
                    content=ft.Row(
                        [
                            ft.Row(
                                [
                                    ft.Icon(ft.Icons.ACCOUNT_TREE, color=COPPER, size=16),
                                    ft.Text(
                                        "main  .  Apr 30 - May 31, 2026  .  minista479",
                                        size=13,
                                        color=ft.Colors.with_opacity(0.60, CREAM_TEXT)),
                                ],
                                spacing=7,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            ft.Container(expand=True),
                            ft.FilledButton(
                                "Visit GitHub Profile", icon=ft.Icons.CODE,
                                on_click=lambda _: launch(PROFILE_GITHUB),
                                style=ft.ButtonStyle(bgcolor=COPPER, color=BG),
                            ),
                        ],
                        spacing=10,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                ),

                ft.Container(
                    width=1120,
                    content=ft.ResponsiveRow(
                        [
                            build_stat_card(ft.Icons.UPLOAD_FILE,    "5",
                                            "Total Commits",    GREEN,  0),
                            build_stat_card(ft.Icons.CALENDAR_MONTH, "May 31",
                                            "Commit Date",      COPPER, 80),
                            build_stat_card(ft.Icons.VERIFIED,       "All",
                                            "Commits Verified", GOLD,   160),
                        ],
                        spacing=14, run_spacing=14, columns=12,
                    ),
                ),

                ft.Container(
                    width=1120,
                    content=ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Icon(ft.Icons.HISTORY, color=COPPER, size=18),
                                    ft.Text("Commits on May 31, 2026", size=16,
                                            weight=ft.FontWeight.W_700,
                                            color=ft.Colors.with_opacity(0.70, CREAM_TEXT)),
                                    ft.Container(expand=True),
                                    ft.Container(
                                        padding=ft.Padding(
                                            left=10, right=10, top=4, bottom=4),
                                        border_radius=8,
                                        bgcolor=ft.Colors.with_opacity(0.12, GOLD_BADGE),
                                        border=ft.Border.all(
                                            1, ft.Colors.with_opacity(0.25, GOLD_BADGE)),
                                        content=ft.Text(
                                            f"{len(upload_commits)} commits", size=13,
                                            color=ft.Colors.with_opacity(0.70, CREAM_TEXT)),
                                    ),
                                ],
                                spacing=8,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            *[
                                build_commit_card(i + 1, msg, author, date, sha, i * 65)
                                for i, (msg, author, date, sha)
                                in enumerate(upload_commits)
                            ],
                        ],
                        spacing=8,
                    ),
                ),

                ft.Container(
                    width=1120,
                    padding=ft.Padding(left=28, right=28, top=24, bottom=24),
                    border_radius=10, bgcolor=CARD_BG,
                    border=ft.Border.all(1, CARD_BORDER),
                    animate_opacity=ft.Animation(600, ft.AnimationCurve.EASE_OUT),
                    content=ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Icon(ft.Icons.DESCRIPTION, color=GOLD, size=26),
                                    ft.Text("My Contribution", size=22,
                                            weight=ft.FontWeight.W_800, color=CREAM_TEXT),
                                ],
                                spacing=10,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            ft.Container(height=2,
                                         bgcolor=ft.Colors.with_opacity(0.18, COPPER)),
                            ft.Text(
                                "My contribution to the MineShield project focused on supporting "
                                "the development and documentation of the application's offline "
                                "functionality. I uploaded and maintained project files related to "
                                "my assigned tasks, ensuring that important resources and updates "
                                "were available to the development team. The offline support "
                                "feature was designed to help users access critical safety "
                                "information and continue using essential functions even when "
                                "internet connectivity was unavailable. Through my contributions, "
                                "I helped improve the reliability, accessibility, and overall "
                                "effectiveness of the application, particularly for users "
                                "operating in remote mining environments where network coverage "
                                "may be limited.",
                                size=17,
                                color=ft.Colors.with_opacity(0.80, CREAM_TEXT),
                            ),
                        ],
                        spacing=14,
                    ),
                ),

                ft.Container(
                    width=1120,
                    padding=ft.Padding(left=28, right=28, top=24, bottom=24),
                    border_radius=10, bgcolor=CARD_BG,
                    border=ft.Border.all(2, ft.Colors.with_opacity(0.55, GREEN)),
                    animate_opacity=ft.Animation(650, ft.AnimationCurve.EASE_OUT),
                    content=ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Icon(ft.Icons.PLAY_CIRCLE_FILL, color=GREEN, size=28),
                                    ft.Column(
                                        [
                                            ft.Text("Demo Video", size=22,
                                                    weight=ft.FontWeight.W_800,
                                                    color=CREAM_TEXT),
                                            ft.Text(
                                                f"{PROFILE_NAME} / {PROFILE_GITHUB.rsplit('/', 1)[-1]}",
                                                size=13,
                                                color=ft.Colors.with_opacity(0.55, CREAM_TEXT),
                                            ),
                                        ],
                                        spacing=2,
                                    ),
                                ],
                                spacing=10,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            ft.Container(height=2,
                                         bgcolor=ft.Colors.with_opacity(0.30, GREEN)),
                            ft.Container(
                                border_radius=8,
                                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                                border=ft.Border.all(
                                    1, ft.Colors.with_opacity(0.20, GREEN)),
                                bgcolor="#050A12",
                                content=demo_video_player(),
                            ),
                        ],
                        spacing=14,
                    ),
                ),

                ft.Container(
                    width=1120,
                    padding=ft.Padding(left=28, right=28, top=24, bottom=24),
                    border_radius=10, bgcolor=CARD_BG,
                    border=ft.Border.all(2, ft.Colors.with_opacity(0.55, CYAN)),
                    animate_opacity=ft.Animation(700, ft.AnimationCurve.EASE_OUT),
                    content=ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Icon(ft.Icons.PHOTO_LIBRARY, color=CYAN, size=26),
                                    ft.Text("GitHub Evidence Screenshot", size=22,
                                            weight=ft.FontWeight.W_800, color=CREAM_TEXT),
                                ],
                                spacing=10,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            ft.Container(height=2,
                                         bgcolor=ft.Colors.with_opacity(0.30, CYAN)),
                            ft.Container(
                                border_radius=8,
                                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                                border=ft.Border.all(
                                    1, ft.Colors.with_opacity(0.20, CYAN)),
                                content=img("github_evidence.jpeg", width=1060,
                                            fit=ft.BoxFit.FIT_WIDTH),
                            ),
                        ],
                        spacing=14,
                    ),
                ),
            ],
            spacing=22, horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    # ════════════════════════════════════════════════════════════════════════
    # TIMELINE PAGE
    # ════════════════════════════════════════════════════════════════════════
    timeline_page = shell(
        ft.Column(
            [
                heading("Timeline",
                        "Gabriel Elia's MineShield offline-sync contribution path."),
                card(
                    ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Container(
                                        width=110,
                                        padding=ft.Padding(
                                            left=0, right=0, top=12, bottom=12),
                                        bgcolor=ft.Colors.with_opacity(0.18, COPPER),
                                        border_radius=8,
                                        alignment=ft.Alignment(0, 0),
                                        content=ft.Text(
                                            d, size=14, color=COPPER,
                                            weight=ft.FontWeight.W_800,
                                            text_align=ft.TextAlign.CENTER),
                                    ),
                                    ft.Text(desc, size=18,
                                            color=ft.Colors.with_opacity(0.80, CREAM_TEXT),
                                            expand=True),
                                ],
                                spacing=14,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            )
                            for d, desc in timeline
                        ],
                        spacing=12,
                    ),
                    width=1120,
                ),
            ],
            spacing=22, horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    # ════════════════════════════════════════════════════════════════════════
    # BLOG PAGE
    # ════════════════════════════════════════════════════════════════════════
    blog_entries = [
        {
            "number": "01", "topic": "Pyrometallurgy",
            "title": "Ellingham Diagrams & Thermodynamic Modelling",
            "tag": "Gibbs Free Energy  .  dG = dH - TdS", "tag_color": COPPER,
            "body": (
                "At the heart of pyrometallurgy lies a deceptively simple question: which metal "
                "oxide is stable, and at what temperature does reduction become spontaneous? "
                "Ellingham Diagrams answer this by plotting the standard Gibbs Free Energy "
                "of formation (dG) against temperature for a series of metal-oxide reactions.\n\n"
                "The governing equation - dG = dH - TdS - tells us that as temperature rises, "
                "the entropic term (TdS) grows and can eventually flip a positive dG negative, "
                "marking the threshold where a reducing agent (like carbon or CO) can outcompete "
                "the metal for oxygen. Reading the diagram is essentially reading which line sits "
                "lower: the lower line wins the oxygen. This is the thermodynamic basis behind "
                "every blast furnace and electric arc furnace decision."
            ),
            "formula": "dG = dH - TdS   ->   spontaneous when dG < 0",
            # ── FIXED: clean URL, no usp=drivesdk ──
            "video_url": "https://www.youtube.com/watch?v=2Ztu_ZO47vk",
            "video_label": "Advanced Higher: Ellingham Diagrams", "is_local": False,
        },
        {
            "number": "02", "topic": "Hydrometallurgy",
            "title": "Leaching Kinetics & the Shrinking Core Model",
            "tag": "Shrinking Core Model  .  Fluid-Solid Kinetics", "tag_color": CYAN,
            "body": (
                "When a mineral particle dissolves in a leach solution, it does not disappear "
                "uniformly - it shrinks from the outside in, leaving behind an ever-thickening "
                "product (or ash) layer the reactant must diffuse through. This is the Shrinking "
                "Core Model, and it explains why leaching rates slow down over time even when "
                "reagent concentration stays constant.\n\n"
                "Three resistances control the overall rate: external mass transfer through the "
                "liquid film, diffusion through the solid product layer, and the surface chemical "
                "reaction itself. Whichever step is slowest dominates the kinetics. In heap leach "
                "operations for copper or gold, identifying the rate-limiting step is "
                "the difference between a viable project and a marginal one."
            ),
            "formula": "1 - (1 - X)^(1/3) = k*t   (diffusion-controlled regime)",
            "video_url": "https://www.youtube.com/watch?v=l6iCnpFoJeg",
            "video_label": "Hydrometallurgy: Thermodynamics and Kinetics of Leaching",
            "is_local": False,
        },
        {
            "number": "03", "topic": "Personal Contribution",
            "title": "Building a Fault-Tolerant Offline Sync Engine",
            "tag": "MineShield  .  Offline Sync Engine", "tag_color": GREEN,
            "body": (
                "In remote mining environments, network connectivity is not a given - it is an "
                "exception. My individual contribution to the MineShield application was designing "
                "and implementing a local, fault-tolerant offline synchronisation engine that "
                "ensures no safety-critical action is ever lost to a dropped connection.\n\n"
                "The core architecture uses a local SQLite queue: every user action (hazard "
                "report, SOS alert, fall-detection event) is written atomically to device storage "
                "before any network call is attempted. A background sync hook (useOfflineSync) "
                "monitors connectivity and replays the queue in order when a connection is "
                "restored, with exponential back-off and conflict resolution to handle partial syncs."
            ),
            "formula": "Action -> LocalQueue -> [connectivity?] -> Sync -> RemoteDB",
            "video_url": local_url(cert_path(DEMO_VIDEO_FILE)),
            "video_label": DEMO_VIDEO_LABEL,
            "is_local": True,
        },
    ]

    def build_blog_card(entry, delay_ms=0):
        tag_color   = entry["tag_color"]
        is_local    = entry["is_local"]
        video_icon  = ft.Icons.FOLDER_OPEN if is_local else ft.Icons.PLAY_CIRCLE_OUTLINE
        video_color = GOLD if is_local else GREEN

        return ft.Container(
            col={"sm": 12, "md": 12, "lg": 4},
            content=ft.Container(
                padding=28, border_radius=10, bgcolor=CARD_BG,
                border=ft.Border.all(1, CARD_BORDER),
                animate_opacity=ft.Animation(450 + delay_ms, ft.AnimationCurve.EASE_OUT),
                content=ft.Column(
                    [
                        ft.Row(
                            [
                                ft.Container(
                                    width=46, height=46, border_radius=8,
                                    bgcolor=ft.Colors.with_opacity(0.18, tag_color),
                                    border=ft.Border.all(
                                        1, ft.Colors.with_opacity(0.35, tag_color)),
                                    alignment=ft.Alignment(0, 0),
                                    content=ft.Text(entry["number"], size=16,
                                                    color=tag_color,
                                                    weight=ft.FontWeight.W_900),
                                ),
                                ft.Column(
                                    [
                                        ft.Container(
                                            padding=ft.Padding(
                                                left=10, right=10, top=4, bottom=4),
                                            border_radius=12,
                                            bgcolor=ft.Colors.with_opacity(
                                                0.10, tag_color),
                                            border=ft.Border.all(
                                                1, ft.Colors.with_opacity(
                                                    0.30, tag_color)),
                                            content=ft.Text(
                                                entry["topic"], size=11,
                                                color=ft.Colors.with_opacity(
                                                    0.80, tag_color),
                                                weight=ft.FontWeight.W_700),
                                        ),
                                        ft.Text(entry["tag"], size=12,
                                                color=ft.Colors.with_opacity(
                                                    0.48, CREAM_TEXT)),
                                    ],
                                    spacing=3,
                                    alignment=ft.MainAxisAlignment.CENTER,
                                ),
                            ],
                            spacing=12,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        ft.Container(height=4),
                        ft.Text(entry["title"], size=20, weight=ft.FontWeight.W_800,
                                color=CREAM_TEXT),
                        ft.Container(height=2,
                                     bgcolor=ft.Colors.with_opacity(0.14, tag_color)),
                        ft.Text(entry["body"], size=14,
                                color=ft.Colors.with_opacity(0.72, CREAM_TEXT)),
                        ft.Container(
                            padding=ft.Padding(left=18, right=18, top=14, bottom=14),
                            border_radius=8,
                            bgcolor=ft.Colors.with_opacity(0.10, tag_color),
                            border=ft.Border.all(
                                1, ft.Colors.with_opacity(0.35, tag_color)),
                            content=ft.Row(
                                [
                                    ft.Container(
                                        width=4, height=38, border_radius=2,
                                        bgcolor=ft.Colors.with_opacity(0.80, tag_color)),
                                    ft.Text(entry["formula"], size=15, color=CREAM_TEXT,
                                            font_family="monospace", expand=True),
                                ],
                                spacing=14,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                        ),
                        ft.Container(
                            height=140, border_radius=10,
                            bgcolor=ft.Colors.with_opacity(0.08, CREAM_TEXT),
                            border=ft.Border.all(
                                1, ft.Colors.with_opacity(0.18, tag_color)),
                            content=ft.Column(
                                [
                                    ft.Icon(video_icon, color=video_color, size=44),
                                    ft.Text(entry["video_label"], size=13,
                                            color=ft.Colors.with_opacity(
                                                0.65, CREAM_TEXT),
                                            text_align=ft.TextAlign.CENTER,
                                            max_lines=2,
                                            overflow=ft.TextOverflow.ELLIPSIS),
                                ],
                                alignment=ft.MainAxisAlignment.CENTER,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=8,
                            ),
                        ),
                        ft.FilledButton(
                            "Watch Video" if not is_local else "View Demo",
                            icon=video_icon,
                            on_click=preview_demo_video if is_local
                            else lambda _, u=entry["video_url"]: launch(u),
                            style=ft.ButtonStyle(
                                bgcolor=ft.Colors.with_opacity(0.18, video_color),
                                color=video_color,
                            ),
                        ),
                    ],
                    spacing=12,
                ),
            ),
        )

    blog_page = shell(
        ft.Column(
            [
                heading("Confidence in Concepts",
                        "Connecting metallurgy concepts to code."),
                ft.ResponsiveRow(
                    [build_blog_card(entry, i * 90)
                     for i, entry in enumerate(blog_entries)],
                    spacing=14, run_spacing=14, columns=12,
                ),
            ],
            spacing=22, horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    # ════════════════════════════════════════════════════════════════════════
    # INSTITUTION PAGE  —  JEDS Campus
    # ════════════════════════════════════════════════════════════════════════
    jeds_facts = [
        (ft.Icons.CALENDAR_TODAY, "2009",        "Year Inaugurated",   COPPER),
        (ft.Icons.LOCATION_ON,    "Ongwediva",   "Northern Namibia",   CYAN),
        (ft.Icons.SCHOOL,         "UNAM",        "University of Namibia", GOLD),
        (ft.Icons.ENGINEERING,    "Engineering", "& IT Faculty",       GREEN),
    ]

    jeds_highlights = [
        (ft.Icons.PRECISION_MANUFACTURING, COPPER,
         "Metallurgical Labs",
         "Optical microscopy, analytical chemistry, and non-destructive testing "
         "laboratories serve the Mining & Metallurgical Engineering department directly."),
        (ft.Icons.COMPUTER, CYAN,
         "24 / 7 ICT Access",
         "Multiple computer labs with campus-wide Wi-Fi keep students connected "
         "around the clock — a critical edge for modern engineering practice."),
        (ft.Icons.PUBLIC, GREEN,
         "Pan-African Community",
         "Around 30 % of students come from SADC nations, making JEDS one of "
         "southern Africa's most internationally diverse engineering campuses."),
    ]

    institution_page = shell(
        ft.Column(
            [
                ft.Row(
                    [
                        ft.Container(
                            width=72, height=72, border_radius=12,
                            bgcolor=ft.Colors.with_opacity(0.12, GOLD_BADGE),
                            border=ft.Border.all(
                                1, ft.Colors.with_opacity(0.40, GOLD_BADGE)),
                            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                            content=img("unam logo.jpeg", width=72, height=72,
                                        fit=ft.BoxFit.CONTAIN),
                        ),
                        ft.Column(
                            [
                                ft.Text(
                                    "JEDS Campus",
                                    size=44, weight=ft.FontWeight.W_800,
                                    color=CREAM_TEXT,
                                ),
                                ft.Container(width=110, height=5,
                                             bgcolor=COPPER, border_radius=2),
                                ft.Text(
                                    "José Eduardo dos Santos  ·  University of Namibia",
                                    size=17,
                                    color=ft.Colors.with_opacity(0.60, CREAM_TEXT),
                                ),
                            ],
                            spacing=8,
                        ),
                    ],
                    spacing=20,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),

                ft.Container(
                    width=1120,
                    content=ft.ResponsiveRow(
                        [
                            ft.Container(
                                col={"sm": 6, "md": 3},
                                content=ft.Container(
                                    padding=ft.Padding(
                                        left=20, right=20, top=18, bottom=18),
                                    border_radius=10, bgcolor=CARD_BG,
                                    border=ft.Border.all(1, CARD_BORDER),
                                    animate_opacity=ft.Animation(
                                        400 + i * 80, ft.AnimationCurve.EASE_OUT),
                                    content=ft.Column(
                                        [
                                            ft.Icon(icon, color=color, size=32),
                                            ft.Text(value, size=30,
                                                    weight=ft.FontWeight.W_900,
                                                    color=CREAM_TEXT),
                                            ft.Text(label, size=13,
                                                    color=ft.Colors.with_opacity(
                                                        0.55, CREAM_TEXT)),
                                        ],
                                        spacing=5,
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                    ),
                                ),
                            )
                            for i, (icon, value, label, color) in enumerate(jeds_facts)
                        ],
                        spacing=14, run_spacing=14, columns=12,
                    ),
                ),

                card(
                    ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Icon(ft.Icons.DOMAIN, color=GOLD, size=28),
                                    ft.Text("About the Campus", size=22,
                                            weight=ft.FontWeight.W_800,
                                            color=CREAM_TEXT),
                                ],
                                spacing=10,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            ft.Container(
                                height=2,
                                bgcolor=ft.Colors.with_opacity(0.18, COPPER)),
                            ft.Text(
                                "The José Eduardo dos Santos Campus — known across Namibia simply "
                                "as JEDS — is the University of Namibia's dedicated home for "
                                "engineering and information technology. Inaugurated in 2009 in "
                                "Ongwediva, in the heart of northern Namibia, the campus was built "
                                "to close the gap between southern Africa's demand for graduate "
                                "engineers and the supply of world-class technical education.\n\n"
                                "JEDS is where theory meets the workshop floor. Students here work "
                                "in specialist laboratories for mechanical and industrial "
                                "engineering, metallurgical testing, and advanced manufacturing, "
                                "backed by 24-hour computer labs and campus-wide wireless "
                                "connectivity. The faculty is pushing engineering education "
                                "further still — embedding artificial intelligence, automation, "
                                "simulation, and data analytics into every programme so that "
                                "graduates are ready for the industries shaping Namibia's future.",
                                size=17,
                                color=ft.Colors.with_opacity(0.82, CREAM_TEXT),
                            ),
                        ],
                        spacing=14,
                    ),
                    width=1120,
                ),

                ft.Container(
                    width=1120,
                    content=ft.ResponsiveRow(
                        [
                            ft.Container(
                                col={"sm": 12, "md": 4},
                                content=ft.Container(
                                    padding=26, border_radius=10, bgcolor=CARD_BG,
                                    border=ft.Border.all(1, CARD_BORDER),
                                    animate_opacity=ft.Animation(
                                        500 + i * 90, ft.AnimationCurve.EASE_OUT),
                                    content=ft.Column(
                                        [
                                            ft.Container(
                                                width=54, height=54, border_radius=10,
                                                bgcolor=ft.Colors.with_opacity(
                                                    0.15, color),
                                                border=ft.Border.all(
                                                    1, ft.Colors.with_opacity(
                                                        0.35, color)),
                                                alignment=ft.Alignment(0, 0),
                                                content=ft.Icon(
                                                    icon, color=color, size=28),
                                            ),
                                            ft.Text(title, size=18,
                                                    weight=ft.FontWeight.W_800,
                                                    color=CREAM_TEXT),
                                            ft.Text(desc, size=14,
                                                    color=ft.Colors.with_opacity(
                                                        0.68, CREAM_TEXT)),
                                        ],
                                        spacing=12,
                                    ),
                                ),
                            )
                            for i, (icon, color, title, desc) in enumerate(jeds_highlights)
                        ],
                        spacing=14, run_spacing=14, columns=12,
                    ),
                ),

                ft.Container(
                    width=1120,
                    padding=ft.Padding(left=28, right=28, top=22, bottom=22),
                    border_radius=10, bgcolor=CARD_BG,
                    border=ft.Border.all(
                        2, ft.Colors.with_opacity(0.50, CYAN)),
                    animate_opacity=ft.Animation(700, ft.AnimationCurve.EASE_OUT),
                    content=ft.Row(
                        [
                            ft.Column(
                                [
                                    ft.Row(
                                        [
                                            ft.Icon(ft.Icons.LOCATION_ON,
                                                    color=CYAN, size=22),
                                            ft.Text("Campus Location", size=20,
                                                    weight=ft.FontWeight.W_800,
                                                    color=CREAM_TEXT),
                                        ],
                                        spacing=8,
                                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                    ),
                                    ft.Text(
                                        "Ongwediva, Oshana Region\nNorthern Namibia",
                                        size=16,
                                        color=ft.Colors.with_opacity(0.75, CREAM_TEXT),
                                    ),
                                    ft.Text(
                                        "17°47′ S  · 15°46′ E",
                                        size=13, font_family="monospace",
                                        color=ft.Colors.with_opacity(0.45, CYAN),
                                    ),
                                ],
                                spacing=8, expand=True,
                            ),
                            ft.FilledButton(
                                "Open in Maps", icon=ft.Icons.MAP_OUTLINED,
                                on_click=lambda _: launch(
                                    "https://maps.google.com/?q=UNAM+JEDS+Campus+Ongwediva+Namibia"
                                ),
                                style=ft.ButtonStyle(
                                    bgcolor=ft.Colors.with_opacity(0.20, CYAN),
                                    color=CYAN,
                                ),
                            ),
                        ],
                        spacing=20,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                ),
            ],
            spacing=22,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    # ════════════════════════════════════════════════════════════════════════
    # CONTACT PAGE
    # ════════════════════════════════════════════════════════════════════════
    name_field = ft.TextField(
        label="Your Name", text_size=18, border_radius=8,
        label_style=ft.TextStyle(color=ft.Colors.with_opacity(0.65, CREAM_TEXT)),
        border_color=CARD_BORDER, focused_border_color=COPPER)
    email_field = ft.TextField(
        label="Your Email", text_size=18, border_radius=8,
        label_style=ft.TextStyle(color=ft.Colors.with_opacity(0.65, CREAM_TEXT)),
        border_color=CARD_BORDER, focused_border_color=COPPER)
    message_field = ft.TextField(
        label="Your Message", text_size=18,
        multiline=True, min_lines=6, max_lines=8, border_radius=8,
        label_style=ft.TextStyle(color=ft.Colors.with_opacity(0.65, CREAM_TEXT)),
        border_color=CARD_BORDER, focused_border_color=COPPER)

    inbox_list = ft.Column([], spacing=10)

    def _refresh_inbox():
        inbox_list.controls.clear()
        msgs = _load_messages()
        if not msgs:
            inbox_list.controls.append(
                ft.Text("No messages yet.", size=15,
                        color=ft.Colors.with_opacity(0.40, CREAM_TEXT), italic=True)
            )
        else:
            for m in reversed(msgs):
                inbox_list.controls.append(
                    ft.Container(
                        padding=ft.Padding(left=16, right=16, top=12, bottom=12),
                        border_radius=8,
                        bgcolor=ft.Colors.with_opacity(0.10, COPPER),
                        border=ft.Border.all(1, ft.Colors.with_opacity(0.25, COPPER)),
                        content=ft.Column(
                            [
                                ft.Row(
                                    [
                                        ft.Text(m.get("name", "-"), size=15,
                                                weight=ft.FontWeight.W_700, color=GOLD),
                                        ft.Text(f"<{m.get('email', '')}>", size=13,
                                                color=ft.Colors.with_opacity(
                                                    0.60, CREAM_TEXT)),
                                        ft.Container(expand=True),
                                        ft.Text(m.get("timestamp", ""), size=12,
                                                color=ft.Colors.with_opacity(
                                                    0.38, CREAM_TEXT)),
                                    ],
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                    wrap=True, spacing=8,
                                ),
                                ft.Text(m.get("message", ""), size=15,
                                        color=ft.Colors.with_opacity(0.80, CREAM_TEXT)),
                            ],
                            spacing=6,
                        ),
                    )
                )
        try:
            page.update()
        except Exception:
            pass

    _refresh_inbox()

    contact_page = shell(
        ft.Column(
            [
                heading("Contact", "Code, materials, or collaboration — reach out."),
                card(
                    ft.Column(
                        [
                            name_field, email_field, message_field,
                            ft.Row(
                                [
                                    ft.FilledButton(
                                        "Send Message", icon=ft.Icons.SEND,
                                        on_click=contact_submit,
                                        style=ft.ButtonStyle(bgcolor=COPPER, color=BG)),
                                    ft.OutlinedButton(
                                        "Back Home", icon=ft.Icons.HOME,
                                        on_click=lambda _: show_page("home"),
                                        style=ft.ButtonStyle(
                                            color=GOLD,
                                            side=ft.BorderSide(
                                                1, ft.Colors.with_opacity(
                                                    0.45, GOLD)))),
                                ],
                                spacing=12, wrap=True,
                            ),
                            ft.Container(
                                padding=ft.Padding(
                                    left=14, right=14, top=10, bottom=10),
                                bgcolor=ft.Colors.with_opacity(0.08, CYAN),
                                border_radius=8,
                                border=ft.Border.all(
                                    1, ft.Colors.with_opacity(0.20, CYAN)),
                                content=ft.Row(
                                    [
                                        ft.Icon(ft.Icons.INFO_OUTLINE,
                                                color=CYAN, size=18),
                                        ft.Text(
                                            "Clicking Send Message saves your note "
                                            "locally and opens your email client "
                                            "pre-filled — just hit Send there.",
                                            size=13,
                                            color=ft.Colors.with_opacity(
                                                0.70, CREAM_TEXT),
                                            expand=True),
                                    ],
                                    spacing=10,
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                ),
                            ),
                        ],
                        spacing=14,
                    ),
                    width=980,
                ),
                ft.Container(
                    width=980,
                    padding=ft.Padding(left=0, right=0, top=10, bottom=0),
                    content=ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Icon(ft.Icons.INBOX, color=COPPER, size=22),
                                    ft.Text("Received Messages", size=20,
                                            weight=ft.FontWeight.W_700,
                                            color=CREAM_TEXT),
                                    ft.Container(expand=True),
                                    ft.TextButton(
                                        "Refresh", icon=ft.Icons.REFRESH,
                                        on_click=lambda _: (
                                            _refresh_inbox(), page.update()),
                                        style=ft.ButtonStyle(color=COPPER)),
                                ],
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            ft.Container(
                                padding=20, border_radius=10, bgcolor=CARD_BG,
                                border=ft.Border.all(1, CARD_BORDER),
                                content=inbox_list),
                        ],
                        spacing=10,
                    ),
                ),
            ],
            spacing=22, horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    # ── page registry ─────────────────────────────────────────────────────────
    pages = {
        "home":        home_page,
        "about":       about_page,
        "skills":      skills_page,
        "projects":    projects_page,
        "matlab":      matlab_page,
        "github":      github_page,
        "timeline":    timeline_page,
        "blog":        blog_page,
        "institution": institution_page,
        "contact":     contact_page,
    }

    page_host   = ft.Column([], expand=True, alignment=ft.MainAxisAlignment.CENTER)
    nav_buttons = {}

    def nav_style(is_active: bool):
        return ft.ButtonStyle(
            color=CREAM_TEXT,
            bgcolor=ft.Colors.with_opacity(0.22, COPPER) if is_active
                    else ft.Colors.TRANSPARENT,
            shape=ft.RoundedRectangleBorder(radius=8),
            text_style=ft.TextStyle(size=17, weight=ft.FontWeight.W_700),
            padding=ft.Padding(left=16, right=16, top=14, bottom=14),
            animation_duration=200,
        )

    def set_nav_styles():
        for key, button in nav_buttons.items():
            button.style = nav_style(key == active_key)

    def show_page(key: str):
        nonlocal active_key
        active_key = key
        page_host.controls.clear()
        page_host.controls.append(pages[key])
        set_nav_styles()
        page.update()

    def make_nav(label: str, key: str, icon):
        button = ft.TextButton(
            label, icon=icon, style=nav_style(key == active_key),
            on_click=lambda _, pk=key: show_page(pk))
        nav_buttons[key] = button
        return button

    nav_items = [
        ("Home",        "home",        ft.Icons.HOME),
        ("About",       "about",       ft.Icons.PERSON),
        ("Skills",      "skills",      ft.Icons.BUILD),
        ("Projects",    "projects",    ft.Icons.WORK),
        ("MATLAB",      "matlab",      ft.Icons.AUTO_GRAPH),
        ("GitHub",      "github",      ft.Icons.CODE),
        ("Timeline",    "timeline",    ft.Icons.TIMELINE),
        ("Blog",        "blog",        ft.Icons.ARTICLE),
        ("Institution", "institution", ft.Icons.ACCOUNT_BALANCE),
        ("Contact",     "contact",     ft.Icons.EMAIL),
    ]

    desktop_nav = ft.Row(
        [make_nav(l, k, i) for l, k, i in nav_items],
        spacing=4, wrap=True)
    mobile_nav = ft.PopupMenuButton(
        icon=ft.Icons.MENU, tooltip="Open pages",
        items=[
            ft.PopupMenuItem(
                content=ft.Row(
                    [ft.Icon(i, size=18, color=COPPER),
                     ft.Text(l, color=CREAM_TEXT)],
                    spacing=10, tight=True),
                on_click=lambda _, pk=k: show_page(pk),
            )
            for l, k, i in nav_items
        ],
    )

    def update_nav_visibility(_=None):
        width = page.width or 1200
        desktop_nav.visible = width >= 900
        mobile_nav.visible  = width < 900
        page.update()

    page.on_resize = update_nav_visibility

    page.appbar = ft.AppBar(
        title=ft.Row(
            [
                ft.Container(
                    width=48, height=48, border_radius=8, bgcolor=COPPER,
                    alignment=ft.Alignment(0, 0),
                    content=ft.Text("GE", size=18, color=BG,
                                    weight=ft.FontWeight.W_900)),
                ft.Text(PROFILE_NAME, size=22, color=CREAM_TEXT,
                        weight=ft.FontWeight.W_800),
            ],
            spacing=12, tight=True,
        ),
        bgcolor=BROWN_HERO,
        title_spacing=8,
        actions=[desktop_nav, mobile_nav],
    )

    page.add(
        ft.Container(
            height=6,
            gradient=ft.LinearGradient(
                colors=["#C8A84B", "#E8C96E", "#7BB8D4", "#C8A84B"],
                begin=ft.Alignment(-1, 0), end=ft.Alignment(1, 0)),
        ),
        page_host,
        ft.Container(
            padding=ft.Padding(left=40, right=40, top=18, bottom=18),
            bgcolor=BROWN_HERO,
            border=ft.Border(
                top=ft.BorderSide(1, ft.Colors.with_opacity(0.25, GOLD_BADGE))),
            content=ft.Row(
                [
                    ft.Text(
                        "2026  .  School of Engineering  .  UNAM  .  "
                        "Metallurgical Engineering",
                        color=ft.Colors.with_opacity(0.55, CREAM_TEXT), size=16),
                    ft.Container(expand=True),
                    ft.Container(
                        width=52, height=52, border_radius=6,
                        border=ft.Border.all(
                            1, ft.Colors.with_opacity(0.35, GOLD_BADGE)),
                        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                        content=img("unam logo.jpeg", width=52, height=52,
                                    fit=ft.BoxFit.CONTAIN),
                    ),
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
        ),
    )

    show_page("home")
    update_nav_visibility()


if __name__ == "__main__":
    print(f"Launching {PROFILE_NAME} portfolio from: {__file__}")
    ft.app(
        target=main,
        view=ft.AppView.FLET_APP,
        port=8551,
        assets_dir="assets",
    )
