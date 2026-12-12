import csv, json
from pathlib import Path

def run(source, destination):
    accepted=[]; rejected=[]; seen=set()
    for row in csv.DictReader(open(source,newline='')):
        errors=[]; cid=row.get('claim_id','')
        if not cid: errors.append('missing_claim_id')
        if cid in seen: errors.append('duplicate_claim_id')
        if row.get('status') not in {'paid','denied','pending'}: errors.append('invalid_status')
        try:
            amount=float(row['billed_amount'])
            if amount < 0: errors.append('negative_amount')
        except (KeyError,ValueError): amount=0; errors.append('invalid_amount')
        if errors: rejected.append({'claim_id':cid,'errors':errors})
        else: accepted.append({'claim_id':cid,'member_id':row['member_id'],'status':row['status'],'billed_amount':amount}); seen.add(cid)
    result={'accepted':accepted,'rejected':rejected,'data_note':'Synthetic records only; no real patient information.'}
    Path(destination).write_text(json.dumps(result,indent=2)); return result
