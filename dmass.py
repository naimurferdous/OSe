@bot.command()
async def dm(ctx, *, content):
    for m in ctx.guild.members:
        try: # it could fail if a user has DMs disabled
            await m.send(content)
        except:
            pass
