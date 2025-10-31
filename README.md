# 🏛️ Virtual Museum of Money - Bảo tàng tiền tệ ảo

Website bảo tàng ảo về lịch sử phát triển của tiền tệ, từ thời cổ đại đến kỷ nguyên blockchain. Ứng dụng được xây dựng với React (frontend) và Flask (backend).

## 📋 Mô tả dự án

Đây là một trang web tương tác kiểu **scroll storytelling** với hiệu ứng parallax, cho phép người dùng khám phá 5 giai đoạn lịch sử tiền tệ:

1. **Tiền tệ cổ đại** - Vỏ sò, kim loại quý
2. **Tiền giấy và ngân hàng** - Chứng chỉ giá trị đầu tiên
3. **Hệ thống tín dụng** - Ngân hàng hiện đại
4. **Thẻ & ví điện tử** - Thanh toán số
5. **Crypto & Blockchain** - Tương lai tiền tệ

## 🎨 Tính năng

✅ Scroll storytelling với hiệu ứng mượt mà  
✅ Responsive design (desktop & mobile)  
✅ Timeline navigation theo dõi vị trí  
✅ Fade-in animation khi cuộn  
✅ 5 phòng trưng bày với dữ liệu chi tiết  
✅ API backend với Flask  
✅ Thiết kế UI/UX hiện đại với tông màu vàng đồng - xám bạc - xanh lam fintech  

## 🛠️ Công nghệ sử dụng

### Frontend
- **React** 18.2.0
- **Vite** - Build tool
- **CSS3** - Styling với animations

### Backend
- **Python** 3.x
- **Flask** 3.0.0
- **Flask-CORS** - Hỗ trợ CORS

## 📁 Cấu trúc thư mục

```
mlnprj/
├── backend/
│   ├── app.py              # Flask API server
│   └── requirements.txt    # Python dependencies
│
└── frontend/
    ├── src/
    │   ├── components/
    │   │   └── GallerySection.jsx    # Component phòng trưng bày
    │   ├── services/
    │   │   └── api.js               # API service
    │   ├── App.jsx                  # Main App component
    │   ├── App.css                  # Styling
    │   └── main.jsx                 # Entry point
    ├── index.html
    ├── package.json
    └── vite.config.js
```

## 🚀 Hướng dẫn cài đặt và chạy

### 1. Cài đặt Backend (Flask)

```powershell
# Di chuyển vào thư mục backend
cd backend

# Tạo môi trường ảo (tùy chọn nhưng khuyến nghị)
python -m venv venv

# Kích hoạt môi trường ảo
.\venv\Scripts\activate

# Cài đặt dependencies
pip install -r requirements.txt

# Chạy Flask server
python app.py
```

Backend sẽ chạy tại: **http://localhost:5000**

### 2. Cài đặt Frontend (React)

Mở terminal mới (giữ backend đang chạy):

```powershell
# Di chuyển vào thư mục frontend
cd frontend

# Cài đặt dependencies
npm install

# Chạy development server
npm run dev
```

Frontend sẽ chạy tại: **http://localhost:3000**

## 📡 API Endpoints

### Backend API (Port 5000)

| Method | Endpoint | Mô tả |
|--------|----------|-------|
| GET | `/api/galleries` | Lấy danh sách tất cả các phòng trưng bày |
| GET | `/api/galleries/<id>` | Lấy chi tiết một phòng trưng bày |

### Ví dụ Response

```json
{
  "id": "ancient-money",
  "title": "Khởi nguyên của tiền tệ",
  "era": "Tiền tệ cổ đại",
  "description": "...",
  "items": [...],
  "media": {
    "bgColor": "#1b1410",
    "accentColor": "#C9A552"
  },
  "timeline": {
    "start": "2000 BC",
    "end": "500 BC"
  }
}
```

## 🎨 Color Palette

- **Vàng đồng (Gold Bronze)**: `#C9A552` - Kim loại quý, tiền cổ
- **Xám bạc (Silver Gray)**: `#BFC5CA` - Tiền xu, ngân hàng
- **Xanh lam Fintech**: `#0F4C81`, `#1F4F7B` - Tài chính hiện đại
- **Nền tối (Dark BG)**: `#0D1117`, `#10121A` - Background chính

## 🖥️ Yêu cầu hệ thống

- **Node.js**: >= 16.x
- **Python**: >= 3.8
- **npm**: >= 8.x
- **pip**: Latest version

## 📝 Ghi chú

1. **Đảm bảo backend chạy trước** khi khởi động frontend
2. Backend mặc định chạy port **5000**, frontend port **3000**
3. CORS đã được cấu hình sẵn cho phép frontend gọi API
4. Nếu thay đổi port backend, cập nhật `API_BASE_URL` trong `frontend/src/services/api.js`

## 🐛 Troubleshooting

### Lỗi kết nối API
- Kiểm tra backend đã chạy: `http://localhost:5000/api/galleries`
- Kiểm tra CORS đã bật trong Flask

### Frontend không hiển thị dữ liệu
- Mở DevTools (F12) → Console để xem lỗi
- Kiểm tra Network tab xem API call có thành công không

### Port đã được sử dụng
- Backend: Thay đổi port trong `app.py`: `app.run(port=5001)`
- Frontend: Thay đổi port trong `vite.config.js`

## 📚 Tài liệu tham khảo

- [React Documentation](https://react.dev/)
- [Vite Documentation](https://vitejs.dev/)
- [Flask Documentation](https://flask.palletsprojects.com/)

## 👨‍💻 Tác giả

Dự án được phát triển bởi lập trình viên fullstack với chuyên môn React, Python và UI/UX design.

## 📄 License

MIT License - Tự do sử dụng cho mục đích học tập và phát triển.

---

**Chúc bạn khám phá thú vị cùng Virtual Museum of Money! 🏛️💰**
