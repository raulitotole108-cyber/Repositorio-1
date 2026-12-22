import asyncio,edge_tts,os,json
L=["¿No tienes nada que ponerte? Esta tarjeta tiene quinientos euros, y la regalo.",
"Para gastarla en lo que quieras de la tienda: vestidos, botas, pijamas. ¿Y cómo te la llevas?",
"Si ya eres clienta, puedes participar. Y si no, haz un pedido del veintitrés al treinta de diciembre.",
"Pero ojo, falta lo más importante: dale a me gusta, comenta, y sube este vídeo a tu historia mencionándonos.",
"El sorteo se cierra el treinta, a la una del mediodía. Una tarjeta. Una ganadora.",
"Envíaselo a esa amiga que tiene el armario lleno y siempre te dice:"]
async def g(i,t):
    c=edge_tts.Communicate(t,"es-ES-XimenaNeural",rate="+27%",boundary="WordBoundary",proxy=os.environ.get("HTTPS_PROXY"))
    w=[]
    with open(f"l{i}.mp3","wb") as f:
        async for k in c.stream():
            if k["type"]=="audio":f.write(k["data"])
            else:w.append([k["offset"]/1e7,(k["offset"]+k["duration"])/1e7,k["text"]])
    json.dump(w,open(f"l{i}.json","w"),ensure_ascii=False);print(i,w[-1][1],w[-1][2])
async def m():
    await asyncio.gather(*[g(i,t) for i,t in enumerate(L)])
asyncio.run(m())
