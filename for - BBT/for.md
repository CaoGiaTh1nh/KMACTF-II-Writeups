![alt text](image.png)

- Tải challenge về dưới dạng excel, rồi  bật `filter` lên rồi trả lời theo câu hỏi

[Câu 1/15] Cặp endpoint.name và src.process.user duy nhất trong dataset là gì? — Format: HOSTNAME, username

![alt text](image-1.png)

>WS-MAC-001, jsmith

[Câu 2/15] Process nào là parent trực tiếp của osascript PID 86409? — Format: process_name


`src.process.pid` &rarr; lọc giá trị 86409, kiểm tra cột parent 
![alt text](image-2.png)

> zsh

[Câu 3/15] Tên file .plist duy nhất vừa có File Creation/Modification dưới thư mục Library/LaunchAgents của user đã xác định ở câu 1, vừa được tham chiếu bởi launchctl load là gì? — Format: filename.plist
![alt text](image-3.png)
> com.xrtxmxnpizcvdkuq.plist

[Câu 4/15] Trong DNS telemetry của các curl process thực hiện eth_call, giá trị duy nhất của event.dns.request là domain nào? — Format: domain.tld 

`src.process.name` &rarr; chọn `curl`
rồi tìm `eth_call`
![alt text](image-4.png)
>polygon.drpc.org

[Câu 5/15] Domain nào xuất hiện trong cả ba nhóm Process Creation có command line chứa &bmodule, &connect và &task? — Format: domain.tld

Cột `event.type` chọn `Process Creation` rồi tìm &bmodule, ....

![alt text](image-5.png)
>67sixcebeh.surf


[Câu 6/15] Trong các Process Creation có target command line trực tiếp chứa . authonly (không có prefix sh -c), giá trị duy nhất của tgt.process.name là gì? — Format: utility_name

![alt text](image-6.png)
>dscl


[Câu 7/15] Trong command của target process cat đọc từ thư mục Library/Keychains của user đã xác định ở câu 1, tên file nguồn là gì? — Format: filename

- Cột tgt.process.name , chọn cat

![alt text](image-7.png)
>login.keychain-db

[Câu 8/15] Giá trị duy nhất của trường JSON params[0].to trong các target curl command thực hiện eth_call là gì? — Format: 0x0123456789abcdef...

![alt text](image-8.png)
>0xA3a603F8a454a9c905b4c579Bb72628F7C15C2A0

[Câu 9/15] Có bao nhiêu unique tgt.process.uid trong các Process Creation có tgt.process.name=curl và command chứa &task? — Format: 123

Cột event.type &rarr; chọn `Process Creation`

Cột tgt.process.name lọc `curl`
lọc &task, xong copy cột đó sang sheet mới, chọn `Remove Du...`
![alt text](image-10.png)
![alt text](image-9.png)
>642

[Câu 10/15] Sau khi dùng đúng bộ lọc của câu 9, giá trị src.process.pid nào có số record lớn nhất? — Format: 12345

![alt text](image-11.png)
>87990

[Câu 11/15] Trong bài phân tích của NetbyteSEC chứa smart contract tìm được ở câu 8, kỹ thuật lưu và truy xuất C2 từ blockchain được gọi là gì? — Format: TechniqueName

![alt text](image-12.png)
>EtherHiding

[Câu 12/15] Trong chính bài phân tích của NetbyteSEC đó, tên viết tắt của malware family được tác giả xác định cho smodule là gì? — Format: FAMILY
![](image-13.png)
>AMOS

[Câu 13/15] Địa chỉ Polygon operator wallet được bài phân tích của NetbyteSEC liệt kê là gì? — Format: 0x0123456789abcdef0123456789abcdef01234567

![](image-14.png)
>0x363aeaf1f67f1fb7abddc3f9806a301f1c64abe3

[Câu 14/15] Theo bảng lịch sử C2 trong bài phân tích của NetbyteSEC, domain tìm được ở câu 5 được ghi nhận với vai trò current / live vào ngày UTC nào? — Format: YYYY-MM-DD

![alt text](image-15.png)
>2026-07-21


[Câu 15/15] Domain Cloudflare Pages nào được NetbyteSEC nêu là nơi phục vụ lure macOS mà họ điều tra trong tháng 7/2026? — Format: subdomain.example
![alt text](image-16.png)
>25382ea9.trustkey-otcheckv1.pages.dev

![alt text](image-17.png)
> KMACTF{co_gai_nam_ay_anh_tung_thuong}