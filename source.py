import discord
from discord.ext import commands
import requests
import asyncio
import random
import os
import json
from typing import Union

TOKEN = "BOT TOKEN HERE"
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)
file_path = "user_data_noobiecrew.json"
#bot events
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name}, user id: {bot.user.id}")
    print("commands synced!")
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingRole):
        await ctx.send("You dont have the required role to run this command!")
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("You do not have the required permissions to run this command!")

#definitions and vars
def addmoney(uid: int, amount: Union[int, float]):
    if not os.path.exists(file_path):
        with open(file_path, 'w') as f:
            json.dump({}, f)
            
    with open(file_path, 'r') as f:
        data = json.load(f)

    uid_str = str(uid)
    if uid_str not in data:
        data[uid_str] = {"money": 0}
        
    current_money = data[uid_str]["money"]
    data[uid_str]["money"] = current_money + amount
    
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)
    
    return data[uid_str]["money"]
    
     
#commands
@bot.command()
async def bothelp(ctx):
    await ctx.send("Commands:")
    await ctx.send("Command !announce (parameter): pings @announcements (message) in #announcements (requires staff role)")
    await ctx.send("Command !bothelp: shows this message")
    await ctx.send("Command !givemoney (user id, not username) (amount): Gives the specified amount of money to the user id (requires staff role)")
    await ctx.send("Command !guess: earn money by playing a guessing game")
    await ctx.send("Command !bal: shows your balance")
    await ctx.send("Command !changelogs: shows the changelogs")
@bot.command()
async def changelogs(ctx):
    await ctx.send("Noobiebot V2.0: The economy update")
    await ctx.send("Added: !guess command, !bal command, !givemoney command, economy")
    await ctx.send("Additional stuff: Created the noobiebot beta since its needed in the future")
    await ctx.send("Removed: !test command, wich would send the message 'Im learning'")
    await ctx.send("Overview: Added economy")
    await ctx.send("**********")
    await ctx.send("Noobiebot V1.0: Initial release")
    await ctx.send("Added: !announce")
    await ctx.send("Removed: Hot air")
    await ctx.send("Overview: Initial release with the !nnounce command (this bot is growing FAST)")

@commands.has_role(1327052332378361877)
@bot.command()
async def givemoney(ctx, member: discord.Member, amount: int):
    new_balance = addmoney(member.id, amount)
    await ctx.send(f"you gave {amount} money to this bozo: {member.mention}. new balance is {new_balance}, now sudo rm -rf /yourself")

@commands.has_role(1327052332378361877)
@bot.command()
async def announce(ctx, *, user_input):
    url = "PUT YOUR WEBHOOK URL HERE!"
    payload = {
        'content': f"<@&1412017280044240947> {user_input}"
    }
    response = requests.post(url, payload)
    if response.status_code == 204:
        await ctx.send("Announced successfully!")
    else: 
        print(f"something went wrong! Please ping @bruhwhy__ in a ticket (asusming the bot is up xD) with this status code: {response.status_code}")

@bot.command()
async def guess(ctx):
    initialmsg = await ctx.send("I thought of a number between 1-10, please reply to this message to take a guess! ")
    randomnumber = random.randint(1, 10)
    def issameuser(m):
        return m.author == ctx.author and m.channel == ctx.channel
    #idk what im fucking doing
    initialmoney = 100
    amnttoremove = 1 #changed later
    loop = True
    while loop:
            try:
                response = await bot.wait_for("message", check=issameuser, timeout=60.0)
                global guess
                guess = response.content
            except asyncio.TimeoutError:
                await ctx.send("you took too long to reply :(")
            try:
                if randomnumber == int(guess):
                    await ctx.send("congrats! you guessed the correct number!")
                    addmoney(int(ctx.author.id), initialmoney)
                    break
                    addmoney(int(ctx.author.id), initialmoney)
                elif randomnumber <= int(guess):
                        await ctx.send("the number i thought of is lower")
                        initialmoney = initialmoney - amnttoremove
                        await ctx.send(f"you now only earn {initialmoney} money")
                elif randomnumber >= int(guess):
                        await ctx.send("the number i thought of is higher")
                        initialmoney = initialmoney - amnttoremove
                        await ctx.send(f"you now only earn {initialmoney} money")
            except ValueError:
               await ctx.send("please enter a valid number")


@bot.command()
async def bal(ctx):
    user_id = str(ctx.author.id)
    data = {}
    if os.path.exists(file_path):
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
        except json.JSONDecodeError:
            data = {}
    if user_id not in data:
        data[user_id] = {
            "money": 0
        }
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=4)
        await ctx.send(f"Welcome to the noobie crew bot! I see this is your first time using this bot, run !bothelp for help on commands")
    user_money = data[user_id]['money']
    await ctx.send(f"You currently have {user_money} money.")
    if user_money <= 100:
        await ctx.send("in other words: youre broke")
    elif user_money == 69:
        await ctx.send("noice")
    else:
        await ctx.send("good j*b on saving up money!")
bot.run(TOKEN)
