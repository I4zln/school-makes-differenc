// Power Query (M) — يُلصق في Advanced Editor بعد استيراد ورقة "البيانات"
// الهدف: تعيين أنواع الأعمدة الرقمية فقط (التنظيف الأساسي تم في Excel)
let
    Source = Excel.Workbook(File.Contents("AlFarq_Data.xlsx"), null, true),
    Data = Source{[Item="StudentsData", Kind="Table"]}[Data],
    Typed = Table.TransformColumnTypes(Data, {
        {"العمر", Int64.Type}, {"تعليم الأم (رقم)", Int64.Type}, {"وقت المذاكرة (رقم)", Int64.Type},
        {"رسوب سابق (عدد)", Int64.Type}, {"الغياب (أيام)", Int64.Type},
        {"درجة الفترة 1", Int64.Type}, {"درجة الفترة 2", Int64.Type}, {"الدرجة النهائية", Int64.Type}
    })
in
    Typed
