import sys; sys.path.insert(0,'/home/user/gen')
from gen import mk, muse_voice
src='/home/user/repo/beauty-shorts/47_원본/'
L1='보습템, 매일 듬뿍 바르는데 // 왜 *계속* 건조할까요↗'
L2='저는 다이소 팩, 알로에젤, 바세린↗ / 섞어 쓰면 더 촉촉한 줄 알았어요.'
L3='근데 뒷면이랑 소비자원 조사까지 찾아보니까 // 문제는 섞는 게 아니라, *순서*랑 / *양*이었어요.'
OLD2='다이소 팩, 알로에젤, 바세린<span class="up">↗</span> <span class="p1">/</span> 섞어 쓰면 더 촉촉한 줄 알았죠<span class="up">↗</span>'
OLD3='저도요. <span class="p1">/</span> 근데 뒷면이랑 소비자원 조사까지 찾아보니까 <span class="p2">//</span> 문제는 섞는 게 아니라, <span class="k">순서</span>랑 <span class="p1">/</span> <span class="k">양</span>이었어요.'
BOX_OLD='"섞지 마세요! 보습템 3개, <span class="bad">순서랑 양</span>만 바꿔 드리겠습니다"'
BOX_NEW='"지금부터 이렇게만 바르세요! 보습템 3개, <span class="bad">순서랑 양</span>만 바꿔 드리겠습니다"'
R=[
 ('<td class="line"><span class="k">섞지 마세요.</span></td><td><span class="tone tS">세게</span> 단호</td>', f'<td class="line">{mk(L1)}</td><td><span class="tone tSl">느리게</span> → <span class="tone tS">세게</span> 끝 올림</td>'),
 ('<td class="line"><span class="k">섞지 마세요.</span></td>', f'<td class="line">{mk(L1)}</td>'),
 ('"<span class="k">섞지 마세요.</span>" <span class="tone tS">세게·단호</span> 첫 음절부터 크게', '"'+mk(L1)+'" <span class="tone tSl">느리게</span> → "계속"만 <span class="tone tS">세게</span>'),
 (OLD2+'" <span class="tone tN">평소</span>', mk(L2)+'" <span class="tone tN">평소</span>'),
 (OLD2+'</td><td><span class="tone tN">평소</span> 끝 올림</td>', mk(L2)+'</td><td><span class="tone tN">평소</span> 고백하듯</td>'),
 (OLD2, mk(L2)),
 (OLD3, mk(L3)),
 ('"저도요" 웃으며 작게 → <span class="tone tN">평소</span> → <span class="tone tS">세게</span> 한 박자씩', '<span class="tone tN">평소</span> → <span class="tone tS">세게</span> 한 박자씩'),
 (BOX_OLD, BOX_NEW),
 ('상단 고정 박스: 섞지 마세요! 보습템 3개,', '상단 고정 박스: 지금부터 이렇게만 바르세요! 보습템 3개,'),
 ('[[섞지 마세요.]] (단호하게, 첫 음절부터 크게)', muse_voice(L1)+' (끝을 올려 묻듯이)'),
 ('다이소 팩, 알로에젤, 바세린↗ / 섞어 쓰면 더 촉촉한 줄 알았죠↗', muse_voice(L2)),
 ('저도요. / 근데 뒷면이랑 소비자원 조사까지 찾아보니까 // 문제는 섞는 게 아니라, [[순서]]랑 / [[양]]이었어요.', muse_voice(L3)),
 ('★섞지 마세요! 다이소 팩·알로에젤·바세린, 순서랑 양만 바꿔 드릴게요', '★지금부터 이렇게만 바르세요! 다이소 팩·알로에젤·바세린, 순서랑 양만 바꿔 드릴게요'),
 ('첫 마디 "<span class="k">섞지 마세요.</span>" (고정관념 뒤집기)', '첫 마디 "보습템, 매일 듬뿍 바르는데 왜 계속 건조할까요?"(공감) → "저는 섞어 쓰면 촉촉한 줄 알았어요"(고정관념 뒤집기)'),
]
import re
for f,o in [('56_보습템3개_모델용대본.html','56_보습템3개_모델용대본_v2.html'),('57_보습템3개_기획전체_패스비아.html','57_보습템3개_기획전체_패스비아_v2.html')]:
    s=open(src+f).read(); n0=s.count('섞지 마세요')
    for a,b in R: s=s.replace(a,b)
    s=s.replace('작성 2026-12-14','작성 2026-12-14 · 오프닝 수정 2026-12-17')
    print(f, n0, '->', s.count('섞지 마세요'), [m for m in re.findall(r'.{40}섞지 마세요.{40}',s)])
    open('/home/user/gen/v2/'+o,'w').write(s)
