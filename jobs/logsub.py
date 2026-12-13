import json, sys, datetime
rank, status, notes = int(sys.argv[1]), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else ""
t = {j["rank"]: j for j in json.load(open("top100.json"))}
log = json.load(open("submit_log.json"))
j = t[rank]
log.append(dict(rank=rank, co=j["co"], title=j["title"], status=status, when=datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"), notes=notes))
json.dump(log, open("submit_log.json", "w"), indent=1)
print(len([l for l in log if l["status"] == "Submitted"]), "submitted so far")
