# Sport klub boshqaruvi (SportClub App)

## Loyiha rejasi
- **Asosiy modellar:** `Athlete` (Sportchi), `Team` (Jamoa), `Match` (Musobaqa/O'yin)
- **Sahifalar:**
  - Sportchilar ro'yxati (`athlete_list`) va batafsil ma'lumot sahifasi (`athlete_detail`)
  - Yangi sportchi qo'shish va tahrirlash formalari (`AthleteForm`)
  - Jamoalar va o'yinlar boshqaruvi (Admin panel va modellar)
  - Foydalanuvchi ro'yxatdan o'tishi (`register`), tizimga kirish (`login`) va chiqish (`logout`)
- **Foydalanuvchi rollari:**
  - **Mehmon (Guest):** Ro'yxatdan o'tish va tizimga kirish sahifalaridan foydalanadi.
  - **Ro'yxatdan o'tgan foydalanuvchi (`@login_required`):** Sportchilar ro'yxatini ko'radi, yangi sportchi qo'shadi va tahrirlaydi.
  - **Admin:** Barcha sportchilar, jamoalar va o'yinlarni to'liq boshqaradi.
