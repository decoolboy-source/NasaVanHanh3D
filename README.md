# Mô hình 3D vận hành doanh nghiệp NASA – 14 quy trình ISO (R02)

Khối văn phòng 2 tầng và xưởng sản xuất ở địa điểm riêng minh họa các phòng ban của Công ty TNHH Kỹ thuật và Thương mại Dịch vụ NASA theo Sổ tay quy trình NASA-ST01 (bản chưa ban hành, hiệu lực dự kiến 01/01/2027). Nhân viên theo vai trò di chuyển giữa các phòng, mang hồ sơ, tiền, vật tư, tờ trình duyệt đúng theo các bước QT-01 → QT-14. Mô hình là nền để xây AI agent hỗ trợ từng phòng ban.

**Xem trực tuyến:** https://decoolboy-source.github.io/NasaVanHanh3D/ (mở bằng Chrome; giữ chuột trái để xoay, chuột phải để dời, cuộn để phóng to; bấm vào phòng để xem chức năng và đề xuất agent).

![Phối cảnh R00](preview.png)

## Nội dung
- `index.html`: mô hình bản R02 (11/12/2026: tách xưởng sản xuất, kho, giao nhận ra địa điểm riêng; R01 2 tầng chung một tòa nhà lưu ở *_R01.*, R00 3 tầng ở *_R00.*), một file tự chứa, chạy không cần mạng.
- `3D_nguon/nasa_vanhanh.json`: dữ liệu chung cho mô hình và cho việc xây agent: 18 phòng ban + 5 đối tác ngoài, 14 quy trình với từng bước, 94 lượt chuyển giao giữa các phòng, đề xuất agent cho từng phòng.
- `3D_nguon/khung.html`: giao diện và chuyển động; `build_3d.py`: kiểm tra dữ liệu rồi ghép thành `index.html`; logo; three.js r128 + OrbitControls (giấy phép MIT).

Dựng lại: `cd 3D_nguon && python build_3d.py`

Bố trí phòng trong tòa nhà là sơ đồ minh họa, không phải mặt bằng văn phòng thực tế. Chữ tím là phần đề xuất, chưa có trong quy trình ban hành.
