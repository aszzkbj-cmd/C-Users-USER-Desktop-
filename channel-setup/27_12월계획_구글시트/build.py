import json,re
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
from data import *
eps=json.load(open('eps.json'))
F='Arial'
thin=Side(style='thin',color='BFBFBF'); B=Border(left=thin,right=thin,top=thin,bottom=thin)
HDR=PatternFill('solid',fgColor='1F3864'); SUB=PatternFill('solid',fgColor='D9E1F2')
CH={'간큰남편':'FCE4D6','제휴':'E2EFDA','화장품':'FFF2CC','점검':'EDEDED','음악 유튜브':'E4DFEC','쉼':'F2F2F2'}
def chan(t):
    if t.startswith('음악'): return '음악 유튜브'
    if t.startswith('쉼'): return '쉼'
    if '제휴' in t: return '제휴'
    if '화장품 조사' in t: return '화장품'
    if '점검' in t and not ('롱폼' in t or '쇼츠' in t): return '점검'
    return '간큰남편'
def hdr(ws,r,vals):
    for i,v in enumerate(vals,1):
        c=ws.cell(r,i,v); c.font=Font(name=F,bold=True,color='FFFFFF'); c.fill=HDR; c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True); c.border=B
wb=Workbook()
# 1 할 일
ws=wb.active; ws.title='12월 할 일'
ws['A1']='12월 할 일 목록 (12/1 ~ 1/3)'; ws['A1'].font=Font(name=F,bold=True,size=14)
ws['A2']='토요일은 쉬어요. 음악 유튜브 칸은 직접 채워 쓰세요.'; ws['A2'].font=Font(name=F,color='595959')
hdr(ws,4,['날짜','요일','시간','채널','할 일','완료'])
for i,(d,w,t,c,todo) in enumerate(TODO,5):
    for j,v in enumerate([d,w,t,c,todo,None],1):
        cell=ws.cell(i,j,v); cell.font=Font(name=F); cell.border=B; cell.alignment=Alignment(vertical='center',wrap_text=True,horizontal='center' if j in (1,2,3,6) else 'left')
    ws.cell(i,4).fill=PatternFill('solid',fgColor=CH[c])
    if c=='음악 유튜브': ws.cell(i,5).fill=PatternFill('solid',fgColor='F3F0F7')
    ws.cell(i,1).number_format='@'
dv=DataValidation(type='list',formula1='"완료"',allow_blank=True); ws.add_data_validation(dv); dv.add(f'F5:F{4+len(TODO)}')
for col,wd in zip('ABCDEF',[8,6,8,13,70,8]): ws.column_dimensions[col].width=wd
ws.freeze_panes='A5'
# 2 주간
ws=wb.create_sheet('주간 계획표')
ws['A1']='12월 주간 계획표 (12/1 ~ 1/3) · 한 주 약 6시간'; ws['A1'].font=Font(name=F,bold=True,size=14)
ws['A2']='색: 주황 간큰남편 · 초록 제휴 · 노랑 화장품 조사 · 회색 점검 · 보라 음악 유튜브(내용은 직접) · 평일 07~18시 본업'; ws['A2'].font=Font(name=F,color='595959')
r=4
for title,dates,cells in WEEKS:
    ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=8)
    c=ws.cell(r,1,title); c.font=Font(name=F,bold=True,size=12); c.fill=SUB
    r+=1
    hdr(ws,r,['시간']+[f'{d} ({w})' for d,w in zip(dates,DAYS)]); r+=1
    rest=[k[0] for k in cells if k[1]=='*']
    for s in SLOTS:
        ws.cell(r,1,s).font=Font(name=F,bold=True); ws.cell(r,1).alignment=Alignment(horizontal='center',vertical='center'); ws.cell(r,1).border=B
        for di in range(7):
            cell=ws.cell(r,2+di); cell.border=B; cell.font=Font(name=F,size=9); cell.alignment=Alignment(wrap_text=True,vertical='center')
            if di in rest: cell.fill=PatternFill('solid',fgColor=CH['쉼']); continue
            v=cells.get((di,s))
            if v is not None:
                cell.value=v; cell.fill=PatternFill('solid',fgColor=CH[chan(v)])
        ws.row_dimensions[r].height=42; r+=1
    for di in rest:
        ws.merge_cells(start_row=r-len(SLOTS),start_column=2+di,end_row=r-1,end_column=2+di)
        c=ws.cell(r-len(SLOTS),2+di,'쉼'); c.alignment=Alignment(horizontal='center',vertical='center'); c.font=Font(name=F,color='808080')
    r+=1
ws.column_dimensions['A'].width=12
for col in 'BCDEFGH': ws.column_dimensions[col].width=22
# 3 대본
ws=wb.create_sheet('대본')
ws['A1']='간큰남편 대본 (롱폼 #1~#3, 쇼츠 #1~#8)'; ws['A1'].font=Font(name=F,bold=True,size=14)
ws['A2']='[직접 해 보니] 칸은 실제 경험으로 채우고, 3문장 이상 내 말로 고쳐서 녹음하세요. 효능 단정 금지.'; ws['A2'].font=Font(name=F,color='595959')
hdr(ws,4,['편','촬영·녹음','공개일','제목','시간','찍을 장면','녹음 대사','화면 글']); r=5
YEL=PatternFill('solid',fgColor='FFFF00')
summary=[]
for ep in eps:
    m=re.match(r'(롱폼 #\d|쇼츠 #\d)',ep['title']); key=m.group(1)
    parts=[p.strip() for p in ep['title'].split('·')]
    name=[p for p in parts[1:] if not re.match(r'^(\d+\/\d+|예비|주름 시리즈)',p)]
    name=name[0] if name else parts[-1]
    shoot,pub=PUB[key]
    summary.append((key,name,shoot,pub))
    # 머리 행
    ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=8)
    c=ws.cell(r,1,f'{key} · {name}'); c.font=Font(name=F,bold=True,size=12,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='C55A11' if key.startswith('롱폼') else '2F5597'); r+=1
    for mtxt in ep['meta']:
        ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=8)
        c=ws.cell(r,1,mtxt); c.font=Font(name=F,size=9); c.alignment=Alignment(wrap_text=True,vertical='top'); c.fill=SUB
        ws.row_dimensions[r].height=max(30,15*(len(mtxt)//120+1)); r+=1
    for row in ep['rows'][1:]:
        if len(row)<4: continue
        t,act,line,scr=row[:4]
        vals=[key,shoot,pub,name,t,act,line,scr]
        for j,v in enumerate(vals,1):
            cell=ws.cell(r,j,v); cell.font=Font(name=F,size=10); cell.border=B; cell.alignment=Alignment(wrap_text=True,vertical='top')
        if '직접 해 보니' in line or line.startswith('['): ws.cell(r,7).fill=YEL
        ln=max(len(act),len(line),len(scr)*2)
        ws.row_dimensions[r].height=max(30,15*(ln//32+1)); r+=1
    r+=1
for col,wd in zip('ABCDEFGH',[9,16,16,22,10,38,48,22]): ws.column_dimensions[col].width=wd
ws.freeze_panes='A5'
# 대본 목록 위쪽 요약은 PDF용
json.dump(summary,open('summary.json','w'),ensure_ascii=False)
wb.save('/mnt/project-files/plan-sheet/12월_계획_간큰남편.xlsx')
print('ok',r)
