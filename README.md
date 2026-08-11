# README — راهنمای اجرای پروژه

## 1. معرفی کوتاه

این پروژه یک سیستم پیشنهاددهنده فیلم مبتنی بر **Item-Based Collaborative Filtering** است که با استفاده از دیتاست **MovieLens 100K** پیاده‌سازی شده است.

کد پروژه در قالب چند Jupyter Notebook ارائه شده و مراحل اجرای آن به ترتیب شامل:

1. بارگذاری و بررسی داده‌ها
2. پیاده‌سازی Item-Based Collaborative Filtering
3. تولید Recommendation
4. بررسی و کاهش Popularity Bias

است.

---

## 2. پیش‌نیازها

برای اجرای پروژه به موارد زیر نیاز است:

- Python 3.9 یا بالاتر
- Jupyter Notebook یا JupyterLab

کتابخانه‌های مورد استفاده:

```text
numpy
pandas
matplotlib
scikit-learn
scipy
```

---

## 3. نصب کتابخانه‌ها

ابتدا وارد پوشه اصلی پروژه شوید.

سپس کتابخانه‌های مورد نیاز را با دستور زیر نصب کنید:

```bash
pip install numpy pandas matplotlib scikit-learn scipy jupyter
```

در صورتی که Jupyter روی سیستم نصب نیست:

```bash
pip install notebook
```

---

## 4. ساختار فایل‌های پروژه

ساختار پروژه به صورت کلی به شکل زیر است:

```text
Project/
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_item_based_cf.ipynb
│   └── 03_popularity_bias.ipynb
│
├── data/
│   └── ml-100k/
│       ├── u.data
│       ├── u.item
│       └── ...
│
└── README.md
```

> در صورتی که نام فایل‌های Notebook در نسخه نهایی پروژه متفاوت باشد، منظور از Notebookهای بالا همان فایل‌هایی است که مراحل مشابه را پیاده‌سازی می‌کنند.

---

# 5. آماده‌سازی Dataset

پروژه از دیتاست **MovieLens 100K** استفاده می‌کند.

پس از دریافت Dataset، فایل‌های آن را در پوشه `data/ml-100k/` قرار دهید.

برای اجرای صحیح کد، فایل‌های اصلی Dataset باید در مسیر مورد انتظار Notebookها قرار داشته باشند.

به طور معمول ساختار داده باید به شکل زیر باشد:

```text
data/
└── ml-100k/
    ├── u.data
    ├── u.item
    ├── u.user
    ├── u.genre
    └── ...
```

فایل `u.data` شامل Ratingهای کاربران و فایل `u.item` شامل اطلاعات فیلم‌ها است.

---

# 6. اجرای پروژه

برای اجرای پروژه ابتدا Jupyter Notebook را اجرا کنید:

```bash
jupyter notebook
```

یا در صورت استفاده از JupyterLab:

```bash
jupyter lab
```

پس از باز شدن محیط Jupyter، وارد پوشه `notebooks` شوید.

**Notebookها باید به ترتیب زیر اجرا شوند:**

```text
01_data_exploration.ipynb
        ↓
02_item_based_cf.ipynb
        ↓
03_popularity_bias.ipynb
```

اجرای Notebookها به همین ترتیب توصیه می‌شود، زیرا هر Notebook یک مرحله از فرآیند پروژه را انجام می‌دهد.

---

# 7. Notebook اول — Data Exploration

فایل:

```text
01_data_exploration.ipynb
```

این Notebook برای بررسی اولیه Dataset استفاده می‌شود.

### مراحل اجرا

Notebook را باز کرده و تمام سلول‌ها را از ابتدا اجرا کنید.

در Jupyter می‌توانید از گزینه:

```text
Kernel → Restart & Run All
```

استفاده کنید.

### عملیات انجام‌شده

در این Notebook موارد زیر انجام می‌شود:

- خواندن فایل‌های Dataset
- بررسی ساختار داده
- بررسی تعداد کاربران
- بررسی تعداد فیلم‌ها
- بررسی تعداد Ratingها
- بررسی توزیع Ratingها
- محاسبه Sparsity
- محاسبه تعداد Rating هر فیلم
- بررسی Popularity
- رسم نمودارهای مربوط به داده

### خروجی

خروجی این Notebook شامل جداول و نمودارهایی برای شناخت Dataset و توزیع تعامل کاربران است.

---

# 8. Notebook دوم — Item-Based Collaborative Filtering

فایل:

```text
02_item_based_cf.ipynb
```

این Notebook بخش اصلی سیستم Recommendation را پیاده‌سازی می‌کند.

### مراحل اجرا

Notebook را باز کرده و تمام سلول‌ها را از ابتدا اجرا کنید:

```text
Kernel → Restart & Run All
```

### مراحل انجام‌شده در کد

ابتدا داده‌های Rating خوانده می‌شوند و سپس ماتریس User-Movie ساخته می‌شود.

در این ماتریس:

```text
Rows    → Users
Columns → Movies
Values  → Ratings
```

سپس با استفاده از این ماتریس، شباهت بین فیلم‌ها محاسبه می‌شود.

برای محاسبه شباهت از:

```text
Cosine Similarity
```

استفاده شده است.

پس از محاسبه Similarity، سیستم برای یک کاربر مشخص:

1. Ratingهای قبلی کاربر را دریافت می‌کند.
2. فیلم‌های مشابه فیلم‌هایی که کاربر قبلاً امتیاز داده است را پیدا می‌کند.
3. برای فیلم‌های کاندید Score محاسبه می‌کند.
4. فیلم‌ها را بر اساس Score مرتب می‌کند.
5. Top-N فیلم را به عنوان Recommendation برمی‌گرداند.

### خروجی

خروجی این Notebook فهرستی از فیلم‌های پیشنهادی برای کاربر نمونه است.

---

# 9. Notebook سوم — Popularity Bias

فایل:

```text
03_popularity_bias.ipynb
```

این Notebook برای بررسی و کاهش Popularity Bias استفاده می‌شود.

### مراحل اجرا

پس از اجرای Notebook دوم، این Notebook را باز کرده و تمام سلول‌ها را از ابتدا اجرا کنید:

```text
Kernel → Restart & Run All
```

### مراحل انجام‌شده

ابتدا Recommendationهای مدل Baseline تولید می‌شوند.

سپس Popularity هر فیلم با استفاده از تعداد Ratingهای آن محاسبه می‌شود.

در ادامه یک Popularity Penalty روی Score فیلم‌ها اعمال شده و Recommendationها مجدداً رتبه‌بندی می‌شوند.

فرمول کلی مورد استفاده:

```text
AdjustedScore =
BaselineScore / log(1 + Popularity)^alpha
```

که در آن:

```text
BaselineScore
```

امتیاز اولیه Recommendation است.

```text
Popularity
```

تعداد Ratingهای دریافت‌شده توسط فیلم است.

و:

```text
alpha
```

شدت تأثیر Popularity Penalty را کنترل می‌کند.

### خروجی

خروجی این Notebook شامل Recommendationهای اولیه و Recommendationهای پس از Re-ranking است و امکان مشاهده تغییر رتبه فیلم‌ها را فراهم می‌کند.

---

# 10. ترتیب کامل اجرای کد

برای اجرای کامل پروژه، مراحل زیر را انجام دهید:

### مرحله 1

نصب Python و کتابخانه‌های مورد نیاز:

```bash
pip install numpy pandas matplotlib scikit-learn scipy jupyter
```

### مرحله 2

قرار دادن Dataset در مسیر:

```text
data/ml-100k/
```

### مرحله 3

اجرای Jupyter:

```bash
jupyter notebook
```

### مرحله 4

اجرای Notebook اول:

```text
01_data_exploration.ipynb
```

### مرحله 5

اجرای Notebook دوم:

```text
02_item_based_cf.ipynb
```

### مرحله 6

اجرای Notebook سوم:

```text
03_popularity_bias.ipynb
```

بنابراین روند اجرای کامل پروژه:

```text
Dataset
   ↓
01_data_exploration.ipynb
   ↓
02_item_based_cf.ipynb
   ↓
03_popularity_bias.ipynb
   ↓
Final Recommendations
```

---

# 11. اجرای مجدد پروژه از ابتدا

برای اجرای مجدد کامل پروژه، پیشنهاد می‌شود هر Notebook را با Kernel جدید اجرا کنید.

در Jupyter:

```text
Kernel
   ↓
Restart Kernel
   ↓
Run All Cells
```

این کار باعث می‌شود Notebook وابسته به متغیرهای باقی‌مانده از اجرای قبلی نباشد.

---

# 12. ورودی و خروجی

## ورودی

داده اصلی مورد استفاده سیستم شامل:

```text
User ID
Movie ID
Rating
Timestamp
```

است.

## خروجی

سیستم در مرحله Recommendation، لیستی از فیلم‌های پیشنهادی برای کاربر تولید می‌کند.

در مرحله Popularity Bias نیز Score اولیه و Score اصلاح‌شده برای رتبه‌بندی فیلم‌ها محاسبه می‌شوند.

---

# 13. نکات مهم

- Dataset باید قبل از اجرای Notebookها در مسیر صحیح قرار داشته باشد.
- Notebookها را به ترتیب مشخص‌شده اجرا کنید.
- در صورت Restart کردن Kernel، Notebook را دوباره از ابتدا اجرا کنید.
- مسیر فایل‌های Dataset در صورت جابه‌جایی پوشه پروژه باید در کد Notebookها بررسی و در صورت نیاز اصلاح شود.
- برای مشاهده کامل نتایج، تمام سلول‌های Notebook را اجرا کنید.

---

# 14. خلاصه اجرای پروژه

اگر Dataset در مسیر صحیح قرار داشته باشد، اجرای پروژه تنها با مراحل زیر انجام می‌شود:

```bash
pip install numpy pandas matplotlib scikit-learn scipy jupyter
```

سپس:

```bash
jupyter notebook
```

و در نهایت اجرای Notebookها به ترتیب:

```text
01_data_exploration.ipynb
02_item_based_cf.ipynb
03_popularity_bias.ipynb
```

با اجرای این سه Notebook، تمام مراحل پروژه از **تحلیل داده تا تولید Recommendation و کاهش Popularity Bias** اجرا خواهد شد.