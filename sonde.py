"""Essai : la recherche du premier coin d'un nom, sur les vrais jetons suivis."""
import asyncio, json, time
import bot
M = json.load(open("arene/memoire.json"))
b = bot.Bot(); b.now = M["t"] + 5; b.reprendre(M)
J = [j for j in b.jetons.values() if time.time() - j.ne < bot.JEUNE]
b.jetons = {j.pool: j for j in J}
for j in J: j.t = time.time() + 600
async def go():
    t = asyncio.create_task(bot.originaux(b)); await asyncio.sleep(150); t.cancel()
asyncio.run(go())
for j in J: print(j.sym, "|", round((time.time() - j.ne) / 3600), "h |", j.orig)
print("total", len(J), "verifies", sum(j.orig is not None for j in J), "premiers", sum(bool(j.orig and j.orig[0]) for j in J), "premiers copies", sum(bool(j.orig and j.orig[0] and j.orig[1] >= bot.COPIES) for j in J))
