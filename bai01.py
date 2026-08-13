""" 
1. Vì sao không nên lưu mật khẩu trực tiếp vào database?
Vì nếu database bị lộ, kẻ tấn công có thể nhìn thấy toàn bộ mật khẩu người dùng. Băm mật khẩu giúp database chỉ lưu chuỗi hash, không lưu mật khẩu gốc.

2. Vì sao cùng một mật khẩu nhưng hai lần băm có thể tạo ra hai hash khác nhau?
Vì mỗi lần bcrypt tạo một Salt ngẫu nhiên mới. Salt được đưa vào quá trình băm nên cùng một mật khẩu vẫn tạo ra hash khác nhau.

3. Salt có tác dụng gì trong việc chống Rainbow Table?
Salt làm cho mỗi mật khẩu có một giá trị băm riêng, khiến các bảng hash được tính sẵn (Rainbow Table) khó sử dụng để tìm ra mật khẩu gốc. Ngay cả khi hai người dùng có cùng mật khẩu, hash của họ cũng khác nhau.
 """

import bcrypt


def hash_password(password: str) -> str:
    password = password.encode("utf-8")
    hashed = bcrypt.hashpw(password, bcrypt.gensalt())
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    plain_password = plain_password.encode("utf-8")
    hashed_password = hashed_password.encode("utf-8")

    return bcrypt.checkpw(plain_password, hashed_password)


# Dữ liệu kiểm thử
password = "Rikkei@123"

hashed_password = hash_password(password)

print(hashed_password)
print(verify_password("Rikkei@123", hashed_password))
print(verify_password("Rikkei@456", hashed_password))