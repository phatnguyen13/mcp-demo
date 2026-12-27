# Cho con AI tự bật đèn bằng MCP

Code trong video "Mình làm shipper cho con AI" của PhatStory. Một server MCP 16 dòng, một client 20 dòng, chạy được liền.

## Cài

Cần Python 3.11 trở lên.

```bash
git clone https://github.com/phatnguyen13/mcp-demo.git
cd mcp-demo
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Windows thì thay dòng `source` bằng `.venv\Scripts\activate`.

## Chạy

Hỏi server coi có gì xài:

```bash
python client.py
```

```
set_light - Turn on the light in the AI's room.
color: hex like #RRGGBB. brightness: 0 to 1.
```

Gọi món:

```bash
python client.py set_light '{"color": "#FFB36B", "brightness": 0.85}'
```

```
Light is on: #FFB36B at 85%
```

Lệnh này viết cho bash hoặc zsh. PowerShell và cmd xử lý dấu nháy kiểu khác, nên trên Windows chạy bằng Git Bash hoặc WSL cho dễ.

"Cái đèn" ở đây là file `stage.json`. Server ghi màu với độ sáng vô đó, còn căn phòng trong video đọc file đó ra để lên màu.

## Trong này có gì

| File | Để làm gì |
| --- | --- |
| `server.py` | Server của cái đèn, có đúng một tool là `set_light` |
| `client.py` | Bật server lên, hỏi menu, rồi gọi món |
| `tap.py` | Đứng giữa hai bên, chép lại từng tin nhắn vô `wire.jsonl` |
| `wire.example.jsonl` | Log thật của lần chạy trong video |

`client.py` không có con AI nào bên trong. Bạn tự gõ tên tool với tham số, đúng chỗ mà con AI sẽ điền.

## Đổi thành thứ của bạn

Sửa hàm `set_light` trong `server.py` thành việc khác, như coi lịch hay tưới cây. Nhớ viết kỹ phần mô tả trong `"""..."""`, vì con AI dựa vô đó để biết khi nào xài và điền cái gì.
