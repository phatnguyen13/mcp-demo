"""Pass-through between client and server that logs every raw JSON-RPC line to wire.jsonl."""
import json, subprocess, sys, threading

log = open("wire.jsonl", "a", buffering=1)
child = subprocess.Popen([sys.executable, *sys.argv[1:]], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

def pump(src, dst, who):
    for line in iter(src.readline, b""):
        log.write(json.dumps({"from": who, "msg": json.loads(line)}) + "\n")
        dst.write(line)
        dst.flush()
    dst.close()

t = threading.Thread(target=pump, args=(child.stdout, sys.stdout.buffer, "server"))
t.start()
pump(sys.stdin.buffer, child.stdin, "client")
t.join()
