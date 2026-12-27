"""Private, owner-bound Discord navigation for the Laboratory preview."""
import discord
from gambit import SCENARIOS, feedback_for

PURPLE = 0x663399
GOLD = 0xD4AF37


def panel(title, description, color=PURPLE):
    return discord.Embed(title=title, description=description, color=color)


class Chambers(discord.ui.View):
    def __init__(self, user_id, guild_id, version):
        super().__init__(timeout=480)
        self.owner = user_id
        self.guild_id = guild_id
        self.version = version
        self.index = 0
        self.home()

    def home(self):
        self.clear_items()
        self.add_button("The Jester's Gambit", self.start, discord.ButtonStyle.primary, "🃏")
        self.add_button("Development status", self.status, discord.ButtonStyle.secondary, "🧪")

    def add_button(self, label, handler, style=discord.ButtonStyle.secondary, emoji=None):
        button = discord.ui.Button(label=label, style=style, emoji=emoji)
        button.callback = handler
        self.add_item(button)

    async def interaction_check(self, interaction):
        if interaction.guild_id != self.guild_id or interaction.user.id != self.owner:
            await interaction.response.send_message("This is not your Laboratory session.", ephemeral=True)
            return False
        return True

    async def on_timeout(self):
        # Ephemeral message may no longer be editable. Discord rejects expired interactions.
        for item in self.children:
            item.disabled = True

    def home_embed(self):
        return panel("The JOY Council | Chambers",
            "Where madness meets methodology.\n\n"
            "**The Jester's Gambit** — Play tactical practice scenarios.\n"
            "**Development status** — See what is available.\n\n"
            "Laboratory preview • AI disabled • No official XP awarded.\n"
            "Run /council again if this session expires.")

    async def return_home(self, interaction):
        self.home()
        await interaction.response.edit_message(embed=self.home_embed(), view=self)

    async def status(self, interaction):
        self.clear_items()
        self.add_button("Return to Chambers", self.return_home)
        embed = panel("Laboratory | Development status",
            f"**Version:** {self.version}\n"
            f"**Playable:** {len(SCENARIOS)} technical practice drills with feedback.\n"
            "**Not deployed:** Scored progression, leaderboards, live general catalog, "
            "comparison engine, battlefield planning and AI.\n"
            "All numeric inputs are synthetic training fixtures, not verified live-game statistics.")
        await interaction.response.edit_message(embed=embed, view=self)

    async def start(self, interaction):
        self.index = 0
        await self.show_scenario(interaction)

    async def show_scenario(self, interaction):
        self.clear_items()
        scenario = SCENARIOS[self.index]
        for index, choice in enumerate(scenario.choices):
            self.add_button(choice.label, self.choice_handler(scenario.key, index))
        self.add_button("Return to Chambers", self.return_home)
        embed = panel(f"The Jester's Gambit | {scenario.title}",
            f"**{scenario.discipline} • Practice {self.index + 1}/{len(SCENARIOS)}**\n\n"
            f"{scenario.situation}\n\nChoose your response below.")
        embed.set_footer(text="Hypothetical training data • draft content • no XP")
        await interaction.response.edit_message(embed=embed, view=self)

    def choice_handler(self, key, index):
        async def answer(interaction):
            if SCENARIOS[self.index].key != key:
                await interaction.response.send_message("That practice question is no longer active.", ephemeral=True)
                return
            choice, lesson = feedback_for(key, index)
            self.clear_items()
            self.add_button("Next scenario" if self.index + 1 < len(SCENARIOS) else "Finish practice",
                            self.next_scenario, discord.ButtonStyle.primary)
            self.add_button("Return to Chambers", self.return_home)
            embed = panel("The Jester's Gambit | Debrief",
                f"**Your decision:** {choice.label}\n\n{choice.feedback}\n\n"
                f"**Council lesson:** {lesson}\n\n"
                "This is practice feedback, not a verified game mechanic or scored assessment.",
                GOLD if choice.preferred else PURPLE)
            await interaction.response.edit_message(embed=embed, view=self)
        return answer

    async def next_scenario(self, interaction):
        if self.index + 1 >= len(SCENARIOS):
            self.clear_items()
            self.add_button("Practice again", self.start, discord.ButtonStyle.primary)
            self.add_button("Return to Chambers", self.return_home)
            await interaction.response.edit_message(
                embed=panel("Practice complete", f"{len(SCENARIOS)} tactical scenarios completed.\n"
                            "No XP has been awarded in this unscored preview.", GOLD), view=self)
        else:
            self.index += 1
            await self.show_scenario(interaction)
