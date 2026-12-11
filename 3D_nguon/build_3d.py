"""Dựng index.html cho mô hình 3D vận hành NASA.
Nguồn: khung.html (giao diện + logic), nasa_vanhanh.json (phòng ban, quy trình, luồng, đề xuất agent),
three_r128_orbit.html (three.js r128 + OrbitControls nhúng sẵn), logo_nasa.png.
Chạy: python build_3d.py  → ../index.html
R00 11/12/2026: anh Đệ chốt tòa nhà tối đa 3 tầng (bản R00 lưu ở *_R00.*). R01 11/12/2026: anh Đệ yêu cầu giảm còn 2 tầng, đủ 14 quy trình, nhân viên theo vai trò. R02 11/12/2026: anh Đệ yêu cầu tách xưởng sản xuất (xưởng, kho, giao nhận) ra địa điểm riêng, khối văn phòng giữ 2 tầng (bản R01 lưu ở *_R01.*). R03 11-12/12/2026: anh Đệ yêu cầu xưởng 5.000 m², văn phòng NASA 2 tầng mỗi tầng 500 m², bố trí lại hợp lý, bỏ nhà xung quanh (bản R02 lưu ở *_R02.*). R04 12/12/2026: anh Đệ yêu cầu nhà văn phòng điều hành xưởng 3 tầng đặt trước xưởng, mọi phòng điều hành xưởng (quản lý công trình, tổ thi công, bảo hành, họp giao ban) dời vào đó; anh Đệ chốt 12/12/2026: mỗi tầng 24 × 14 m, tầng 3 để trống, quản đốc xưởng và quản lý kho ngồi ở nhà điều hành (tầng 2) (bản R03 lưu ở *_R03.*).
"""
import base64, json, os
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(H, f), encoding='utf8').read()
data = json.loads(rd('nasa_vanhanh.json'))
# kiểm tra dữ liệu: mọi phòng trong luồng/bước phải có trong danh sách phòng ban
ids = {d['id'] for d in data['phong_ban']}
qts = {q['ma'] for q in data['quy_trinh']}
for l in data['luong']:
    for k in ('tu', 'den'):
        assert l[k] in ids, ('thiếu phòng', l)
    assert l['qt'] in qts and l['loai'] in data['loai_luong'], l
    for h in l.get('hop', []): assert h in ids, h
for q in data['quy_trinh']:
    assert q['chu_tri'] in ids
    for b in q['buoc']:
        for t in b['tn']: assert t in ids, (q['ma'], b)
logo = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(H, 'logo_nasa.png'), 'rb').read()).decode()
out = rd('khung.html').replace('/*THREE*/', rd('three_r128_orbit.html')).replace('/*LOGO*/', logo) \
    .replace('/*DATA*/', 'const D=' + json.dumps(data, ensure_ascii=False) + ';')
open(os.path.join(H, '..', 'index.html'), 'w', encoding='utf8').write(out)
nw = sum(r['sl'] for d in data['phong_ban'] for r in d.get('vai_tro', []))
print(f"index.html {len(out)//1024} KB · {len(ids)} phòng/đối tác · {len(qts)} QT · {len(data['luong'])} luồng · {nw} nhân viên")
for q in sorted(qts):
    n = sum(1 for l in data['luong'] if l['qt'] == q)
    print(q, n, 'luồng') if n else print(q, 'CHƯA CÓ LUỒNG')
