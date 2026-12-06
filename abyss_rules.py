from __future__ import annotations

import discord
from discord import ui

ABYSS_ACCENT = 0x39274F

ABYSS_RULES = [
    ("Community Conduct", "Respect other members", "Toxicity, harassment, bullying, personal attacks, rage bait and unnecessary drama are prohibited."),
    ("Hate & Discrimination", "No hate speech or extremist promotion", "Racism, sexism, homophobia, discriminatory slurs, Nazi imagery and promotion of extremist ideologies are prohibited."),
    ("Offensive Humour", "No jokes about real-world atrocities", "Hitler, Holocaust, Epstein, 9/11, terrorist attack and real-world tragedy jokes are prohibited, including memes and ironic references."),
    ("Restricted Content", "Keep the community appropriate", "No NSFW content, sexual harassment, explicit material, graphic gore or disturbing real-world footage."),
    ("Spam & Mentions", "No flooding or unnecessary pings", "No message flooding, ghost pings, unnecessary staff mentions, mass mentions or repeated unsolicited pings."),
    ("Advertising & Promotion", "No unauthorized promotion", "Unauthorized advertising, self-promotion, Discord invites and unsolicited DM advertising are prohibited."),
    ("Security & Privacy", "Protect members and the community", "No scams, phishing, malware, doxxing, threats, impersonation or malicious exploitation."),
    ("Channel Etiquette", "Use channels appropriately", "Use designated channels, respect personal boundaries and avoid leaking unreleased game content."),
    ("Staff & Enforcement", "Respect moderation and appeals", "Follow reasonable staff instructions. Do not evade punishments or impersonate moderators. Appeals must go through the appropriate support channels."),
]


def build_abyss_detail(index: int) -> ui.LayoutView:
    title, _, body = ABYSS_RULES[index]
    view = ui.LayoutView()
    panel = ui.Container(accent_color=ABYSS_ACCENT)
    panel.add_item(ui.TextDisplay(f"# ⦿ DIRECTIVE {index + 1:02d} // {title.upper()}"))
    panel.add_item(ui.TextDisplay("-# A B Y S S  ·  COMMUNITY DIRECTIVES"))
    panel.add_item(ui.Separator())
    panel.add_item(ui.TextDisplay(body))
    panel.add_item(ui.Separator())
    panel.add_item(ui.TextDisplay("-# THE ABYSS // Respect the community. Respect the descent."))
    view.add_item(panel)
    return view


class AbyssRuleSelect(ui.Select):
    def __init__(self):
        super().__init__(
            placeholder="⦿ Select a directive...",
            min_values=1,
            max_values=1,
            options=[
                discord.SelectOption(
                    label=f"{index + 1:02d} ┆ {title}",
                    value=str(index),
                    description=description,
                )
                for index, (title, description, _) in enumerate(ABYSS_RULES)
            ],
            custom_id="wraith:abyss:rules:select",
        )

    async def callback(self, interaction: discord.Interaction):
        try:
            index = int(self.values[0])
            if not 0 <= index < len(ABYSS_RULES):
                raise ValueError("Invalid directive")
        except (ValueError, IndexError):
            await interaction.response.send_message(
                "Directive unavailable. Please try again.", ephemeral=True
            )
            return
        await interaction.response.send_message(
            view=build_abyss_detail(index), ephemeral=True,
            allowed_mentions=discord.AllowedMentions.none(),
        )


class AbyssRulesView(ui.LayoutView):
    def __init__(self):
        super().__init__(timeout=None)
        panel = ui.Container(accent_color=ABYSS_ACCENT)
        panel.add_item(ui.TextDisplay("# ⦿ A B Y S S"))
        panel.add_item(ui.TextDisplay(
            "-# COMMUNITY DIRECTIVES // THE DESCENT\n"
            "The Abyss may be unforgiving. Its community should not be."
        ))
        panel.add_item(ui.Separator())
        panel.add_item(ui.TextDisplay("\n".join(
            f"**{index + 1:02d} ┆ {title}**"
            for index, (title, _, _) in enumerate(ABYSS_RULES)
        )))
        panel.add_item(ui.Separator())
        panel.add_item(ui.ActionRow(AbyssRuleSelect()))
        panel.add_item(ui.TextDisplay(
            "-# Violations may result in warnings, timeouts or bans depending on severity. "
            "Follow Discord's Community Guidelines and Terms of Service.\n"
            "-# THE ABYSS // Respect the community. Respect the descent."
        ))
        self.add_item(panel)


def build_abyss_view() -> ui.LayoutView:
    return AbyssRulesView()
