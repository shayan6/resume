import re, sys, subprocess
r = int(sys.argv[1])
subprocess.run(["python3", "mkinject.py", str(r)], capture_output=True)
s = open(f"inj/{r:03d}.js").read()
b64 = re.search(r"const b64='([^']+)'", s).group(1)
fn = re.search(r"new File\(\[u\],'([^']+)'", s).group(1)
print("const b64='" + b64 + "';const bin=atob(b64);const u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);"
      "const t=document.querySelector('#_systemfield_resume,input[name=_systemfield_resume]');const dt=new DataTransfer();dt.items.add(new File([u],'" + fn + "',{type:'application/pdf'}));t.files=dt.files;t.dispatchEvent(new Event('change',{bubbles:true}));await new Promise(r=>setTimeout(r,3000));")
