# Phân Tích Hành Vi Gian Lận Thẻ Tín Dụng

## 1. Background & Overview

Dự án này tập trung vào việc **phân tích dữ liệu giao dịch, chân dung hành khách hàng** ,nhằm xác định các đặc điểm nhận dạng gian lận, rà soát rủi ro khách hàng.
Mục tiêu cốt lõi là giúp doanh nghiệp **giảm thiểu thất thoát tài chính** bằng cách theo dõi phát hiện sớm các hành vi bất thường và tối ưu hóa quy trình kiểm soát rủi ro giao dịch.
### Project Goals

- Phân tích **đặc điểm giao dịch** của các giao dịch gian lận.
- Xây dựng **chân dung khách hàng có khả năng gian lận cao** 
- Xác định các **điểm nóng gian lận** theo địa điểm và loại hình cửa hàng.
- **Xây dựng Dashboard** trực quan, theo dõi các Insights tìm được theo thời gian để phục vụ nhận diện sớm và kiểm soát các rủi ro gian lận tiềm năng.
- **Tạo tiền đề ứng dụng Marchine Learning** cho nhận diện phát hiện sớm rủi ro giao dịch

### Data Process
![](<images/Data process.jpg>)
---

## 2. Data Structure Overview

### Transaction Data (transactions_data.csv)
- Detailed transaction records including amounts, timestamps, and merchant details
- Covers transactions throughout the 2010s
- Features transaction types, amounts, and merchant information
- Perfect for analyzing spending patterns and building fraud detection models
### Card Information (cards_dat.csv)
- Credit and debit card details
- Includes card limits, types, and activation dates
- Links to customer accounts via card_id
- Essential for understanding customer financial profiles
### Merchant Category Codes (mcc_codes.json)
- Standard classification codes for business types
- Enables transaction categorization and spending analysis
- Industry-standard MCC codes with descriptions
### Fraud Labels (train_fraud_labels.json)
- Binary classification labels for transactions
- Indicates fraudulent vs. legitimate transactions
- Ideal for training supervised fraud detection models
### User Data (users_data)
- Demographic information about customers
- Account-related details
- Enables customer segmentation and personalized analysis
### Star Schema (Power BI)

![](<images/Star Schema.jpg>)



---

## 3. Executive Summary

Quá trình Exploring Data Analysis bằng SQL, Python và Business Intelligence qua Power BI đã chỉ ra **gian lận không xảy ra ngẫu nhiên** mà có xu hướng tập trung vào một số phân khúc khách hàng và loại giao dịch cụ thể.

Các phát hiện chính:

- Giao dịch **gian lận** có giá trị trung bình **cao hơn gần 1.5 lần** giá trị giao dịch gán nhãn không gian lận.
- Giao dịch **Hoàn trả tiền** ghi nhận giá trị**cao hơn gần 1.3 lần** giá trị giao dịch không hoàn trả tiền
- **Giao dịch Online chiếm hơn 65%** tổng gian lận trong quá khứ , nhưng số liệu gian lận gần đây không quá nỗi bậc.
- Nhóm khách hàng **Cao tuổi** vẫn chiếm tỉ lệ gian lận cao **37.8%**
- **Số lượng thẻ tín dụng khách hàng sở hữu càng nhiều thì rủi ro gian lận càng tăng**.
- **Department Stores** là loại hình kinh doanh có rủi ro giao dịch gian lận cao nhất chiếm **16.9% tổng gian lận** chỉ với **3.9% tổng lượng giao dịch**.
- **Italy là địa điểm gian lận mới nỗi bậc gần đây** cần chú ý theo dõi và có biện pháp kiểm soát.
---

## 4. Insights Deep Dive 

### Transaction Behavior

<p align="center">
  <img src="images/fraud_vs_nonfraud_transaction_comparison.png" width="45%">
  <img src="images/refund_vs_nonrefund_fraud_transaction_comparison.png" width="45%">
</p>


- **Giao dịch gian lận thường có giá trị cao hơn** nhóm không bị gán nhãn gian lận
- **Nhóm hoàn tiền có giá trị giao dịch gian lận cao hơn** so với nhóm thanh toán.

<p align="center">
  <img src="images/Usechip Influencers.jpg" width="90%">

</p>

- Hình giao dịch online có khả năng gian lận cao hơn các hình thức giao dịch khác
---
### Fraudulent Tendency by Age Group

<p align="center">
  <img src="images/Relationship Between Age and Fraud Transactions.png" width="90%" height="35%">
</p>


- Xu hướng giao dịch gian lận **tăng theo độ tuổi** 

### Fraud Distribution by Age Group

<p align="center">
  <img src="images/transaction_by_age_group.png" width="45%">
  <img src="images/fraud_by_age_group.png" width="45%">
</p>

- Nhóm tuổi **29-69** chiếm nhiều giao dịch nhất khoảng **80.9%%** tổng giao dịch và cũng là nhóm có rủi ro gian lận cao nhất chiếm đến**78.9%** tổng số vụ giao dịch gian lận.
- Nhóm người cao tuổi **69+** là nhóm theo sau với **20%** tổng số vụ gian lận. Đây là nhóm khách hàng tương đối lớn tuổi và phần lớn đã về hưu.
---
### Card Usage Behavior


<p align="center">
  <img src="images/average_number_of_credit_card_by_age.png" width="45%">
  <img src="images/average_fraud_by_number_of_credit_cards.png" width="45%">
</p>

- Phân tích biểu đồ đường chỉ ra rằng **Càng sử dụng nhiều thẻ tín dụng thì rủi ro giao dịch gian lận càng cao**
- Nhu cầu sở hữu nhiều thẻ tăng theo số tuổi. Đặc biệt, nhu cầu này **tăng mạnh bất thường** ở nhóm khách hàng **trên 70 tuổi**.


---

### Fraudulent Merchant Distribution
<p align="center">
  <img src="images/Fraud vs Transactions Share by MCC Category.png" width = "90%">
</p>

- **Department Store** là loại hình **có rủi ro gian lận cao nhất với 16.9% giao dịch gian lận** trong khi chỉ chiếm 3.9% giao dịch 
- Tiếp sau đó là các merchant **Wholesale Clubs,Discount Stores ,Money Transfer**

### Fraudulent State Distribution
<p align="center">
  <img src="images/Top 5 Merchant State With Highest Fraud Transactions.png" width = "90%">
</p>

- **Italy** là địa điểm có nhiều giao dịch gian lận nhất với hơn 3000 giao dịch
- **Ohio và Haiti** xếp sau với khoảng gần 500 giao dịch

## 5. Business Intelligence

### 5.1 Overview
- **Mục tiêu:** Cung cấp cái nhìn tổng quát về **tần suất phát hiện gian lận, MCC và Client có rủi ro cao** được trực quan hóa tùy chọn theo thời gian, loại giao dịch, khách hàng.
<p align="center">
  <img src="images/Overview Dashboard.jpg" width = "90%">
</p>

### 5.2 Behavior
- **Mục tiêu:** Tìm ra và phân nhóm và theo dõi các **hành vi giao dịch** ảnh hưởng đến tăng giao dịch gian lận thông qua **Key Influencers** và **Top Segment**

<p align="center">
  <img src="images/Behavior Dashboard.jpg" width = "90%">
</p>
<p align="center">
  <img src="images/Behavior Dashboard 1.jpg" width = "90%">
</p>

### 5.3 Customer
- **Mục tiêu:** Tìm ra và phân nhóm và theo dõi **insight về chân dung gian lận** thông qua **Key Influencers** và **Top Segment**.
<p align="center">
  <img src="images/Customer Dashboard.jpg" width = "90%">
</p>
<p align="center">
  <img src="images/Customer Dashboard 1.jpg" width = "90%">
</p>

### 5.4 Merchant

- **Mục tiêu**: Theo dõi và kiểm soát rủi ro các **địa điểm giao dịch gian lận cao** trong quá khứ và các điểm nóng mới nỗi theo thời gian.
<p align="center">
  <img src="images/Merchant Dashboard.jpg" width = "90%">
</p>

## 6. Recommendations

- **Tăng phí POS** với loại hình kinh doanh **Department Stores** tại các merchant **rủi ro cao** để hạn chế sự thông đồng với khách hàng trục lợi từ gian lận thẻ.
- Thực hiện rà soát, kiểm tra lại hoạt động kinh doanh của các merchant và các loại hình kinh doanh rủi ro tại **Italy**. **Nếu phát hiện hoạt động kinh doanh không giống với đăng ký ban đầu thì tiến hành thu máy**.
- Ưu tiên **giám sát nhóm khách hàng sở hữu trên 2-5 thẻ, trong độ tuổi 30-70, và có lịch sử gian lận tại nhiều địa điểm**.
- Thực hiện **rà soát nhu cầu sử dụng của nhóm khác hàng sở hữu trên 4 thẻ đặc biệt là các khách hàng trên 70 tuổi**, khuyến khích thu hồi, đổi thẻ miễn phí để giảm số lượng thẻ sở hữu.
- Nghiên cứu mô hình Marchine Learning có trọng số quan trọng như **lịch sử giao dịch gian lận tại các merchant_id, số thẻ nắm giữ, độ tuổi, use_chip...** để phát hiện sớm gian lận nếu chưa có.