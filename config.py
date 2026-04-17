# ============================================================
#  CHARITY APP — إعدادات الاتصال بقاعدة البيانات
#  عدّل هذا الملف فقط لتغيير إعدادات MySQL
# ============================================================

DB_CONFIG = {
    'host':     'localhost',        # لو MySQL على نفس الجهاز
    # 'host':   '192.168.1.10',    # لو MySQL على جهاز آخر
    'user':     'charity_user',
    'password': 'CharityApp@2024',
    'database': 'charity_db',
    'port': 3306,
    'charset': 'utf8mb4'
}
# إعدادات التطبيق
APP_SECRET_KEY = 'charity_secret_2024_mysql'
APP_HOST       = '0.0.0.0'   # 0.0.0.0 يعني يقبل اتصال من كل الأجهزة
APP_PORT       = 5000
APP_DEBUG      = False        # False في الإنتاج، True للتطوير
