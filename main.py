#!/usr/bin/env python3
"""Validate a weekly timetable and export it as an iCalendar file."""
import argparse,csv,datetime as dt
from pathlib import Path
DAYS={"MON":0,"TUE":1,"WED":2,"THU":3,"FRI":4,"SAT":5,"SUN":6}
def parse_time(value):return dt.datetime.strptime(value.strip(),"%H:%M").time()
def load_sessions(path):
 out=[]
 with open(path,newline="",encoding="utf-8-sig") as f:
  reader=csv.DictReader(f);fields={x.strip().lower() for x in (reader.fieldnames or [])}
  if not {"day","start","end","subject"}.issubset(fields):raise ValueError("CSV needs day,start,end,subject columns")
  for line,row in enumerate(reader,2):
   r={k.strip().lower():(v or "").strip() for k,v in row.items() if k}
   day=r.get("day","").upper()[:3]
   if day not in DAYS:raise ValueError(f"line {line}: unknown day")
   start,end=parse_time(r.get("start","")),parse_time(r.get("end",""))
   if start>=end:raise ValueError(f"line {line}: end must be after start")
   if not r.get("subject"):raise ValueError(f"line {line}: subject is required")
   out.append({"day":day,"start":start,"end":end,"subject":r["subject"],"room":r.get("room",""),"line":line})
 return out
def find_conflicts(sessions):
 out=[]
 for i,a in enumerate(sessions):
  for b in sessions[i+1:]:
   if a["day"]==b["day"] and a["start"]<b["end"] and b["start"]<a["end"]:out.append((a,b))
 return out
def export_ics(sessions,path):
 lines=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//ClassWeave//EN","CALSCALE:GREGORIAN"]
 stamp=dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
 monday=dt.date(2026,1,5)
 for i,x in enumerate(sessions,1):
  day=monday+dt.timedelta(days=DAYS[x["day"]])
  start=dt.datetime.combine(day,x["start"]).strftime("%Y%m%dT%H%M%S")
  end=dt.datetime.combine(day,x["end"]).strftime("%Y%m%dT%H%M%S")
  summary=x["subject"].replace("\\","\\\\").replace(",","\\,").replace(";","\\;")
  lines.extend(["BEGIN:VEVENT",f"UID:classweave-{i}@local","DTSTAMP:"+stamp,"DTSTART:"+start,"DTEND:"+end,"RRULE:FREQ=WEEKLY","SUMMARY:"+summary])
  if x["room"]:lines.append("LOCATION:"+x["room"].replace(",","\\,"))
  lines.append("END:VEVENT")
 lines.append("END:VCALENDAR");Path(path).write_text("\r\n".join(lines)+"\r\n",encoding="utf-8")
def main(argv=None):
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("csv_file");p.add_argument("--ics");x=p.parse_args(argv)
 rows=load_sessions(x.csv_file);conflicts=find_conflicts(rows)
 if conflicts:
  for a,b in conflicts:print(f'Conflict on {a["day"]}: {a["subject"]} (line {a["line"]}) overlaps {b["subject"]} (line {b["line"]})')
  return 1
 print(f"{len(rows)} sessions checked; no overlaps.")
 if x.ics:export_ics(rows,x.ics);print("Wrote "+x.ics)
 return 0
if __name__=="__main__":
 try:raise SystemExit(main())
 except (ValueError,OSError,csv.Error) as e:raise SystemExit("classweave: "+str(e))