
import re
import os
import json
import time
import random
import asyncio
import datetime
import logging
import traceback
import html
import io
import zipfile

import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

logging.basicConfig(level=logging.INFO)

try:
    from keep_alive import keep_alive
    KEEP_ALIVE_AVAILABLE = True
except ImportError:
    KEEP_ALIVE_AVAILABLE = False

load_dotenv()
token = os.getenv("Token_bot")

COLOR_PRIMARY = 0x5865F2
COLOR_SUCCESS = 0x57F287
COLOR_WARNING = 0xFEE75C
COLOR_ERROR   = 0xED4245
COLOR_INFO    = 0x00B0FF

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot  = commands.Bot(command_prefix="/", intents=intents)
tree = bot.tree

open_tickets: dict[int, dict] = {}
closing_tickets: set[int] = set()
spam_tracker: dict[int, dict[int, list]] = {}

SPAM_LIMIT_DEFAULT  = 5
SPAM_WINDOW_DEFAULT = 5
SPAM_MUTE_DEFAULT   = 5
