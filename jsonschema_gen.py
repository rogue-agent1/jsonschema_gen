#!/usr/bin/env python3
"""jsonschema_gen - Generate JSON Schema from JSON data. Zero deps."""
import sys,json
def infer(val):
    if val is None:return{"type":"null"}
    if isinstance(val,bool):return{"type":"boolean"}
    if isinstance(val,int):return{"type":"integer"}
    if isinstance(val,float):return{"type":"number"}
    if isinstance(val,str):return{"type":"string"}
    if isinstance(val,list):return{"type":"array","items":infer(val[0]) if val else {}}
    if isinstance(val,dict):return{"type":"object","properties":{k:infer(v) for k,v in val.items()},"required":list(val.keys())}
    return{}
def main():
    src=open(sys.argv[1]) if len(sys.argv)>1 else sys.stdin
    schema={"$schema":"http://json-schema.org/draft-07/schema#"}
    schema.update(infer(json.load(src)))
    print(json.dumps(schema,indent=2))
if __name__=="__main__":main()
