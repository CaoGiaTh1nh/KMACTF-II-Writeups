Challenge là một web Rubik có 2 stage: 2x2x2 rồi 3x3x3. Khi bấm First turn, cube bị xáo ngẫu nhiên và có giới hạn thời gian
![alt text](image.png)
- Frontend đang lấy dữ liệu lượt chơi từ backend thông qua API

![alt text](image-1.png)

- F12 → Network
- Ngay sau khi bắt đầu stage, xuất hiện request `start`. Trong phần Response, server trả về JSON
- Với json này thu được chuỗi move mà server đã dùng để xáo
-> Từ đây dùng AI viết script `console` để auto solve 

![alt text](image-2.png)

Tương tự ở vòng 3x3x3
![alt text](image-3.png)


![alt text](image-4.png)
>KMACTF{tw1st_th3_cl0ck_b4ck}