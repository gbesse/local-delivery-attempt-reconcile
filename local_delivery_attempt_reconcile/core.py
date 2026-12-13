
from collections import Counter

def run(data):
    attempts,acks=data["attempts"],data["acknowledgements"]
    for rows in (attempts,acks):
        if not isinstance(rows,list) or len(rows)>20000 or any(not isinstance(v,str) or not v for v in rows):
            raise ValueError("receipt IDs")
    a,b=Counter(attempts),Counter(acks)
    return dict(unconfirmed=sorted(a.keys()-b.keys()),unexpected=sorted(b.keys()-a.keys()),
                repeat_attempts=[dict(id=k,count=n) for k,n in sorted(a.items()) if n>1],
                repeated_acknowledgements=sorted(k for k,n in b.items() if n>1))
