# 🚀 Beyond Transportation - How to Run the Application

**Owner:** Hatem  
**Company:** Beyond Transportation  
**Application Version:** 1.0  
**Date:** June 16, 2026

---

## ✅ Quick Start (3 Steps)

### **الخطوة 1️⃣ - تحميل الملفات**
```
من الـ Workspace Sidebar على اليمين، حمّل:
✓ run_BeyondTransportation.bat
✓ run_app.py
✓ beyond_transportation.db
```

### **الخطوة 2️⃣ - ضع الملفات في نفس المجلد**
```
مثلاً: C:\Users\Hatem\Desktop\BeyondTransportation\
├─ run_BeyondTransportation.bat
├─ run_app.py
└─ beyond_transportation.db
```

### **الخطوة 3️⃣ - شغّل البرنامج**
```
اضغط double-click على: run_BeyondTransportation.bat
```

---

## 📋 تفاصيل الطريقة

### **الطريقة الأولى: استخدام Batch File (أسهل)**

```
1. حمّل الملفات الثلاثة من الـ Workspace
2. ضعهم في مجلد واحد
3. اضغط double-click على: run_BeyondTransportation.bat
4. البرنامج يشتغل مباشرة ✅
```

**ما يعمله Batch File:**
- ✓ يتحقق من وجود Python
- ✓ ينصب المكتبات المطلوبة تلقائياً
- ✓ يشغّل البرنامج
- ✓ يعرض الأخطاء إذا حصلت

---

### **الطريقة الثانية: تشغيل مباشر من Command Prompt**

```cmd
# افتح Command Prompt (Windows Key + R، اكتب: cmd)

# اذهب للمجلد اللي فيه الملفات
cd C:\Users\Hatem\Desktop\BeyondTransportation

# ركّب المكتبات
pip install PyQt5 pandas

# شغّل البرنامج
python run_app.py
```

---

### **الطريقة الثالثة: عمل Shortcut على Desktop**

```
1. اضغط mouse right على run_BeyondTransportation.bat
2. اختر: "Send to" → "Desktop (create shortcut)"
3. اضغط double-click على الـ shortcut
4. البرنامج يشتغل مباشرة 🚀
```

---

## 🖥️ متطلبات النظام

### **Windows Requirements:**
- Windows 7 فما فوق
- Python 3.8+ (تحميل من python.org)
- 100 MB مساحة حرة

### **Installation:**
```
1. حمّل Python من: https://www.python.org/downloads/
2. أثناء التثبيت: ✓ اختر "Add Python to PATH"
3. أضغط Install
4. تمام! Python جاهز
```

---

## 📊 شاشات البرنامج

### **Tab 1: Dashboard 📊**
- ملخص الشركة الكامل
- إجمالي السواقين (123)
- إجمالي الرحلات (677)
- الإيرادات ($57,247)
- الأرباح ($4,757)
- نسبة الربح (8.3%)

### **Tab 2: Regional Summary 📈**
- أداء كل منطقة
- عدد السواقين والرحلات
- الإيرادات والمدفوعات
- الأرباح والهوامش

### **Tab 3: Drivers 👥**
- قائمة كل السواقين
- البحث عن سائق معين
- الرحلات والمسافات
- الإيرادات والأرباح

### **Tab 4: Trips 🔍**
- جميع الرحلات
- تصفية حسب المنطقة والسائق
- تفاصيل كل رحلة

### **Tab 5: Export 💾**
- تحميل إلى CSV
- تحميل إلى Excel
- Backup من Database
- Reload البيانات

---

## 🔧 استكشاف الأخطاء

### **❌ الخطأ: "Python is not installed"**
```
✓ حل: ركّب Python من https://www.python.org/
✓ تأكد من اختيار "Add Python to PATH"
```

### **❌ الخطأ: "No module named PyQt5"**
```
✓ افتح Command Prompt
✓ اكتب: pip install PyQt5
```

### **❌ البرنامج ما يفتح Database**
```
✓ تأكد من وجود beyond_transportation.db بنفس المجلد
✓ تأكد من أنك نسخت الملف صح
```

### **❌ الرقم ما يظهر صح**
```
✓ أضغط على "Reload Data" في tab العاشر
✓ أغلق البرنامج وأفتحه تاني
```

---

## 📁 هيكل المجلدات الصحيح

```
BeyondTransportation/
├── run_BeyondTransportation.bat  ← أضغط هنا
├── run_app.py                    ← البرنامج الأساسي
└── beyond_transportation.db       ← البيانات
```

---

## 🎯 ما يعمله البرنامج

✅ **عرض البيانات:**
- 123 سائق مدمج
- 1,085 رحلة موحدة
- 7 مناطق مختلفة

✅ **التحليلات:**
- أداء كل منطقة
- ترتيب السواقين
- هوامش الأرباح

✅ **التصدير:**
- CSV للبيانات
- Excel بكامل التفاصيل
- Backup من Database

✅ **البحث:**
- ابحث عن سائق
- صفّي حسب منطقة
- شوف كل الرحلات

---

## 💡 نصائح مهمة

1. **الملفات الثلاثة يجب تكون في نفس المجلد**
   ```
   ✓ run_BeyondTransportation.bat
   ✓ run_app.py
   ✓ beyond_transportation.db
   ```

2. **شغّل البرنامج مرة واحدة**
   - الأول مرة قد تستغرق 30 ثانية (نزل مكتبات)
   - المرات القادمة أسرع

3. **الـ Database دائم**
   - البيانات محفوظة
   - كل مرة تفتح البرنامج، البيانات نفسها

4. **الـ Export يحفظ الملفات**
   - في نفس المجلد اللي فيه البرنامج
   - شوف الملفات:
     - `Beyond_Transportation_Export.csv`
     - `Beyond_Transportation_Export.xlsx`

---

## 📞 Support

**إذا حصلت مشكلة:**

1. تأكد من Python مركب (اكتب في Command Prompt: `python --version`)
2. تأكد من الملفات الثلاثة موجودة
3. اضغط "Reload Data" في البرنامج
4. أغلق البرنامج واشتغله من الأول

---

## 🎉 أنت جاهز!

البرنامج كامل وجاهز للاستخدام الفوري.

```
✅ حمّل الملفات
✅ ضعهم في مجلد واحد
✅ اضغط run_BeyondTransportation.bat
✅ استمتع! 🚀
```

---

**Beyond Transportation - Professional Fleet Management**  
**Owner: Hatem | Version 1.0 | June 2026**
