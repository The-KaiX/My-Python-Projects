# ==========================================
# المشروع: محول الثواني (Time Converter)
# by : Kaix 
# التاريخ: 17 ديسمبر 2026
# :) ملاحظة: بداية رحلتي في تعلم بايثون 
# ==========================================

seconds = int (input ("Enter the number of seconds : "))
print (f"Time : {seconds // 3600} hours and { (seconds % 3600) // 60} minutes and {seconds % 60} seconds ")