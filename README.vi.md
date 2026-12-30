# sh1-nx-lsfg

Bản tối ưu **Silent Hill (PS1)** cho Nintendo Switch đời đầu, làm trên bản port [DerilDX/silent-hill-decomp-nx](https://github.com/DerilDX/silent-hill-decomp-nx).

Người tối ưu: **Ninh Trần** · [English](README.md)

> Đây là mã nguồn để tham khảo, chưa phải bản cài sẵn. Chưa thử dựng lại từ kho này.

## Đã tối ưu và cải thiện

| Phần | Trước | Sau |
|---|---|---|
| fps thật lúc chơi | 12–13 | **54–60** |
| GPU, cảnh nặng | 24,8 ms | **14,2 ms** |
| GPU, cảnh thứ hai | 19,4 ms | **11 ms** |
| fps nhờ riêng PGO | 50 | **55** |

- **Rung HD:** rung theo từng cú đánh và theo tiếng động trong game, dùng cả hai motor ([hd-rumble-nx](https://github.com/galasat1/hd-rumble-nx)).
- Shader gọn cho hình y hệt: bỏ phần tính của hiệu ứng đang tắt.
- Phim .AVI có sinh khung; lúc chơi đủ 60 thật thì LSFG tự nghỉ.
- Sửa lỗi văng khi chết trong hẻm.

Không ép xung, không giảm hình. Mới thử 9 trong 43 màn. Số đo trên một máy Switch V1, ở các cảnh đã ghi; chưa chơi trọn game.

fps hiển thị có tính khung do LSFG sinh ra. Độ trễ bấm nút vẫn theo fps thật.

## Trong kho có gì

- `src/`: script vá và mã viết thêm.

Đây là phần sửa thêm, không phải bản port đầy đủ. Bạn cần mã của [DerilDX/silent-hill-decomp-nx](https://github.com/DerilDX/silent-hill-decomp-nx), bản game của riêng mình và thư viện [lsfg-nx-x3](https://github.com/galasat1/lsfg-nx-x3). Script lấy từ máy phát triển nên phải sửa lại đường dẫn.

**Không có file game, NRO hay `Lossless.dll`.**

## Ghi công

- Bản port gốc: [DerilDX/silent-hill-decomp-nx](https://github.com/DerilDX/silent-hill-decomp-nx) (GPL-3.0). Đưa game lên Switch là công của họ.
- LSFG là công nghệ của Lossless Scaling (THS); nguồn mã xem ở lsfg-nx-x3.

## Giấy phép

Copyright (C) 2026 Ninh Trần, cho phần mã viết thêm. GPL-3.0-or-later. Phần của bản port gốc giữ giấy phép GPL-3.0.

## Bản quyền và miễn trừ trách nhiệm

- Phần mã do dự án này viết thuộc bản quyền của Ninh Trần. **Ai dùng lại phần mã này đều phải ghi danh "Ninh Trần" kèm link https://github.com/galasat1/sh1-nx-lsfg**, giữ tệp [NOTICE](NOTICE) và tuân theo GPL-3.0 (điều khoản bổ sung theo mục 7b).
- Tên game, hình ảnh, âm thanh, nội dung và nhãn hiệu thuộc về chủ sở hữu tương ứng. Dự án không liên kết và không được bảo trợ bởi các hãng game, Nintendo hay Lossless Scaling.
- Kho này không cung cấp game và không ủng hộ vi phạm bản quyền. Chỉ dùng với bản game bạn sở hữu hợp pháp, và tự kiểm tra luật nơi bạn sống.
- Mã được cung cấp nguyên trạng, **không có bất kỳ bảo hành nào**. Chạy homebrew hoặc ép xung có thể gây treo máy, mất dữ liệu, hỏng máy hoặc bị khoá tài khoản. Bạn tự chịu rủi ro; trong phạm vi luật cho phép, tác giả không chịu trách nhiệm về thiệt hại phát sinh.
- Nếu bạn là chủ bản quyền và thấy nội dung cần gỡ, hãy mở Issue để được xem xét.
