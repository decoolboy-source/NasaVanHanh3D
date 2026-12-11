# Mô hình 3D vận hành doanh nghiệp NASA – 14 quy trình ISO (R04)

Văn phòng NASA 2 tầng, mỗi tầng 500 m² (25 × 20 m), và xưởng sản xuất 5.000 m² (100 × 50 m) ở địa điểm riêng, có nhà điều hành xưởng 3 tầng phía trước, mỗi tầng 24 × 14 m (quản lý công trình, tổ thi công, bảo hành, họp giao ban, quản đốc xưởng và quản lý kho; tầng 3 để trống), minh họa các phòng ban của Công ty TNHH Kỹ thuật và Thương mại Dịch vụ NASA theo Sổ tay quy trình NASA-ST01 (bản chưa ban hành, hiệu lực dự kiến 01/01/2027). Nhân viên theo vai trò di chuyển giữa các phòng, mang hồ sơ, tiền, vật tư, tờ trình duyệt đúng theo các bước QT-01 → QT-14. Mô hình là nền để xây AI agent hỗ trợ từng phòng ban.

**Xem trực tuyến:** https://decoolboy-source.github.io/NasaVanHanh3D/ (mở bằng Chrome; giữ chuột trái để xoay, chuột phải để dời, cuộn để phóng to; bấm vào phòng để xem chức năng và đề xuất agent).

![Phối cảnh R00](preview.png)

## Nội dung
- `index.html`: mô hình bản R04 (12/12/2026: thêm nhà điều hành xưởng 3 tầng trước xưởng; các bản trước dựng lại từ *_R00.* 3 tầng, *_R01.* 2 tầng, *_R02.* tách xưởng, *_R03.* văn phòng 2 tầng + xưởng 5.000 m²), một file tự chứa, chạy không cần mạng.
- `3D_nguon/nasa_vanhanh.json`: dữ liệu chung cho mô hình và cho việc xây agent: 18 phòng ban + 5 đối tác ngoài, 14 quy trình với từng bước, 94 lượt chuyển giao giữa các phòng, đề xuất agent cho từng phòng.
- `3D_nguon/khung.html`: giao diện và chuyển động; `build_3d.py`: kiểm tra dữ liệu rồi ghép thành `index.html`; logo; three.js r128 + OrbitControls (giấy phép MIT).

Dựng lại: `cd 3D_nguon && python build_3d.py`

Bố trí phòng trong tòa nhà là sơ đồ minh họa, không phải mặt bằng văn phòng thực tế. Chữ tím là phần đề xuất, chưa có trong quy trình ban hành.
