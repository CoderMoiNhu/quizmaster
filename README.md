# QuizMaster — thư viện JSON tự cập nhật

## Chạy trên máy Windows
1. Giải nén ZIP, mở thư mục QuizMaster bằng VS Code.
2. Mở Terminal (Ctrl+`), chạy `python server.py` (hoặc `py server.py`).
3. Mở http://localhost:8000. Không mở index.html bằng nhấp đúp: trình duyệt hạn chế fetch file://.
4. Tạo file JSON trong `decks/`, bấm **Cập nhật đề** hoặc F5. Server tự quét thư mục, không cần sửa manifest hay HTML. Dừng server bằng Ctrl+C. Python chỉ dùng để xem trước; học sinh không cần cài Python.

## Đăng online bằng GitHub Pages (repository công khai, không cần database)
1. Sao lưu website cũ và xuất **Sao lưu đầy đủ** trước khi cập nhật. Giữ cùng địa chỉ website nếu muốn giữ localStorage.
2. Đặt toàn bộ nội dung thư mục QuizMaster vào ROOT repository (không đặt lồng thêm QuizMaster/). Nhớ cả thư mục ẩn `.github/workflows/deploy.yml`. Dùng git push hoặc tạo/upload từng file trên GitHub. Nếu đang có workflow Pages cũ, điều chỉnh/gỡ workflow trùng để tránh hai workflow cùng deploy.
3. Trong repository, vào Settings → Pages → Build and deployment → Source → **GitHub Actions**.
4. Commit/push lên nhánh mặc định, hoặc Actions → QuizMaster - Build and deploy → Run workflow. Nếu bước kiểm tra JSON thất bại, xem log và sửa file; website đã triển khai trước đó không bị thay bằng bản lỗi.
5. Sau khi workflow xanh, mở link Pages. Sau này chỉ cần thêm/sửa/xóa file `.json` trong `decks/` rồi commit/push, chờ deployment hoàn tất, học sinh tải lại trang hoặc bấm **Cập nhật đề**. Manifest tự sinh lúc build, không cần sửa thủ công.

GitHub Pages là website công khai: nội dung đề và đáp án có thể đọc được. Không đưa tên học sinh, thông tin cá nhân, webhook bí mật hay dữ liệu tiến độ vào repository. LocalStorage riêng cho từng trình duyệt và origin, không đồng bộ thiết bị. Không tự triển khai lên repository của bạn từ cuộc trò chuyện này.

## Hosting tĩnh khác
Chạy `python generate_manifest.py` trước khi upload hoặc cấu hình lệnh đó trong build của hosting; publish index.html và thư mục decks/ (bao gồm manifest.json). Nếu hosting chỉ upload file mà không có build tự động, phải chạy lệnh lại sau khi thêm/xóa file; trình duyệt không tự liệt kê thư mục được. Có thể dùng Live Server sau khi tạo manifest, nhưng Live Server không tự tạo lại manifest.

## Thêm chuyên đề mới
Ví dụ tạo `decks/toan7-phan-so.json` (không cần thay đổi HTML):

```json
{
  "id": "deck-toan7-phan-so",
  "title": "Phân số",
  "subject": "Toán 7",
  "questions": [
    {
      "id": "ps-1",
      "question": "Tính $\\frac{1}{2}+\\frac{1}{2}$",
      "options": ["$1$", "$2$", "$0$", "$\\frac{1}{4}$"],
      "answer": 0,
      "explanation": "Hai phân số cùng mẫu nên cộng tử số."
    }
  ]
}
```
- Mỗi file là một đối tượng JSON, 1–5000 câu, tên file chữ ASCII/số/-/_ và đuôi .json. `manifest.json` là tên dành riêng. Không đặt file sao lưu vào decks/.
- `answer`: 0=A, 1=B, 2=C, 3=D; hỗ trợ 2–10 lựa chọn và chữ A–J. LaTeX trong JSON cần `\\` cho mỗi dấu gạch chéo ngược.
- ID đề duy nhất, ổn định. Không có id thì lấy tên file (không gồm .json). Nếu đổi tên file mà không có id, hệ thống coi là đề mới. Giữ ID từng câu ổn định để lưu tiến độ. Nếu không có ID câu, hệ thống tạo theo vị trí; nên thêm ID trước khi phát hành và không đổi thứ tự câu không ID. Nếu sửa nội dung/đáp án, câu đó được mở lại; lịch sử tích lũy vẫn giữ.
- Nút Nạp đề trên web chỉ nạp đề riêng của trình duyệt, không sửa file trên hosting. Đề chung có thể ẩn riêng, hiện lại bằng Nạp đề → Hiện lại đề đã ẩn. Xóa file đề chung sẽ ẩn đề khi đồng bộ thành công, giữ lịch sử tại máy; thêm lại cùng ID sẽ phục hồi.
- Khi lỗi mạng hoặc file đề lỗi, web giữ bộ đề lần đồng bộ thành công gần nhất trên trình duyệt nếu có. Lần đầu chưa có dữ liệu thì cần kết nối thành công. KaTeX vẫn dùng CDN; không có Internet có thể hiển thị công thức thô.
- Các khóa localStorage V3/V4 cũ được đọc để chuyển tiến độ; dùng cùng URL/origin. Nên sao lưu trước khi thay phiên bản. Dữ liệu trình duyệt có giới hạn và có thể mất khi xóa bộ nhớ.
