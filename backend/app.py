from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Dữ liệu 5 phòng trưng bày
GALLERIES = [
    {
        "id": "ancient-money",
        "title": "Khởi nguyên của tiền tệ",
        "era": "Tiền tệ cổ đại",
        "description": "Giai đoạn con người sử dụng vỏ sò, kim loại quý như vật ngang giá. Đây là thời kỳ tiền tệ mang giá trị nội tại, được chấp nhận rộng rãi trong các cộng đồng khác nhau. Từ vỏ sò Cowry ở châu Phi và châu Á, đến các thỏi đồng, bạc ở Trung Hoa và Địa Trung Hải, con người đã dần hình thành khái niệm về vật ngang giá chung để trao đổi hàng hóa và dịch vụ.",
        "items": [
            {
                "name": "Vỏ sò Cowry",
                "origin": "Châu Phi, châu Á",
                "note": "Dùng làm vật trao đổi phổ biến nhất thời cổ đại, dễ mang theo và đếm"
            },
            {
                "name": "Thỏi đồng",
                "origin": "Trung Hoa cổ (~2000 BC)",
                "note": "Tiền kim loại đầu tiên, hình dáng dao, xẻng"
            },
            {
                "name": "Đồng xu vàng Lydia",
                "origin": "Tiểu Á (~600 BC)",
                "note": "Đồng xu kim loại tiêu chuẩn đầu tiên trên thế giới"
            },
            {
                "name": "Đá Rai",
                "origin": "Đảo Yap, Thái Bình Dương",
                "note": "Đá khổng lồ dùng làm tiền tệ, thể hiện quyền lực"
            }
        ],
        "media": {
            "image": "/images/ancient-shells.png",
            "bgColor": "#1b1410",
            "accentColor": "#C9A552"
        },
        "timeline": {
            "start": "2000 BC",
            "end": "500 BC"
        }
    },
    {
        "id": "paper-money",
        "title": "Từ kim loại đến chứng chỉ giá trị",
        "era": "Tiền giấy và ngân hàng đầu tiên",
        "description": "Sự ra đời của tiền giấy đánh dấu bước ngoặt quan trọng trong lịch sử tiền tệ. Từ các ghi chú nợ của thương nhân, đến chứng chỉ gửi vàng tại ngân hàng, cuối cùng trở thành tiền giấy được chính phủ bảo chứng. Trung Quốc thời nhà Đường và nhà Tống là nơi đầu tiên phát hành tiền giấy (Jiaozi), sau đó lan sang châu Âu. Niềm tin vào cơ chế bảo chứng giá trị là nền tảng của hệ thống tiền giấy.",
        "items": [
            {
                "name": "Jiaozi",
                "origin": "Trung Quốc (~1000 AD)",
                "note": "Tiền giấy đầu tiên trên thế giới"
            },
            {
                "name": "Banco di Rialto",
                "origin": "Venice, Ý (1587)",
                "note": "Ngân hàng công cộng đầu tiên ở châu Âu"
            },
            {
                "name": "Bank of England Note",
                "origin": "Anh Quốc (1694)",
                "note": "Tiền giấy ngân hàng trung ương đầu tiên"
            },
            {
                "name": "Assignat",
                "origin": "Pháp (1789)",
                "note": "Tiền giấy thời Cách mạng Pháp, bài học về lạm phát"
            }
        ],
        "media": {
            "image": "/images/paper-money.png",
            "bgColor": "#1a1410",
            "accentColor": "#C9A552"
        },
        "timeline": {
            "start": "1000 AD",
            "end": "1800 AD"
        }
    },
    {
        "id": "credit-system",
        "title": "Tín dụng và mở rộng giao dịch",
        "era": "Hệ thống tín dụng",
        "description": "Thế kỷ 19-20 chứng kiến sự phát triển mạnh mẽ của hệ thống ngân hàng hiện đại. Tài khoản ngân hàng, séc, chuyển khoản điện tín trở thành công cụ giao dịch phổ biến. Ngân hàng trung ương ra đời với vai trò điều tiết chính sách tiền tệ, kiểm soát lạm phát và ổn định hệ thống tài chính. Tín dụng thương mại mở rộng, cho phép doanh nghiệp và cá nhân vay vốn để phát triển, thúc đẩy kinh tế toàn cầu.",
        "items": [
            {
                "name": "Séc ngân hàng",
                "origin": "Anh, Mỹ (1800s)",
                "note": "Phương thức thanh toán không dùng tiền mặt đầu tiên"
            },
            {
                "name": "Hệ thống Federal Reserve",
                "origin": "Hoa Kỳ (1913)",
                "note": "Ngân hàng trung ương Mỹ, định hình chính sách tiền tệ hiện đại"
            },
            {
                "name": "Bretton Woods Agreement",
                "origin": "Quốc tế (1944)",
                "note": "Hệ thống tiền tệ quốc tế dựa trên USD và vàng"
            },
            {
                "name": "SWIFT Network",
                "origin": "Toàn cầu (1973)",
                "note": "Hệ thống chuyển tiền điện tử liên ngân hàng quốc tế"
            }
        ],
        "media": {
            "image": "/images/credit-system.png",
            "bgColor": "#0f1419",
            "accentColor": "#BFC5CA"
        },
        "timeline": {
            "start": "1800",
            "end": "1980"
        }
    },
    {
        "id": "digital-payment",
        "title": "Tiền trong kỷ nguyên số hóa tiêu dùng",
        "era": "Thẻ & ví điện tử",
        "description": "Cuối thế kỷ 20 và đầu thế kỷ 21 đánh dấu cuộc cách mạng thanh toán số. Từ thẻ từ, thẻ chip, đến ví điện tử và thanh toán QR, tốc độ giao dịch tăng lên gấp bội. POS (Point of Sale), mobile banking, và các ứng dụng fintech như PayPal, Alipay, Momo thay đổi hoàn toàn cách người dùng chi tiêu. Trải nghiệm người dùng trở thành yếu tố cạnh tranh chính, tiền mặt dần bị thay thế bởi các phương thức thanh toán điện tử tiện lợi và an toàn hơn.",
        "items": [
            {
                "name": "Thẻ tín dụng Diners Club",
                "origin": "Hoa Kỳ (1950)",
                "note": "Thẻ tín dụng đầu tiên trên thế giới"
            },
            {
                "name": "Thẻ ATM/Debit",
                "origin": "Toàn cầu (1960s-1970s)",
                "note": "Rút tiền tự động, thanh toán trực tiếp từ tài khoản"
            },
            {
                "name": "PayPal",
                "origin": "Hoa Kỳ (1998)",
                "note": "Ví điện tử trực tuyến tiên phong"
            },
            {
                "name": "Apple Pay / Google Pay",
                "origin": "Toàn cầu (2014-2015)",
                "note": "Thanh toán không tiếp xúc qua smartphone"
            },
            {
                "name": "Alipay / WeChat Pay",
                "origin": "Trung Quốc (2004-2013)",
                "note": "Ví điện tử và siêu ứng dụng, thanh toán QR phổ biến nhất"
            }
        ],
        "media": {
            "image": "/images/digital-payment.png",
            "bgColor": "#0a0d14",
            "accentColor": "#1F4F7B"
        },
        "timeline": {
            "start": "1980",
            "end": "2020"
        }
    },
    {
        "id": "crypto-future",
        "title": "Tương lai của giá trị số",
        "era": "Crypto, CBDC, Blockchain",
        "description": "Blockchain và tiền mã hóa mở ra kỷ nguyên mới của tiền tệ phi tập trung. Bitcoin (2009) chứng minh khả năng tạo ra hệ thống tiền tệ không cần trung gian tin cậy. Ethereum và smart contract mở rộng khả năng ứng dụng của blockchain. Stablecoin giải quyết vấn đề biến động giá. Đồng thời, các ngân hàng trung ương nghiên cứu phát hành CBDC (Central Bank Digital Currency) - tiền số do nhà nước bảo chứng. Tương lai tiền tệ sẽ là sự cân bằng giữa phi tập trung và tập trung, giữa đổi mới công nghệ và quản lý rủi ro.",
        "items": [
            {
                "name": "Bitcoin",
                "origin": "Satoshi Nakamoto (2009)",
                "note": "Tiền mã hóa phi tập trung đầu tiên, proof-of-work"
            },
            {
                "name": "Ethereum",
                "origin": "Vitalik Buterin (2015)",
                "note": "Nền tảng smart contract, mở rộng ứng dụng blockchain"
            },
            {
                "name": "Stablecoin (USDT, USDC)",
                "origin": "Toàn cầu (2014-2018)",
                "note": "Tiền mã hóa ổn định giá trị, gắn với USD"
            },
            {
                "name": "DeFi (Decentralized Finance)",
                "origin": "Toàn cầu (2018-2020)",
                "note": "Tài chính phi tập trung, lending, DEX"
            },
            {
                "name": "CBDC - Digital Yuan",
                "origin": "Trung Quốc (2020)",
                "note": "Tiền số ngân hàng trung ương, thí điểm đầu tiên quy mô lớn"
            },
            {
                "name": "NFT & Web3",
                "origin": "Toàn cầu (2021)",
                "note": "Tài sản số duy nhất, sở hữu số trên blockchain"
            }
        ],
        "media": {
            "image": "/images/crypto-blockchain.png",
            "bgColor": "#0D1117",
            "accentColor": "#0F4C81"
        },
        "timeline": {
            "start": "2009",
            "end": "Tương lai"
        }
    }
]

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to Virtual Museum of Money API",
        "endpoints": {
            "galleries": "/api/galleries",
            "gallery_detail": "/api/galleries/<gallery_id>"
        }
    })

@app.route("/api/galleries", methods=["GET"])
def get_galleries():
    """Trả về danh sách tất cả các phòng trưng bày"""
    return jsonify(GALLERIES)

@app.route("/api/galleries/<gallery_id>", methods=["GET"])
def get_gallery(gallery_id):
    """Trả về chi tiết một phòng trưng bày theo ID"""
    gallery = next((g for g in GALLERIES if g["id"] == gallery_id), None)
    if gallery:
        return jsonify(gallery)
    return jsonify({"error": "Gallery not found"}), 404

if __name__ == "__main__":
    print("🏛️  Virtual Museum of Money API Server")
    print("📍 Running on http://localhost:5000")
    print("🔗 API Endpoints:")
    print("   - GET /api/galleries")
    print("   - GET /api/galleries/<id>")
    app.run(host="0.0.0.0", port=5000, debug=True)
