import discord
from discord.ext import commands
from discord.ui import View, Button, Select
import sqlite3
import datetime
import io

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# -------- BANCO DE DADOS --------
conn = sqlite3.connect("tickets.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tickets (
    user_id INTEGER,
    channel_id INTEGER,
    tipo TEXT
)
""")

conn.commit()

# -------- BOT ONLINE --------
@bot.event
async def on_ready():
    print(f'Bot online como {bot.user}')
    bot.add_view(TicketSelect())
    bot.add_view(CloseTicketView())

# -------- SELECT MENU --------
class TicketSelect(View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(TicketDropdown())

class TicketDropdown(Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="Suporte", description="Problemas gerais"),
            discord.SelectOption(label="Vendas", description="Dúvidas de compra"),
            discord.SelectOption(label="Bug", description="Reportar erro")
        ]

        super().__init__(
    placeholder="Escolha o tipo de ticket...",
    options=options,
    custom_id="ticket_select"
)

    async def callback(self, interaction: discord.Interaction):
        guild = interaction.guild
        user = interaction.user
        tipo = self.values[0]

        # Verifica se já tem ticket aberto (persistente)
        cursor.execute("SELECT * FROM tickets WHERE user_id = ?", (user.id,))
        if cursor.fetchone():
            await interaction.response.send_message("Você já tem um ticket aberto!", ephemeral=True)
            return

        category_name = f"Tickets - {tipo}"
        category = discord.utils.get(guild.categories, name=category_name)

        if category is None:
            category = await guild.create_category(category_name)

        role = discord.utils.get(guild.roles, name=tipo if tipo != "Bug" else "Suporte")

        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            user: discord.PermissionOverwrite(read_messages=True),
            guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)
        }

        if role:
            overwrites[role] = discord.PermissionOverwrite(read_messages=True)

        channel = await guild.create_text_channel(
            name=f"{tipo.lower()}-{user.name}",
            category=category,
            overwrites=overwrites
        )

        # Salva no banco
        cursor.execute(
            "INSERT INTO tickets (user_id, channel_id, tipo) VALUES (?, ?, ?)",
            (user.id, channel.id, tipo)
        )
        conn.commit()

        embed = discord.Embed(
            title=f"🎫 Ticket - {tipo}",
            description="Explique seu problema.\nClique no botão abaixo para fechar.",
            color=discord.Color.green()
        )

        await channel.send(user.mention, embed=embed, view=CloseTicketView())

        await interaction.response.send_message(f"Ticket criado: {channel.mention}", ephemeral=True)

# -------- FECHAR TICKET --------
class CloseTicketView(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
    label="Fechar Ticket",
    style=discord.ButtonStyle.danger,
    custom_id="close_ticket"
)
    @discord.ui.button(
    label="Sim",
    style=discord.ButtonStyle.danger,
    custom_id="confirm_close"
)
    @discord.ui.button(
    label="Cancelar",
    style=discord.ButtonStyle.secondary,
    custom_id="cancel_close"
)
    async def close(self, interaction: discord.Interaction, button: Button):
        await interaction.response.send_message("Tem certeza?", view=ConfirmClose(), ephemeral=True)

# -------- CONFIRMAR FECHAMENTO --------
class ConfirmClose(View):
    def __init__(self):
        super().__init__(timeout=30)

    @discord.ui.button(label="Sim", style=discord.ButtonStyle.danger)
    async def confirm(self, interaction: discord.Interaction, button: Button):
        channel = interaction.channel

        messages = []
        async for msg in channel.history(limit=200):
            messages.append(f"{msg.author}: {msg.content}")

        messages.reverse()

        log_text = "\n".join(messages).strip() or "Sem mensagens."

        log_channel = discord.utils.get(interaction.guild.text_channels, name="logs-tickets")

        if log_channel is None:
            log_channel = await interaction.guild.create_text_channel("logs-tickets")

        file = discord.File(
            fp=io.BytesIO(log_text.encode("utf-8")),
            filename=f"{channel.name}.txt"
        )

        await log_channel.send(
            content=f"📁 Log do {channel.name}",
            file=file
        )

        # Remove do banco
        cursor.execute(
            "DELETE FROM tickets WHERE channel_id = ?",
            (channel.id,)
        )
        conn.commit()

        await channel.delete()

    @discord.ui.button(label="Cancelar", style=discord.ButtonStyle.secondary)
    async def cancel(self, interaction: discord.Interaction, button: Button):
        await interaction.response.send_message("Cancelado.", ephemeral=True)

# -------- PAINEL --------
@bot.command()
async def painel(ctx):
    embed = discord.Embed(
        title="🎫 Central de Atendimento",
        description="Selecione o tipo de ticket abaixo:",
        color=discord.Color.blue()
    )

    await ctx.send(embed=embed, view=TicketSelect())

bot.run("SEU_TOKEN_AQUI")