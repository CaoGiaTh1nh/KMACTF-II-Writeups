# Tổng quan
![](image.png)

- Chương trình checkflag 

![alt text](image-1.png)
- Vào main đọc sơ qua, thì luồng nó là  nhập input, xong đi qua các đoạn mã hóa, rồi check ciphertext với target để in `Correct` hoặc `Wrong`
# Phân tích
 
 ```
v12.m128_u64[0] = 0x408B602B6BDFD5EDLL;
v12.m128_u64[1] = 0x810EBBF651A0AC50uLL;
 ```
- Đoạn này thấy chương trình nạp 1 dữ liệu vào, viết ra là :

` ED D5 DF 6B 2B 60 8B 40  50 AC A0 51 F6 BB 0E 81 `

- Debug đoạn đó , sau khi đi qua `sub_7FF669E519A0` thì `RAX` được set = `0xE`
![alt text](image-3.png)

- Ở đây đưa chuỗi từ `[rsp+160h+var_120]` vào `xmm0`  , và  `eax` vào `xmm1`. Cụ thể là 
```
xmm0 = ED D5 DF 6B 2B 60 8B 40  50 AC A0 51 F6 BB 0E 81
xmm1 = 0E
xong rồi XOR 2 cái thông qua    :  xorps   xmm0, xmm1

```
![alt text](image-2.png)

![alt text](image-4.png)
- Kết quả thu lại là cái dữ liệu ban đầu truyền vào bị thay đổi

Test lại cho chắc bằng cyberchef thì giống kết quả
`E3 DB D1 65 25 6E 85 4E 5E A2 AE 5F F8 B5 00 8F`
![alt text](image-5.png)

Ở đoạn tiếp theo này, chương trình đơn giản là xử lí cái đuôi lúc nhập input
![alt text](image-6.png)

- Logic quan trọng nằm ở ` sub_7FF669E51B40`, vì nó truyền buffer, buf1 m size và các thứ khác vào.

```c
void __fastcall __noreturn sub_7FF669E51B40(__int64 a1, __int64 a2, const CHAR *a3, __int64 a4, __int64 a5)
{
  int v5; // edx
  __int64 v6; // rcx
  int v7; // edx
  __int64 v8; // rcx
  signed int v9; // edx
  __int64 v10; // rcx
  int v11; // eax
  const CHAR *dwFlags; // [rsp+20h] [rbp-E0h]
  ULONG cbIV; // [rsp+28h] [rbp-D8h]
  BCRYPT_ALG_HANDLE hAlgorithm; // [rsp+68h] [rbp-98h]
  int v15; // [rsp+70h] [rbp-90h]
  char v16; // [rsp+74h] [rbp-8Ch]
  ULONG dwTable[2]; // [rsp+78h] [rbp-88h]
  UCHAR pbOutput[4]; // [rsp+80h] [rbp-80h]
  int Size; // [rsp+84h] [rbp-7Ch]
  int Size_4; // [rsp+88h] [rbp-78h]
  UCHAR pbIV[16]; // [rsp+90h] [rbp-70h]
  WCHAR pszContext[4]; // [rsp+A0h] [rbp-60h]
  wchar_t String[8]; // [rsp+A8h] [rbp-58h]
  __int128 v24; // [rsp+B8h] [rbp-48h]
  int v25; // [rsp+C8h] [rbp-38h]
  WCHAR pszProperty[16]; // [rsp+D0h] [rbp-30h] BYREF

  *(__m128i *)pbIV = _mm_load_si128((const __m128i *)&xmmword_7FF669E53380);
  Size = (int)a3;
  memset(pszProperty, 0, 28);
  v5 = 0;
  *(_DWORD *)pbOutput = 397332;
  hAlgorithm = (BCRYPT_ALG_HANDLE)0x323B3C3B3C343D16LL;
  v15 = 808532504;
  v16 = 0;
  *(_QWORD *)pszContext = 0;
  *(_OWORD *)String = 0;
  v25 = 0;
  v24 = 0;
  do
  {
    v6 = v5++;
    pszContext[v6] = (char)(pbOutput[v6] ^ 0x55);
  }
  while ( pbOutput[v5] );
  pszContext[v5] = 0;
  v7 = 0;
  do
  {
    v8 = v7++;
    pszProperty[v8] = (char)(*((_BYTE *)&hAlgorithm + v8) ^ 0x55);
  }
  while ( *((_BYTE *)&hAlgorithm + v7) );
  pszProperty[v7] = 0;
  v9 = 0;
  do
  {
    v10 = v9++;
    String[v10] = (char)(pbIV[v10] ^ 0x55);
  }
  while ( pbIV[v9] );
  String[v9] = 0;
  *(_QWORD *)dwTable = 0;
  hAlgorithm = 0;
  *(_DWORD *)pbOutput = 0;
  Size_4 = 0;
  *(_DWORD *)pbIV = -58783138;
  *(_DWORD *)&pbIV[4] = 700098896;
  *(_DWORD *)&pbIV[8] = 1962973908;
  *(_DWORD *)&pbIV[12] = 900696333;
  v11 = CompareStringA(v9, v9, a3, 0, dwFlags, cbIV);
  FatalExit(v11);
}
```
- Nó làm khá nhiều việc, thì em debug để xem nó làm những gì để đoán
![alt text](image-7.png)
- Ở đoạn này debug, nhìn vào `RAX`, chương trình nó xor dữ liệu đã nạp với `0x55` gì đó, rồi mỗi lần chạy là sinh ra 1 chữ
```c
Stack[0000336C]:000000389E2FF5F0 db  41h ; A
Stack[0000336C]:000000389E2FF5F1 db    0
Stack[0000336C]:000000389E2FF5F2 db  45h ; E
Stack[0000336C]:000000389E2FF5F3 db    0
Stack[0000336C]:000000389E2FF5F4 db  53h ; S
Stack[0000336C]:000000389E2FF5F5 db    0
Stack[0000336C]:000000389E2FF5F6 db    0
Stack[0000336C]:000000389E2FF5F7 db    0
Stack[0000336C]:000000389E2FF5F8 db  43h ; C
Stack[0000336C]:000000389E2FF5F9 db    0
Stack[0000336C]:000000389E2FF5FA db  68h ; h
Stack[0000336C]:000000389E2FF5FB db    0
Stack[0000336C]:000000389E2FF5FC db  61h ; a
Stack[0000336C]:000000389E2FF5FD db    0
Stack[0000336C]:000000389E2FF5FE db  69h ; i
Stack[0000336C]:000000389E2FF5FF db    0
Stack[0000336C]:000000389E2FF600 db  6Eh ; n
Stack[0000336C]:000000389E2FF601 db    0
Stack[0000336C]:000000389E2FF602 db  69h ; i
Stack[0000336C]:000000389E2FF603 db    0
Stack[0000336C]:000000389E2FF604 db  6Eh ; n
Stack[0000336C]:000000389E2FF605 db    0
Stack[0000336C]:000000389E2FF606 db  67h ; g
Stack[0000336C]:000000389E2FF607 db    0
Stack[0000336C]:000000389E2FF608 db  4Dh ; M
Stack[0000336C]:000000389E2FF609 db    0
Stack[0000336C]:000000389E2FF60A db  6Fh ; o
Stack[0000336C]:000000389E2FF60B db    0
Stack[0000336C]:000000389E2FF60C db  64h ; d
Stack[0000336C]:000000389E2FF60D db    0
Stack[0000336C]:000000389E2FF60E db  65h ; e
Stack[0000336C]:000000389E2FF60F db    0
Stack[0000336C]:000000389E2FF610 db  43h ; C
Stack[0000336C]:000000389E2FF611 db    0
Stack[0000336C]:000000389E2FF612 db  42h ; B
Stack[0000336C]:000000389E2FF613 db    0
Stack[0000336C]:000000389E2FF614 db  43h ; C
```
tổng hợp lại là `AESChainingModeCBC` thì đoán luôn nó sẽ mã hóa AES.

![alt text](image-8.png)
- Ở đoạn này chương trình cũng lộ rõ ra hơn, thì nó nạp mỡ dữ liệu kia vào 1 ô nhớ, mà tên nó là `IV` , là 1 thành phần để mã hóa AES. 
`IV : 5E 0A 7F FC 50 A9 BA 29 D4 9A 00 75 0D 89 AF 35`

- Chỉ thấy nạp chuỗi các thứ như vậy, Tìm mãi không thấy được cái luồng mã hóa, nạp dữ liệu gì đó để mã hóa input ở đâu. Debug kĩ lại thấy mấy đoạn như này mà không hiện `Pseu`
![alt text](image-9.png)
- Sơ sơ guessing thì nó đang tạo lập rồi mã hóa AES 

![alt text](image-10.png)
- Sau đó chạy tới đoạn memcmp này, tại đây kiểm tra buf1 và buf2 để coi nó so sánh cái gì với nhau
    - buf2: ![alt text](image-11.png)
    `19AD4F480470300337C6912FA49FDB3A56A187D707C8738E5F7E2779CC79F54F6F2F736997B9C10B89F482308B3B9A8A3799D604CAEF54D4A35826BF606AEC22`

    - buf1 được lưu vào rcx: ![alt text](image-12.png)
    `ad 9e 29 2c 60 99 9f fa e5 8d 55 e3 38 ea 3d 08 9d 49 79 c4 29 8e 8a 6c c7 b9 f8 67 06 d2 bf 33`

**GUESSING**
- Do chưa chắc chắn về việc mã hóa như nào, có chắc là AES CBC chưa, và key nạp vào, iv như nào, em đoán thử bằng cách test với cyberchef, mã hóa thử

![alt text](image-13.png)

=> Thu được kết quả nó tương đồng với buf1 , như vậy em kết luận được `v12 chứa key, iv được cấp, sẵn, chương trình mã hóa AES CBC xong so sánh với target ở buf2`

Giải ngược lại thử
![alt text](image-14.png)
&rarr; Kết quả là với dữ liệu này thì không thể giải ra được gì...

# Re:Zero
- Lúc này thì cứ debug tìm hiểu tại sao sai, test input mới đều xác định được là mã hóa nó thực hiện như vậy, lấy Key, iv như thế
- Mãi lúc sau mới để ý đến hàm đầu tiên, nơi mà lúc chạy qua trả về `0x0E` ở `RAX` 
![alt text](image-15.png)
- Nó trả về `v10` hoặc `result` gì đó:
    - ![alt text](image-16.png)

![alt text](image-17.png)

- Chương trình gọi `CommConfigDialogA `, tra google thì nó là 1 dạng `BOOL` . Nó trả về `0` khi không thực hiện được kết nối, ` khác 0 ` khi kết nối được. 
![alt text](image-18.png)
- Chưa hiểu vấn đề nó làm là gì, nên debug xem thử kết quả thì thấy trả về `1` ở RAX 
![alt text](image-19.png)
- Tiếp theo đó `+10` 
![alt text](image-20.png)
- Tiếp theo thì nó gọi mấy cái antidebug, Ở đoạn đầu nếu không dính thì gán v10 = v4 **Nó là giá trị được return về ở cuối**
![alt text](image-21.png)
Né hết thì còn cái cuối chưa biết làm gì, thấy check sú sú nên cứ để cân nhắc nhảy vào thử

**Tóm tắt các giá trị key được sinh ra sau khi chạy gồm :**

```
CommConfigDialogA = 1 , bỏ qua các cái antidebu, vào cái check cuối   
            - return v10 thì kết quả trả về là : 11 = 0xB
            - return result thì kết quả là +1 vào : 12 = 0xC

CommConfigDialogA = 0 tương tự thế
            - return v10 = 0xA
            - ruturn result = 0xB
```

# Thử từng cái
## 0xB
- Với 0xB là khóa để xor, kết quả cái key là :
![alt text](image-22.png)
`e6 de d4 60 20 6b 80 4b 5b a7 ab 5a fd b0 05 8a`

![](image-23.png)
Kết quả thu được vẫn sai

## 0xC
- Dùng khóa 0xC thu được key là `e1 d9 d3 67 27 6c 87 4c 5c a0 ac 5d fa b7 02 8d`
![alt text](image-24.png)
- Nó vẫn sai

## 0xA

- Khóa 0xA xor thu được `e7 df d5 61 21 6a 81 4a 5a a6 aa 5b fc b1 04 8b`
![alt text](image-25.png)
- Đưa vào và có được flag 
>KMACTF{3A5677AD6791A04BD7E6EAD48303766619819323}

---

Bài này em giải được phần lớn là em cứ thử rồi sai, thử các khả năng của key , đoán loại mã hóa dựa vào cái tên được gen ra ở đoạn `sub_7FF669E51B40` xong cứ thử rồi từ từ nó đúng, về kỹ thuật thì chưa nắm được nhiều