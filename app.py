from flask import Flask, render_template

app = Flask(__name__)

# dữ liệu danh mục và thiết bị con
categories = [
    {
        "id": 1,
        "name": "Máy Tính",
        "devices": [
            {"id": 10, "name": "Driver Máy Ráp", "doc": ""},
            {"id": 11, "name": "Sửa lỗi Taskbar trên windows", "doc": "docs/sualoitaskbar.html"},
            {
                "id": 12,
                "name": "Các lệnh tinh chỉnh trên windows",
                "doc": "",
                "subdevices": [
                    {"id": 121, "name": "Cài đặt nhập User khi thao tác", "doc": "docs/Cai-Dat-Nhap-User-Khi-Thao-Tac.pdf"},
                    {"id": 122, "name": "Chặn cài đặt và gỡ cài đặt trên control Panel", "doc": "docs/Chan-Cai-Dat-Va-Go-Chuong-Trinh-Trong-ControlPanel.pdf"},
                    {"id": 123, "name": "Lện Run trên máy tính", "doc": "docs/Lenh-Run.pdf"},
                    {"id": 124, "name": "Tạo User cho người dùng cấp dưới", "doc": "docs/Tao-User-Cho-Nguoi-Dung-Cap-Duoi.pdf"},


                ]
            },
            {"id": 13, "name": "Cài phần mềm cho máy kiểm kim", "doc": "docs/Cài đặt phần mềm máy kiểm kim.pdf"},
            {"id": 14, "name": "Nâng cấp windowns từ bản thường lên Pro", "doc": "docs/nangcapmaytinh.html"},
            {
                "id":15,
                "name":"Các File .Bat",
                "doc":"",
                "subdevices":[

                    {"id":150,"name": "File xoá rác","doc":"docs/XoaRac.bat"},
                    {"id":151,"name": "File Update Time ","doc":"docs/Update_time.bat"},
                    {"id":152,"name": "File Mở ActiveWindows","doc":"docs/Mo_ActiveWindows.bat"},
                    {"id":153,"name": "File Xoá gỡ cài đặt ActiveWindows","doc":"docs/XoaGoSetingActiveWindows.bat"},




                ]


            }

        ]
    },
    {
        "id": 2,
        "name": "Máy In -  Máy Photo",
        "devices": [
            {"id": 20, "name": "Máy in chấm công", "doc": ""},
            {"id": 21, "name": "Máy in Puma", "doc": ""},
            {"id": 22, "name": "Reset máy in", "doc": ""},
            {"id": 23, "name": "Zebra - ZT421 - 300DPI - ZPL", "doc": ""},
            {"id": 24, "name": "Zebra-ZT21023-DPI", "doc": ""},
            {"id": 25, "name": "Cách Xoá driver máy in", "doc": ""},
            {"id": 26, "name": "Khắc phục không share máy in được", "doc": ""},
            {"id": 27, "name": "Máy cân MU", "doc": ""},
            {"id": 28, "name": "Máy Photo", "doc": ""},
            {"id": 29, "name": "Máy In Argox ", "doc": ""},
            {"id": 30, "name": "Máy In Cannon L11121E", "doc": ""}


        ]
    },
   
    {
        "id": 3,
        "name": "Máy chiếu",
        "devices": [
            {"id": 30, "name": "Epson EB-S41", "doc": ""}
        ]
    },
    {
        "id": 4,
        "name": "Máy Cân",
        "devices": [
            {"id": 40, "name": "Canon LBP2900", "doc": ""},
        ]
    },
      {
        "id": 5,
        "name": "Andon",
        "devices": [
            {"id": 50, "name": "Andon Xưởng E", "doc": ""},
            {"id": 51, "name": "Andon Xưởng A,B,C,D", "doc": ""},
            {"id": 52, "name": "File cài đặt âm thanh vào mạch", "doc": ""},


        ]
    },
        {
        "id": 6,
        "name": "Âm Thanh Hội Trường",
        "devices": [
            {"id": 60, "name": "Hội Trường", "doc": ""},
            {"id": 61, "name": "Andon Xưởng A,B,C,D", "doc": ""},

        ]
    },
       {
        "id": 7,
        "name": "Máy Vân Tay Đóng gói",
        "devices": [
            {"id": 70, "name": "Vân Tay Đóng Gói", "doc": ""},
        ]
    },
        {
        "id": 8,
        "name": "Phần Mềm",
        "devices": [
            {"id": 80, "name": "Cài Seafile trên ipad", "doc": ""},
            {"id": 81, "name": "Lỗi file midas.dll", "doc": ""},
            {"id": 82, "name": "OA-EMobile", "doc": ""},
        ]
    },
        {
        "id": 9,
        "name": "Wifi ",
        "devices": [
            {"id": 90, "name": "Cài phần mềm reset wifi", "doc": ""},
            {"id": 91, "name": "Hướng dẫn cài đặt WIFI MOTOROLA 1", "doc": ""},
            {"id": 92, "name": "Reset và Firmware wifi, cấu hình wifi", "doc": ""},
        ]
    },
      {
        "id": 10,
        "name": "Mail ",
        "devices": [
            {"id": 100, "name": "Cài phần mềm reset wifi", "doc": ""},
            {"id": 101, "name": "Thay đổi chữ ký mail","doc":""},
        ]
    },
    
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/categories")
def category_list():
    return render_template("categories.html", categories=categories)

@app.route("/category/<int:cat_id>")
def device_list(cat_id):
    category = next((c for c in categories if c["id"] == cat_id), None)
    if category:
        return render_template("devices.html", category=category)
    return "Không tìm thấy danh mục", 404

# @app.route("/device/<int:dev_id>")
# def device_detail(dev_id):
#     device = None
#     for cat in categories:
#         for d in cat["devices"]:
#             if d["id"] == dev_id:
#                 device = d
#                 break
#     if device:
#         return render_template("device_detail.html", device=device)
    return "Không tìm thấy thiết bị", 404
#

@app.route("/device/<int:dev_id>")
def device_detail(dev_id):
    for cat in categories:
        for d in cat["devices"]:
            if d["id"] == dev_id:
                return render_template("device_detail.html", device=d)
            # Kiểm tra subdevices
            if "subdevices" in d:
                for sub in d["subdevices"]:
                    if sub["id"] == dev_id:
                        return render_template("device_detail.html", device=sub)
    return "Không tìm thấy thiết bị", 404

if __name__ == "__main__":
    app.run(debug=True)
