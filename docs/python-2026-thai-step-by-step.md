# Python 2026 แบบละเอียดทีละขั้น สำหรับผู้เริ่มต้นถึงระดับใช้งานจริง

เอกสารนี้เป็นคู่มือภาษาไทยแบบเดินทีละขั้น

เน้นการลงมือทำจริง

เน้นคำอธิบายทีละบรรทัด

เน้นตัวอย่างโค้ดที่นำไปทดลองได้ทันที

เหมาะกับผู้อ่านที่ต้องการเริ่ม Python ในปี 2026

เหมาะกับคนที่เคยเขียนโปรแกรมมาบ้าง

เหมาะกับคนที่ยังไม่เคยเขียนโปรแกรมเลย

เอกสารนี้จะพาคุณจากศูนย์ไปจนถึงการทำโปรเจกต์เล็กใช้งานได้จริง

ทุกหัวข้อจะมีขั้นตอน

มีคำอธิบาย

มีตัวอย่าง

มีข้อควรระวัง

และมีแบบฝึกหัดท้ายช่วง

## สารบัญ

### ส่วนนำ

- [วิธีใช้เอกสารนี้](#วิธีใช้เอกสารนี้)
- [สิ่งที่คุณจะได้จากเอกสารนี้](#สิ่งที่คุณจะได้จากเอกสารนี้)
- [รูปแบบที่ใช้ในเอกสาร](#รูปแบบที่ใช้ในเอกสาร)

### บทที่ 1 ถึง 20

- [บทที่ 1 ทำความเข้าใจ Python ในภาพรวม](#บทที่-1-ทำความเข้าใจ-python-ในภาพรวม)
- [บทที่ 2 การติดตั้ง Python และเครื่องมือที่ควรมี](#บทที่-2-การติดตั้ง-python-และเครื่องมือที่ควรมี)
- [บทที่ 3 การรัน Python แบบต่าง ๆ](#บทที่-3-การรัน-python-แบบต่าง-ๆ)
- [บทที่ 4 ตัวแปรและการกำหนดค่า](#บทที่-4-ตัวแปรและการกำหนดค่า)
- [บทที่ 5 ชนิดข้อมูลพื้นฐาน](#บทที่-5-ชนิดข้อมูลพื้นฐาน)
- [บทที่ 6 การรับข้อมูลจากผู้ใช้](#บทที่-6-การรับข้อมูลจากผู้ใช้)
- [บทที่ 7 การทำงานกับข้อความ String](#บทที่-7-การทำงานกับข้อความ-string)
- [บทที่ 8 ตัวเลขและตัวดำเนินการ](#บทที่-8-ตัวเลขและตัวดำเนินการ)
- [บทที่ 9 List](#บทที่-9-list)
- [บทที่ 10 Tuple และ Set](#บทที่-10-tuple-และ-set)
- [บทที่ 11 Dictionary](#บทที่-11-dictionary)
- [บทที่ 12 Indentation และ Block](#บทที่-12-indentation-และ-block)
- [บทที่ 13 เงื่อนไข if elif else](#บทที่-13-เงื่อนไข-if-elif-else)
- [บทที่ 14 ลูป for](#บทที่-14-ลูป-for)
- [บทที่ 15 ลูป while](#บทที่-15-ลูป-while)
- [บทที่ 16 ฟังก์ชัน](#บทที่-16-ฟังก์ชัน)
- [บทที่ 17 Scope ของตัวแปร](#บทที่-17-scope-ของตัวแปร)
- [บทที่ 18 List Comprehension](#บทที่-18-list-comprehension)
- [บทที่ 19 ฟังก์ชันมาตรฐานที่ใช้บ่อย](#บทที่-19-ฟังก์ชันมาตรฐานที่ใช้บ่อย)
- [บทที่ 20 การ import โมดูล](#บทที่-20-การ-import-โมดูล)

### บทที่ 21 ถึง 40

- [บทที่ 21 การจัดโครงสร้างโปรเจกต์](#บทที่-21-การจัดโครงสร้างโปรเจกต์)
- [บทที่ 22 Virtual Environment](#บทที่-22-virtual-environment)
- [บทที่ 23 การติดตั้ง Package](#บทที่-23-การติดตั้ง-package)
- [บทที่ 24 การอ่านและเขียนไฟล์](#บทที่-24-การอ่านและเขียนไฟล์)
- [บทที่ 25 Path และ pathlib](#บทที่-25-path-และ-pathlib)
- [บทที่ 26 การจัดการข้อผิดพลาดด้วย try except](#บทที่-26-การจัดการข้อผิดพลาดด้วย-try-except)
- [บทที่ 27 การ raise Exception ของตัวเอง](#บทที่-27-การ-raise-exception-ของตัวเอง)
- [บทที่ 28 ฟังก์ชันขั้นสูงเล็กน้อย](#บทที่-28-ฟังก์ชันขั้นสูงเล็กน้อย)
- [บทที่ 29 Lambda และการใช้อย่างพอดี](#บทที่-29-lambda-และการใช้อย่างพอดี)
- [บทที่ 30 OOP พื้นฐาน](#บทที่-30-oop-พื้นฐาน)
- [บทที่ 31 OOP ระดับใช้งานจริง](#บทที่-31-oop-ระดับใช้งานจริง)
- [บทที่ 32 Inheritance และ Composition](#บทที่-32-inheritance-และ-composition)
- [บทที่ 33 Dataclass](#บทที่-33-dataclass)
- [บทที่ 34 Type Hint](#บทที่-34-type-hint)
- [บทที่ 35 Iterator และ Generator](#บทที่-35-iterator-และ-generator)
- [บทที่ 36 การทำงานกับ JSON](#บทที่-36-การทำงานกับ-json)
- [บทที่ 37 CSV เบื้องต้น](#บทที่-37-csv-เบื้องต้น)
- [บทที่ 38 Date และ Time](#บทที่-38-date-และ-time)
- [บทที่ 39 การอ่าน argument จาก command line](#บทที่-39-การอ่าน-argument-จาก-command-line)
- [บทที่ 40 Logging](#บทที่-40-logging)

### บทที่ 41 ถึง 60

- [บทที่ 41 การทดสอบด้วย unittest](#บทที่-41-การทดสอบด้วย-unittest)
- [บทที่ 42 การทดสอบด้วย pytest เบื้องต้น](#บทที่-42-การทดสอบด้วย-pytest-เบื้องต้น)
- [บทที่ 43 การแยก config ออกจากโค้ด](#บทที่-43-การแยก-config-ออกจากโค้ด)
- [บทที่ 44 การทำงานกับ Environment Variable](#บทที่-44-การทำงานกับ-environment-variable)
- [บทที่ 45 การดาวน์โหลดข้อมูลจากเว็บแบบง่าย](#บทที่-45-การดาวน์โหลดข้อมูลจากเว็บแบบง่าย)
- [บทที่ 46 การส่งข้อมูลแบบ POST](#บทที่-46-การส่งข้อมูลแบบ-post)
- [บทที่ 47 การเขียน API เล็ก ๆ ด้วย FastAPI ตัวอย่าง](#บทที่-47-การเขียน-api-เล็ก-ๆ-ด้วย-fastapi-ตัวอย่าง)
- [บทที่ 48 การอ่านไฟล์และประมวลผลข้อมูลจริง](#บทที่-48-การอ่านไฟล์และประมวลผลข้อมูลจริง)
- [บทที่ 49 การเขียนสคริปต์อัตโนมัติ](#บทที่-49-การเขียนสคริปต์อัตโนมัติ)
- [บทที่ 50 การใช้ comprehension กับ dictionary และ set](#บทที่-50-การใช้-comprehension-กับ-dictionary-และ-set)
- [บทที่ 51 การ sort ข้อมูลซับซ้อน](#บทที่-51-การ-sort-ข้อมูลซับซ้อน)
- [บทที่ 52 การใช้ enumerate zip map filter](#บทที่-52-การใช้-enumerate-zip-map-filter)
- [บทที่ 53 การเขียนไฟล์หลายรูปแบบแบบปลอดภัย](#บทที่-53-การเขียนไฟล์หลายรูปแบบแบบปลอดภัย)
- [บทที่ 54 Regular Expression เบื้องต้น](#บทที่-54-regular-expression-เบื้องต้น)
- [บทที่ 55 การจัดการกับไฟล์ขนาดใหญ่แบบทีละบรรทัด](#บทที่-55-การจัดการกับไฟล์ขนาดใหญ่แบบทีละบรรทัด)
- [บทที่ 56 Context Manager](#บทที่-56-context-manager)
- [บทที่ 57 การใช้ pathlib กับการวนหาไฟล์](#บทที่-57-การใช้-pathlib-กับการวนหาไฟล์)
- [บทที่ 58 หลักการเขียนโค้ดให้อ่านง่าย](#บทที่-58-หลักการเขียนโค้ดให้อ่านง่าย)
- [บทที่ 59 หลักการแบ่งชั้นความรับผิดชอบ](#บทที่-59-หลักการแบ่งชั้นความรับผิดชอบ)
- [บทที่ 60 หลักการเขียน docstring และ comment](#บทที่-60-หลักการเขียน-docstring-และ-comment)

### บทที่ 61 ถึง 80

- [บทที่ 61 Async เบื้องต้นเพื่อให้เห็นภาพ](#บทที่-61-async-เบื้องต้นเพื่อให้เห็นภาพ)
- [บทที่ 62 การใช้ Decimal เมื่องานการเงินต้องแม่น](#บทที่-62-การใช้-decimal-เมื่องานการเงินต้องแม่น)
- [บทที่ 63 การสุ่มข้อมูลด้วย random](#บทที่-63-การสุ่มข้อมูลด้วย-random)
- [บทที่ 64 การคัดลอกข้อมูล shallow และ deep copy](#บทที่-64-การคัดลอกข้อมูล-shallow-และ-deep-copy)
- [บทที่ 65 การใช้ collections ที่มีประโยชน์](#บทที่-65-การใช้-collections-ที่มีประโยชน์)
- [บทที่ 66 การใช้ functools เบื้องต้น](#บทที่-66-การใช้-functools-เบื้องต้น)
- [บทที่ 67 การเขียนโปรแกรมเชิงไฟล์ config แบบง่าย](#บทที่-67-การเขียนโปรแกรมเชิงไฟล์-config-แบบง่าย)
- [บทที่ 68 การออกแบบ CLI tool เล็ก ๆ](#บทที่-68-การออกแบบ-cli-tool-เล็ก-ๆ)
- [บทที่ 69 Mini Project 1 โปรแกรมจัดการ To-do](#บทที่-69-mini-project-1-โปรแกรมจัดการ-to-do)
- [บทที่ 70 Mini Project 2 โปรแกรมบันทึกรายรับรายจ่าย](#บทที่-70-mini-project-2-โปรแกรมบันทึกรายรับรายจ่าย)
- [บทที่ 71 Mini Project 3 โปรแกรมวิเคราะห์คะแนนนักเรียน](#บทที่-71-mini-project-3-โปรแกรมวิเคราะห์คะแนนนักเรียน)
- [บทที่ 72 ตัวอย่างการ refactor จาก script ยาวเป็นโค้ดที่ดีขึ้น](#บทที่-72-ตัวอย่างการ-refactor-จาก-script-ยาวเป็นโค้ดที่ดีขึ้น)
- [บทที่ 73 แนวทาง debug อย่างเป็นระบบ](#บทที่-73-แนวทาง-debug-อย่างเป็นระบบ)
- [บทที่ 74 เรื่องที่มือใหม่พลาดบ่อย](#บทที่-74-เรื่องที่มือใหม่พลาดบ่อย)
- [บทที่ 75 แผนการฝึก 30 วัน](#บทที่-75-แผนการฝึก-30-วัน)
- [บทที่ 76 โจทย์ฝึกหัดรวม](#บทที่-76-โจทย์ฝึกหัดรวม)
- [บทที่ 77 เฉลยแนวทางสำหรับบางโจทย์](#บทที่-77-เฉลยแนวทางสำหรับบางโจทย์)
- [บทที่ 78 แนวทางสร้าง portfolio จาก Python](#บทที่-78-แนวทางสร้าง-portfolio-จาก-python)
- [บทที่ 79 Checklist ก่อนบอกว่าคุณ "ใช้ Python ได้"](#บทที่-79-checklist-ก่อนบอกว่าคุณ-ใช้-python-ได้)
- [บทที่ 80 สรุปสุดท้าย](#บทที่-80-สรุปสุดท้าย)

### ภาคผนวก

- [ภาคผนวก A ตัวอย่างไฟล์ `.gitignore`](#ภาคผนวก-a-ตัวอย่างไฟล์-gitignore)
- [ภาคผนวก B ตัวอย่าง `pyproject.toml` แบบง่าย](#ภาคผนวก-b-ตัวอย่าง-pyprojecttoml-แบบง่าย)
- [ภาคผนวก C ตัวอย่าง README แบบสั้น](#ภาคผนวก-c-ตัวอย่าง-readme-แบบสั้น)
- [ภาคผนวก D ตัวอย่างโค้ดรวมหลายเรื่อง](#ภาคผนวก-d-ตัวอย่างโค้ดรวมหลายเรื่อง)
- [ภาคผนวก E คำศัพท์สำคัญ](#ภาคผนวก-e-คำศัพท์สำคัญ)
- [ภาคผนวก F แบบฝึกหัดเสริมอีกชุด](#ภาคผนวก-f-แบบฝึกหัดเสริมอีกชุด)
- [ภาคผนวก G แนวคิดการเรียนต่อหลังจบเอกสารนี้](#ภาคผนวก-g-แนวคิดการเรียนต่อหลังจบเอกสารนี้)
- [ภาคผนวก H สรุปแนวคิดสำคัญแบบสั้นมาก](#ภาคผนวก-h-สรุปแนวคิดสำคัญแบบสั้นมาก)
- [ภาคผนวก I ตัวอย่างแบบฝึกหัดพร้อมคำตอบเพิ่ม](#ภาคผนวก-i-ตัวอย่างแบบฝึกหัดพร้อมคำตอบเพิ่ม)
- [ภาคผนวก J ตารางทบทวนหัวข้อ](#ภาคผนวก-j-ตารางทบทวนหัวข้อ)

## วิธีใช้เอกสารนี้

1. อ่านตามลำดับจากบนลงล่าง
2. พิมพ์โค้ดตาม อย่าอ่านอย่างเดียว
3. รันทุกตัวอย่างด้วยตัวเอง
4. หากโค้ดพัง ให้ดูข้อความ error แล้วแก้ทีละจุด
5. จดสิ่งที่สงสัยไว้ แล้วกลับมาทบทวน
6. ทำแบบฝึกหัดทุกบท
7. เมื่อจบแล้ว ให้ทำโปรเจกต์สรุปท้ายเอกสาร

## สิ่งที่คุณจะได้จากเอกสารนี้

- เข้าใจวิธีติดตั้งและตั้งค่าสภาพแวดล้อม Python
- เข้าใจ syntax พื้นฐานที่ต้องใช้ทุกวัน
- ใช้ตัวแปร ชนิดข้อมูล และโครงสร้างข้อมูลได้
- เขียนเงื่อนไขและลูปได้
- สร้างฟังก์ชันและโมดูลของตัวเองได้
- อ่านเขียนไฟล์ได้
- จัดการ error ได้
- เข้าใจ OOP แบบใช้งานจริง
- ใช้ virtual environment ได้
- ติดตั้ง package ได้
- เขียน test ได้
- แยกโครงสร้างโปรเจกต์ได้
- ทำสคริปต์อัตโนมัติและ API เบื้องต้นได้

## รูปแบบที่ใช้ในเอกสาร

- คำว่า "ขั้นตอน" หมายถึงสิ่งที่ควรทำตามจริง
- คำว่า "อธิบาย" หมายถึงเหตุผลหรือแนวคิด
- คำว่า "ตัวอย่าง" หมายถึงโค้ดที่สามารถคัดลอกไปทดลองได้
- คำว่า "ข้อควรระวัง" หมายถึงจุดที่มือใหม่มักผิด
- คำว่า "แบบฝึกหัด" หมายถึงสิ่งที่ควรลองเองก่อนดูเฉลย

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 1 ทำความเข้าใจ Python ในภาพรวม

Python คือภาษาโปรแกรมที่อ่านง่าย

ไวยากรณ์ไม่รก

เหมาะกับงานหลายประเภท

เช่น

- งานเว็บ
- งาน automation
- งาน data analysis
- งาน machine learning
- งาน scripting
- งานทดสอบระบบ
- งานสร้าง API

### Python เหมาะกับใคร

- คนเริ่มต้น
- นักเรียน
- นักพัฒนา backend
- นักวิเคราะห์ข้อมูล
- QA automation
- DevOps
- ผู้ที่ต้องการสคริปต์ช่วยงานประจำ

### จุดเด่นของ Python

1. อ่านง่าย
2. เขียนสั้นกว่าหลายภาษา
3. ecosystem ใหญ่มาก
4. เรียนต่อยอดได้ไกล
5. ใช้ในงานจริงได้ทั้งเล็กและใหญ่

### จุดที่ต้องเข้าใจตั้งแต่แรก

1. Python ให้ความสำคัญกับ indentation
2. ช่องว่างหน้าบรรทัดมีความหมาย
3. ชนิดข้อมูลสำคัญมาก
4. ข้อความ error เป็นเพื่อนของคุณ
5. การแยกไฟล์และจัดโครงสร้างโปรเจกต์สำคัญเมื่อโปรเจกต์โตขึ้น

### ตัวอย่างโปรแกรมแรกแบบง่ายที่สุด

```python
print("Hello, Python 2026")
```

### อธิบาย

- `print()` ใช้แสดงผลออกหน้าจอ
- ข้อความต้องครอบด้วยเครื่องหมาย quote
- เมื่อรันแล้วจะเห็นข้อความบน terminal

### ขั้นตอนทดลอง

1. เปิด editor
2. สร้างไฟล์ชื่อ `hello.py`
3. วางโค้ดตัวอย่าง
4. บันทึกไฟล์
5. รันด้วยคำสั่ง `python hello.py`

### แบบฝึกหัด

1. เปลี่ยนข้อความเป็นชื่อของคุณ
2. พิมพ์ 3 บรรทัดติดกัน
3. ลองพิมพ์ภาษาไทย

```python
print("สวัสดี")
print("ฉันกำลังเรียน Python")
print("ปี 2026 คือปีที่ฉันเริ่มจริงจัง")
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 2 การติดตั้ง Python และเครื่องมือที่ควรมี

ในปี 2026 การติดตั้ง Python ไม่ควรทำแบบสุ่ม

ควรมีแนวทางที่สะอาด

ตรวจสอบได้

และดูแลง่าย

### เครื่องมือพื้นฐานที่ควรมี

1. Python
2. Terminal
3. Code editor เช่น VS Code
4. Virtual environment
5. Package manager ที่ใช้งานกับ Python

### ขั้นตอนตรวจสอบว่ามี Python แล้วหรือยัง

รันคำสั่งต่อไปนี้ใน terminal

```bash
python --version
```

ถ้าเครื่องของคุณใช้ `python3`

ให้ลอง

```bash
python3 --version
```

### ผลลัพธ์ที่ควรเห็น

คุณควรเห็นเวอร์ชัน Python

เช่น

```text
Python 3.x.x
```

### ถ้ายังไม่มี Python

ให้ติดตั้งจากแหล่งที่เชื่อถือได้

หลักคิดมีดังนี้

1. ใช้ตัวติดตั้งที่เป็นทางการหรือผ่านตัวจัดการแพ็กเกจของระบบ
2. อย่าปะปน Python หลายตัวแบบไม่รู้ว่าใช้อะไรอยู่
3. หลังติดตั้งแล้ว ตรวจสอบ path ให้ชัดเจน

### ตรวจสอบ path ของ Python

```bash
which python
```

หรือ

```bash
which python3
```

### ทำไมเรื่อง path สำคัญ

เพราะบางเครื่องมี Python มากกว่าหนึ่งชุด

เช่น

- Python จากระบบปฏิบัติการ
- Python ที่ติดตั้งเพิ่ม
- Python จากเครื่องมือ environment manager

ถ้าคุณไม่รู้ว่าเรียกตัวไหนอยู่

อาจติดตั้ง package ผิดที่

หรือรันไฟล์ด้วย interpreter คนละตัว

### ขั้นตอนตั้งค่า editor

1. ติดตั้ง VS Code หรือ editor ที่คุณถนัด
2. เปิดโฟลเดอร์งานแทนการเปิดไฟล์เดี่ยวลอย ๆ
3. เลือก Python interpreter ให้ตรงกับโปรเจกต์
4. เปิด terminal ภายใน editor
5. ทดลองรันไฟล์แรก

### ตัวอย่างโครงสร้างโฟลเดอร์เริ่มต้น

```text
my-python-learning/
├── docs/
├── src/
├── tests/
└── README.md
```

### แบบฝึกหัด

1. ตรวจสอบเวอร์ชัน Python ในเครื่อง
2. หา path ของ Python ที่ใช้งานจริง
3. สร้างโฟลเดอร์สำหรับเรียน Python
4. สร้างไฟล์ `hello.py` และรันให้ได้

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 3 การรัน Python แบบต่าง ๆ

คุณสามารถใช้ Python ได้หลายแบบ

แต่ละแบบเหมาะกับงานต่างกัน

### แบบที่ 1 รันผ่าน REPL

REPL คือโหมดโต้ตอบ

คุณพิมพ์แล้วเห็นผลทันที

```bash
python
```

จากนั้นลองพิมพ์

```python
2 + 3
```

### ข้อดีของ REPL

- เหมาะกับทดลองคำสั่งเร็ว ๆ
- เหมาะกับตรวจสอบค่าตัวแปร
- เหมาะกับเรียน syntax ใหม่

### แบบที่ 2 รันจากไฟล์

สร้างไฟล์ `main.py`

```python
print("run from file")
```

แล้วรัน

```bash
python main.py
```

### ข้อดีของการรันจากไฟล์

- เก็บโค้ดเป็นระบบ
- แก้ไขได้สะดวก
- แชร์ให้คนอื่นได้
- ใช้กับโปรเจกต์จริงได้

### แบบที่ 3 รันเป็นโมดูล

```bash
python -m http.server
```

### อธิบาย

คำสั่งนี้ให้ Python รันโมดูลชื่อ `http.server`

เหมาะสำหรับบางกรณีที่ package ถูกออกแบบให้รันแบบ module

### แบบที่ 4 รัน script ที่รับ argument

ไฟล์ `greet.py`

```python
import sys

print("argument count:", len(sys.argv))
print("arguments:", sys.argv)
```

รัน

```bash
python greet.py thai python 2026
```

### สิ่งที่ควรจำ

1. REPL เหมาะกับทดลอง
2. ไฟล์เหมาะกับงานจริง
3. `-m` ใช้กับโมดูล
4. argument ทำให้ script ยืดหยุ่นขึ้น

### แบบฝึกหัด

1. เปิด REPL แล้วลองคำนวณเลข
2. สร้างไฟล์ที่พิมพ์ชื่อคุณ
3. เขียน script ที่แสดง argument

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 4 ตัวแปรและการกำหนดค่า

ตัวแปรคือชื่อที่ใช้เก็บข้อมูล

เช่นชื่อคน

อายุ

คะแนน

สถานะ

### ตัวอย่างพื้นฐาน

```python
name = "Nok"
age = 20
score = 88.5
is_active = True
```

### อธิบาย

- `name` เก็บข้อความ
- `age` เก็บจำนวนเต็ม
- `score` เก็บทศนิยม
- `is_active` เก็บค่าจริงหรือเท็จ

### หลักการตั้งชื่อตัวแปร

1. ใช้ชื่อที่สื่อความหมาย
2. ใช้ `snake_case`
3. หลีกเลี่ยงชื่อกว้างเกินไป เช่น `data`
4. หลีกเลี่ยงชื่อชนกับ keyword

### ตัวอย่างชื่อที่ดี

```python
first_name = "Mali"
total_price = 599
is_logged_in = False
student_count = 42
```

### ตัวอย่างชื่อที่ไม่ดี

```python
a = "Mali"
x = 599
flag = False
thing = 42
```

### การเปลี่ยนค่าตัวแปร

```python
count = 1
print(count)

count = 2
print(count)
```

### การกำหนดค่าหลายตัวพร้อมกัน

```python
x, y, z = 1, 2, 3
print(x, y, z)
```

### การสลับค่า

```python
left = "A"
right = "B"

left, right = right, left

print(left, right)
```

### ตรวจสอบชนิดข้อมูล

```python
value = 10
print(type(value))
```

### ข้อควรระวัง

1. Python เป็นภาษาที่เปลี่ยนชนิดค่าของตัวแปรได้
2. ชื่อตัวแปรที่ไม่ชัดจะทำให้ debug ยาก
3. อย่าตั้งชื่อตัวแปรเป็น `list`, `dict`, `str`

### แบบฝึกหัด

1. สร้างตัวแปรเก็บชื่อ อายุ และจังหวัด
2. พิมพ์ค่าทั้งหมดออกมา
3. เปลี่ยนอายุแล้วพิมพ์อีกครั้ง

```python
name = "Suda"
age = 18
province = "Chiang Mai"

print(name)
print(age)
print(province)

age = 19
print(age)
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 5 ชนิดข้อมูลพื้นฐาน

Python มีชนิดข้อมูลพื้นฐานหลายแบบ

การเข้าใจชนิดข้อมูลคือฐานสำคัญมาก

### จำนวนเต็ม `int`

```python
year = 2026
temperature = -5
```

### ทศนิยม `float`

```python
price = 19.99
ratio = 0.75
```

### ข้อความ `str`

```python
message = "Hello"
thai_message = "สวัสดี"
```

### จริงหรือเท็จ `bool`

```python
is_open = True
is_closed = False
```

### ไม่มีค่า `None`

```python
result = None
```

### ทดลองพิมพ์ชนิดข้อมูล

```python
print(type(2026))
print(type(19.99))
print(type("hello"))
print(type(True))
print(type(None))
```

### แปลงชนิดข้อมูล

```python
age_text = "25"
age_number = int(age_text)
print(age_number)
print(type(age_number))
```

### ตัวอย่างเพิ่มเติม

```python
score = 87
score_text = str(score)
print(score_text)
print(type(score_text))
```

```python
price_text = "15.5"
price_number = float(price_text)
print(price_number)
```

### ข้อควรระวังเรื่องการแปลงข้อมูล

โค้ดนี้จะพัง

```python
number = int("สิบ")
```

เพราะ `"สิบ"` ไม่ใช่ข้อความตัวเลขที่แปลงเป็น `int` ได้โดยตรง

### แบบฝึกหัด

1. สร้างตัวแปรชนิด `int`, `float`, `str`, `bool`
2. พิมพ์ชนิดของแต่ละตัว
3. แปลง `"100"` เป็นตัวเลข
4. แปลง `999` เป็นข้อความ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 6 การรับข้อมูลจากผู้ใช้

การรับข้อมูลจากผู้ใช้ใช้ `input()`

### ตัวอย่างแรก

```python
name = input("กรอกชื่อของคุณ: ")
print("สวัสดี", name)
```

### อธิบาย

- `input()` จะรอให้ผู้ใช้พิมพ์
- ค่าที่ได้กลับมาเป็น `str` เสมอ

### ถ้าต้องการเลข ต้องแปลงก่อน

```python
age = int(input("กรอกอายุ: "))
print("อายุของคุณคือ", age)
```

### ตัวอย่างโปรแกรมคำนวณอย่างง่าย

```python
first = float(input("เลขตัวที่ 1: "))
second = float(input("เลขตัวที่ 2: "))
total = first + second

print("ผลรวมคือ", total)
```

### ข้อควรระวัง

ถ้าผู้ใช้กรอกข้อความแทนตัวเลข

โปรแกรมจะ error

เราจะเรียนวิธีป้องกันในบทจัดการข้อผิดพลาด

### แบบฝึกหัด

1. รับชื่อและนามสกุล
2. รับความสูงและน้ำหนัก
3. คำนวณอายุในอีก 5 ปีข้างหน้า

```python
name = input("ชื่อ: ")
age = int(input("อายุ: "))

future_age = age + 5

print(name, "จะมีอายุ", future_age, "ปีในอีก 5 ปี")
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 7 การทำงานกับข้อความ String

String เป็นชนิดข้อมูลที่ใช้งานบ่อยมาก

### การสร้าง string

```python
single = 'hello'
double = "world"
multi = """ข้อความ
หลายบรรทัด"""
```

### การต่อข้อความ

```python
first_name = "Nok"
last_name = "Dee"
full_name = first_name + " " + last_name
print(full_name)
```

### f-string

นี่คือวิธีที่ควรใช้บ่อยในงานจริง

```python
name = "Mali"
age = 24
print(f"{name} อายุ {age} ปี")
```

### การเข้าถึงตัวอักษร

```python
word = "Python"
print(word[0])
print(word[1])
print(word[-1])
```

### slicing

```python
text = "ประเทศไทย"
print(text[0:3])
print(text[:4])
print(text[4:])
```

### เมธอดที่ใช้บ่อย

```python
message = "  Python 2026  "

print(message.strip())
print(message.lower())
print(message.upper())
print(message.replace("2026", "ขั้นสูง"))
```

### ตรวจสอบข้อความ

```python
email = "user@example.com"
print("@" in email)
print(email.startswith("user"))
print(email.endswith(".com"))
```

### แยกข้อความ

```python
data = "แดง,เขียว,น้ำเงิน"
colors = data.split(",")
print(colors)
```

### รวมข้อความ

```python
words = ["Python", "คือ", "ภาษา", "ที่อ่านง่าย"]
sentence = " ".join(words)
print(sentence)
```

### แบบฝึกหัด

1. รับชื่อจากผู้ใช้แล้วพิมพ์ด้วยตัวใหญ่
2. ตรวจสอบว่า email มี `@` หรือไม่
3. แยกประโยคจากข้อความคั่นด้วย comma

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 8 ตัวเลขและตัวดำเนินการ

Python มีตัวดำเนินการหลายชนิด

### คณิตศาสตร์พื้นฐาน

```python
print(10 + 3)
print(10 - 3)
print(10 * 3)
print(10 / 3)
print(10 // 3)
print(10 % 3)
print(10 ** 3)
```

### อธิบาย

- `/` หารแบบได้ทศนิยม
- `//` หารปัดลง
- `%` หาเศษ
- `**` ยกกำลัง

### ตัวดำเนินการเปรียบเทียบ

```python
print(10 == 10)
print(10 != 5)
print(10 > 5)
print(10 < 5)
print(10 >= 10)
print(10 <= 9)
```

### ตัวดำเนินการตรรกะ

```python
age = 20
has_ticket = True

print(age >= 18 and has_ticket)
print(age < 18 or has_ticket)
print(not has_ticket)
```

### ลำดับความสำคัญ

```python
result = 2 + 3 * 4
print(result)
```

### ใช้วงเล็บเพื่อให้อ่านง่าย

```python
result = (2 + 3) * 4
print(result)
```

### แบบฝึกหัด

1. คำนวณพื้นที่สี่เหลี่ยม
2. คำนวณเศษจากการหาร
3. เขียนเงื่อนไขตรวจสอบอายุผ่านขั้นต่ำ 18 ปี

```python
width = 10
height = 5
area = width * height
print(area)
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 9 List

List คือชุดข้อมูลที่เรียงลำดับได้

และแก้ไขได้

### สร้าง list

```python
fruits = ["apple", "banana", "mango"]
numbers = [10, 20, 30]
mixed = ["python", 2026, True]
```

### เข้าถึงข้อมูล

```python
print(fruits[0])
print(fruits[1])
print(fruits[-1])
```

### แก้ไขค่า

```python
fruits[1] = "orange"
print(fruits)
```

### เพิ่มข้อมูล

```python
fruits.append("grape")
print(fruits)
```

### เพิ่มหลายค่า

```python
fruits.extend(["kiwi", "melon"])
print(fruits)
```

### แทรกตำแหน่ง

```python
fruits.insert(1, "papaya")
print(fruits)
```

### ลบข้อมูล

```python
fruits.remove("apple")
print(fruits)
```

```python
last_item = fruits.pop()
print(last_item)
print(fruits)
```

### ความยาวของ list

```python
print(len(fruits))
```

### ตรวจสอบสมาชิก

```python
print("mango" in fruits)
```

### วนลูปใน list

```python
for fruit in fruits:
    print(fruit)
```

### แบบฝึกหัด

1. สร้าง list รายวิชา
2. เพิ่มวิชาใหม่
3. ลบวิชาหนึ่งรายการ
4. วนลูปพิมพ์ทุกวิชา

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 10 Tuple และ Set

### Tuple

Tuple คล้าย list

แต่แก้ไขค่าไม่ได้หลังสร้างแล้ว

```python
point = (10, 20)
rgb = (255, 128, 0)
```

### ทำไมต้องใช้ tuple

1. ใช้เก็บข้อมูลที่ไม่ควรเปลี่ยน
2. อ่านแล้วสื่อว่าค่าเป็นชุดคงที่
3. ใช้เป็น key ในบางกรณีได้

### เข้าถึงค่าใน tuple

```python
print(point[0])
print(point[1])
```

### unpacking

```python
x, y = point
print(x)
print(y)
```

### Set

Set คือชุดข้อมูลไม่ซ้ำกัน

และไม่รับประกันลำดับ

```python
numbers = {1, 2, 3, 3, 2, 1}
print(numbers)
```

### เพิ่มค่าใน set

```python
numbers.add(4)
print(numbers)
```

### ลบค่า

```python
numbers.remove(2)
print(numbers)
```

### งานที่ set เหมาะมาก

1. กำจัดข้อมูลซ้ำ
2. ตรวจสอบสมาชิกเร็ว
3. ทำ union intersection difference

```python
a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)
print(a & b)
print(a - b)
```

### แบบฝึกหัด

1. สร้าง tuple เก็บวันเดือนปีเกิด
2. สร้าง set จากรายชื่อที่มีค่าซ้ำ
3. หาจำนวนสมาชิกที่ไม่ซ้ำ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 11 Dictionary

Dictionary คือโครงสร้างข้อมูลแบบ key-value

ใช้บ่อยมากในงานจริง

### ตัวอย่างพื้นฐาน

```python
student = {
    "name": "Nok",
    "age": 18,
    "grade": "A",
}
```

### เข้าถึงข้อมูล

```python
print(student["name"])
print(student["age"])
```

### เพิ่มหรือแก้ไขข้อมูล

```python
student["age"] = 19
student["school"] = "Bangkok School"
print(student)
```

### ใช้ `get()` ปลอดภัยกว่าในบางกรณี

```python
print(student.get("grade"))
print(student.get("email"))
print(student.get("email", "no email"))
```

### วนลูปผ่าน key และ value

```python
for key, value in student.items():
    print(key, value)
```

### ดึง key ทั้งหมด

```python
print(student.keys())
```

### ดึง value ทั้งหมด

```python
print(student.values())
```

### ตรวจสอบว่ามี key หรือไม่

```python
print("name" in student)
print("email" in student)
```

### แบบฝึกหัด

1. สร้าง dictionary เก็บข้อมูลสินค้า
2. เพิ่มราคา
3. วนลูปพิมพ์ทุก key-value

```python
product = {
    "name": "Keyboard",
    "price": 1290,
    "stock": 25,
}

for key, value in product.items():
    print(key, value)
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 12 Indentation และ Block

Python ไม่มีวงเล็บปีกกาเพื่อแบ่ง block

แต่ใช้ indentation

นี่คือหัวใจที่ต้องเข้าใจ

### ตัวอย่างถูกต้อง

```python
age = 20

if age >= 18:
    print("adult")
    print("can vote")
```

### ตัวอย่างผิด

```python
age = 20

if age >= 18:
print("adult")
```

### สิ่งที่ควรทำ

1. ใช้ 4 spaces ต่อระดับ
2. อย่าผสม tab กับ space
3. ตั้งค่า editor ให้ช่วยจัด indent

### ตัวอย่าง block หลายระดับ

```python
score = 85

if score >= 80:
    print("good")
    if score >= 90:
        print("excellent")
```

### แบบฝึกหัด

1. เขียน `if` ที่มี block 2 บรรทัด
2. เขียน `for` ที่มี `if` ซ้อนอยู่ข้างใน

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 13 เงื่อนไข if elif else

ใช้เงื่อนไขเพื่อตัดสินใจ

### ตัวอย่างพื้นฐาน

```python
age = 17

if age >= 18:
    print("ผ่าน")
else:
    print("ไม่ผ่าน")
```

### หลายเงื่อนไข

```python
score = 78

if score >= 80:
    print("A")
elif score >= 70:
    print("B")
elif score >= 60:
    print("C")
else:
    print("D")
```

### ใช้กับ string

```python
role = "admin"

if role == "admin":
    print("full access")
else:
    print("limited access")
```

### เงื่อนไขซ้อน

```python
age = 20
has_id = True

if age >= 18:
    if has_id:
        print("เข้าได้")
    else:
        print("ต้องมีบัตร")
else:
    print("อายุน้อยเกินไป")
```

### เขียนให้กระชับขึ้น

```python
if age >= 18 and has_id:
    print("เข้าได้")
```

### conditional expression

```python
status = "adult" if age >= 18 else "minor"
print(status)
```

### แบบฝึกหัด

1. เขียนโปรแกรมตัดเกรด
2. เขียนโปรแกรมตรวจสอบสิทธิ์เข้าใช้งาน
3. เขียนโปรแกรมประเมินอากาศจากอุณหภูมิ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 14 ลูป for

ลูป `for` ใช้เมื่อเราต้องการวนผ่านข้อมูล

### วนผ่าน list

```python
names = ["Ann", "Boy", "Cat"]

for name in names:
    print(name)
```

### วนผ่าน string

```python
for ch in "Python":
    print(ch)
```

### ใช้ `range()`

```python
for i in range(5):
    print(i)
```

### `range(start, stop)`

```python
for i in range(1, 6):
    print(i)
```

### `range(start, stop, step)`

```python
for i in range(0, 10, 2):
    print(i)
```

### ใช้ `enumerate()`

```python
fruits = ["apple", "banana", "mango"]

for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)
```

### วน dictionary

```python
student = {"name": "Nok", "age": 19}

for key, value in student.items():
    print(key, value)
```

### แบบฝึกหัด

1. พิมพ์เลข 1 ถึง 20
2. พิมพ์เลขคู่ 0 ถึง 20
3. แสดงลำดับสินค้าพร้อมหมายเลข

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 15 ลูป while

`while` ใช้เมื่อยังไม่รู้จำนวนรอบแน่ชัด

### ตัวอย่างพื้นฐาน

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

### ตัวอย่างรับค่าจนกว่าจะถูก

```python
password = ""

while password != "python2026":
    password = input("กรอกรหัสผ่าน: ")

print("เข้าสู่ระบบสำเร็จ")
```

### `break`

```python
for i in range(10):
    if i == 5:
        break
    print(i)
```

### `continue`

```python
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)
```

### ข้อควรระวัง

ลูป `while` อาจวนไม่จบถ้าลืมอัปเดตเงื่อนไข

### แบบฝึกหัด

1. สร้างโปรแกรมถามคำว่า `yes` จนกว่าจะพิมพ์ถูก
2. ใช้ `while` นับถอยหลังจาก 10 ถึง 1

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 16 ฟังก์ชัน

ฟังก์ชันช่วยให้เราแยกงานเป็นส่วนย่อย

ทำให้โค้ดอ่านง่าย

และใช้ซ้ำได้

### ฟังก์ชันแบบง่าย

```python
def say_hello():
    print("hello")
```

### เรียกใช้

```python
say_hello()
```

### ฟังก์ชันที่รับ parameter

```python
def greet(name):
    print(f"สวัสดี {name}")
```

```python
greet("Nok")
greet("Mali")
```

### ฟังก์ชันที่คืนค่า

```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

### default parameter

```python
def greet_user(name, prefix="คุณ"):
    print(f"สวัสดี {prefix}{name}")
```

```python
greet_user("แดง")
greet_user("แดง", prefix="คุณผู้ใช้ ")
```

### keyword argument

```python
def create_account(username, active=True, role="member"):
    print(username, active, role)

create_account(username="alice", role="admin")
```

### docstring

```python
def square(number):
    """คืนค่ากำลังสองของตัวเลขที่รับเข้ามา"""
    return number ** 2
```

### แบบฝึกหัด

1. เขียนฟังก์ชันหาพื้นที่สี่เหลี่ยม
2. เขียนฟังก์ชันต้อนรับผู้ใช้
3. เขียนฟังก์ชันคืนค่าเลขมากที่สุด 2 ค่า

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 17 Scope ของตัวแปร

ตัวแปรไม่ได้มองเห็นได้ทุกที่เท่ากัน

### local scope

```python
def show_message():
    message = "hello"
    print(message)

show_message()
```

ตัวแปร `message` ใช้ได้เฉพาะในฟังก์ชันนี้

### global scope

```python
site_name = "Python School"

def print_site():
    print(site_name)

print_site()
```

### คำแนะนำ

1. ใช้ local ให้มากที่สุด
2. อย่าพึ่ง global ถ้าไม่จำเป็น
3. ส่งค่าผ่าน parameter และ return จะชัดกว่า

### ตัวอย่างที่ดีกว่า

```python
def build_title(site_name):
    return f"ยินดีต้อนรับสู่ {site_name}"

title = build_title("Python School")
print(title)
```

### แบบฝึกหัด

1. สร้างตัวแปร global หนึ่งตัว
2. เขียนฟังก์ชันที่อ่านมัน
3. เขียนอีกแบบโดยส่งค่าผ่าน parameter

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 18 List Comprehension

เป็นวิธีสร้าง list แบบกระชับ

### ตัวอย่างพื้นฐาน

```python
numbers = [1, 2, 3, 4, 5]
squares = [n * n for n in numbers]
print(squares)
```

### พร้อมเงื่อนไข

```python
evens = [n for n in range(10) if n % 2 == 0]
print(evens)
```

### แปลงข้อมูล

```python
names = ["ann", "boy", "cat"]
upper_names = [name.upper() for name in names]
print(upper_names)
```

### เมื่อไรควรใช้

1. ใช้เมื่อ logic สั้นและชัด
2. ถ้ายาวเกินไปให้กลับไปใช้ `for` ปกติ

### แบบใช้ `for` ปกติ

```python
squares = []
for n in numbers:
    squares.append(n * n)
```

### แบบฝึกหัด

1. สร้าง list ของเลขยกกำลังสอง 1 ถึง 10
2. สร้าง list ของคำที่ยาวเกิน 3 ตัวอักษร

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 19 ฟังก์ชันมาตรฐานที่ใช้บ่อย

### `len()`

```python
print(len("python"))
print(len([1, 2, 3]))
```

### `sum()`

```python
print(sum([10, 20, 30]))
```

### `min()` และ `max()`

```python
scores = [55, 80, 99, 61]
print(min(scores))
print(max(scores))
```

### `sorted()`

```python
numbers = [3, 1, 4, 2]
print(sorted(numbers))
```

### `reversed()`

```python
items = [1, 2, 3]
print(list(reversed(items)))
```

### `any()` และ `all()`

```python
flags = [True, True, False]
print(any(flags))
print(all(flags))
```

### `zip()`

```python
names = ["Ann", "Boy", "Cat"]
scores = [90, 85, 88]

for name, score in zip(names, scores):
    print(name, score)
```

### แบบฝึกหัด

1. หา sum ของ list ตัวเลข
2. เรียงคะแนนจากน้อยไปมาก
3. รวมชื่อกับคะแนนด้วย `zip()`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 20 การ import โมดูล

เมื่อโปรแกรมใหญ่ขึ้น

เราจะไม่เขียนทุกอย่างในไฟล์เดียว

### import โมดูลมาตรฐาน

```python
import math

print(math.sqrt(16))
print(math.pi)
```

### import เฉพาะสิ่งที่ใช้

```python
from math import sqrt

print(sqrt(25))
```

### ตั้งชื่อย่อ

```python
import datetime as dt

print(dt.date.today())
```

### สร้างโมดูลของตัวเอง

ไฟล์ `calculator.py`

```python
def add(a, b):
    return a + b

def multiply(a, b):
    return a * b
```

ไฟล์ `main.py`

```python
import calculator

print(calculator.add(2, 3))
print(calculator.multiply(4, 5))
```

### ข้อควรระวัง

1. ชื่อไฟล์อย่าไปชนกับชื่อ package ดัง เช่น `math.py`
2. โครงสร้างไฟล์ต้องชัด
3. import วนกันไปมาจะสร้างปัญหา

### แบบฝึกหัด

1. สร้างไฟล์ helper เก็บฟังก์ชัน 2 ตัว
2. import มาใช้จากไฟล์หลัก

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 21 การจัดโครงสร้างโปรเจกต์

เมื่อเริ่มจริงจังกับโปรเจกต์

ให้จัดโฟลเดอร์ให้ชัดตั้งแต่ต้น

### ตัวอย่างโครงสร้าง

```text
awesome_app/
├── docs/
├── src/
│   └── awesome_app/
│       ├── __init__.py
│       ├── main.py
│       ├── utils.py
│       └── models.py
├── tests/
│   └── test_main.py
├── pyproject.toml
└── README.md
```

### เหตุผลที่โครงสร้างสำคัญ

1. หาไฟล์ง่าย
2. แยก source กับ tests ชัดเจน
3. ติดตั้ง package ได้ง่าย
4. ทีมทำงานร่วมกันง่าย

### ข้อแนะนำ

1. แยก `docs`, `src`, `tests`
2. ตั้งชื่อ package ให้สม่ำเสมอ
3. อย่าวาง script สำคัญกระจัดกระจาย

### แบบฝึกหัด

1. สร้างโฟลเดอร์โปรเจกต์ใหม่
2. วางไฟล์ตามตัวอย่าง
3. สร้าง `main.py` ที่รันได้

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 22 Virtual Environment

Virtual environment คือสิ่งจำเป็น

อย่าติดตั้งทุกอย่างลง Python กลางของเครื่องมั่ว ๆ

### ทำไมต้องใช้

1. แยก dependency ต่อโปรเจกต์
2. ป้องกัน version ชนกัน
3. ทำให้เครื่องสะอาด
4. ส่งต่องานให้คนอื่นง่าย

### สร้าง virtual environment

```bash
python -m venv .venv
```

### เปิดใช้งานบน shell แบบทั่วไป

```bash
source .venv/bin/activate
```

### ตรวจสอบว่าเปิดแล้วหรือยัง

ดูที่ prompt

มักจะมี `(.venv)` นำหน้า

หรือรัน

```bash
which python
```

path ควรชี้เข้า virtual environment

### ปิดใช้งาน

```bash
deactivate
```

### คำแนะนำการใช้งาน

1. สร้าง `.venv` ใน root ของโปรเจกต์
2. เพิ่ม `.venv/` ใน `.gitignore`
3. เปิดใช้งานก่อนติดตั้ง package เสมอ

### แบบฝึกหัด

1. สร้าง virtual environment
2. เปิดใช้งาน
3. ตรวจสอบ path ของ Python

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 23 การติดตั้ง Package

งานจริงแทบทุกโปรเจกต์ต้องใช้ package เพิ่ม

### ตัวอย่างการติดตั้ง

```bash
python -m pip install requests
```

### ตรวจสอบ package

```bash
python -m pip list
```

### บันทึก dependency

```bash
python -m pip freeze > requirements.txt
```

### ติดตั้งจากไฟล์ dependency

```bash
python -m pip install -r requirements.txt
```

### คำแนะนำ

1. ติดตั้งภายใน virtual environment
2. ใช้คำสั่งผ่าน `python -m pip` เพื่อให้แน่ใจว่า pip ตรงกับ interpreter ที่ใช้อยู่
3. อย่าปล่อย dependency ลอยโดยไม่บันทึก

### ตัวอย่างใช้งาน package ภายนอก

```python
import requests

response = requests.get("https://example.com")
print(response.status_code)
```

### แบบฝึกหัด

1. ติดตั้ง package ที่คุณเลือก 1 ตัว
2. import และใช้งานพื้นฐาน
3. export dependency ออกเป็นไฟล์

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 24 การอ่านและเขียนไฟล์

ไฟล์เป็นพื้นฐานของงานจริงจำนวนมาก

เช่น log

config

ข้อมูลดิบ

รายงาน

### อ่านไฟล์ข้อความ

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
```

### เขียนไฟล์ข้อความ

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("บรรทัดที่ 1\n")
    file.write("บรรทัดที่ 2\n")
```

### เพิ่มท้ายไฟล์

```python
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("บรรทัดใหม่ต่อท้าย\n")
```

### อ่านทีละบรรทัด

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

### ทำไมใช้ `with`

เพราะไฟล์จะถูกปิดให้อัตโนมัติ

ปลอดภัยกว่า

และอ่านง่ายกว่า

### แบบฝึกหัด

1. สร้างไฟล์ `todo.txt`
2. เขียน 3 บรรทัด
3. อ่านกลับมาทีละบรรทัด

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 25 Path และ pathlib

ในงานจริงการจัดการ path สำคัญมาก

โดยเฉพาะโปรเจกต์ข้ามระบบปฏิบัติการ

### ใช้ `pathlib`

```python
from pathlib import Path

current = Path(".")
print(current.resolve())
```

### สร้าง path

```python
from pathlib import Path

file_path = Path("data") / "users.txt"
print(file_path)
```

### ตรวจสอบว่าไฟล์มีอยู่หรือไม่

```python
from pathlib import Path

file_path = Path("notes.txt")
print(file_path.exists())
print(file_path.is_file())
```

### สร้างโฟลเดอร์

```python
from pathlib import Path

Path("output").mkdir(exist_ok=True)
```

### เขียนและอ่านด้วย pathlib

```python
from pathlib import Path

path = Path("sample.txt")
path.write_text("hello", encoding="utf-8")
print(path.read_text(encoding="utf-8"))
```

### แบบฝึกหัด

1. สร้างโฟลเดอร์ `data`
2. สร้างไฟล์ `data/info.txt`
3. อ่านข้อมูลจากไฟล์นั้น

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 26 การจัดการข้อผิดพลาดด้วย try except

Error เกิดเป็นเรื่องปกติ

สิ่งสำคัญคือจัดการอย่างถูกต้อง

### ตัวอย่างง่าย

```python
try:
    number = int(input("กรอกตัวเลข: "))
    print(number)
except ValueError:
    print("กรุณากรอกตัวเลขที่ถูกต้อง")
```

### จับหลายประเภท

```python
try:
    value = 10 / 0
except ZeroDivisionError:
    print("หารด้วยศูนย์ไม่ได้")
```

### ใช้ `else`

```python
try:
    number = int("123")
except ValueError:
    print("แปลงไม่ได้")
else:
    print("สำเร็จ", number)
```

### ใช้ `finally`

```python
try:
    print("เริ่ม")
finally:
    print("จบไม่ว่าเกิดอะไรขึ้น")
```

### หลักการสำคัญ

1. จับเฉพาะ error ที่คาดหมาย
2. อย่าเขียน `except:` เปล่าแบบไม่จำเป็น
3. ข้อความ error ควรบอกผู้ใช้ว่าต้องทำอะไรต่อ

### แบบฝึกหัด

1. รับเลขสองตัวแล้วหารกัน
2. ป้องกันการหารด้วยศูนย์
3. ป้องกันการกรอกค่าที่ไม่ใช่ตัวเลข

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 27 การ raise Exception ของตัวเอง

บางครั้งเราต้องโยน error เองเมื่อข้อมูลไม่ถูกต้อง

### ตัวอย่าง

```python
def set_age(age):
    if age < 0:
        raise ValueError("age ต้องไม่ติดลบ")
    return age
```

### ใช้งาน

```python
try:
    print(set_age(-1))
except ValueError as error:
    print("เกิดข้อผิดพลาด:", error)
```

### ใช้เมื่อไร

1. input ไม่ผ่านกฎธุรกิจ
2. state ของโปรแกรมไม่ถูกต้อง
3. มีข้อมูลบังคับแต่ไม่ถูกส่งมา

### แบบฝึกหัด

1. เขียนฟังก์ชันรับราคา
2. ถ้าราคาติดลบให้ raise error

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 28 ฟังก์ชันขั้นสูงเล็กน้อย

### `*args`

```python
def total_sum(*numbers):
    return sum(numbers)

print(total_sum(1, 2, 3, 4))
```

### `**kwargs`

```python
def show_profile(**info):
    for key, value in info.items():
        print(key, value)

show_profile(name="Nok", age=20, city="Bangkok")
```

### keyword-only argument

```python
def create_user(name, *, active=True):
    print(name, active)

create_user("Ann", active=False)
```

### แบบฝึกหัด

1. เขียนฟังก์ชันรับตัวเลขไม่จำกัดจำนวนแล้วหาผลรวม
2. เขียนฟังก์ชันพิมพ์ข้อมูลผู้ใช้จาก `kwargs`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 29 Lambda และการใช้อย่างพอดี

Lambda คือฟังก์ชันสั้น ๆ แบบไม่ตั้งชื่อ

### ตัวอย่าง

```python
double = lambda x: x * 2
print(double(5))
```

### ใช้กับ `sorted`

```python
users = [
    {"name": "Nok", "age": 20},
    {"name": "Ann", "age": 18},
    {"name": "Boy", "age": 22},
]

sorted_users = sorted(users, key=lambda user: user["age"])
print(sorted_users)
```

### คำแนะนำ

1. ใช้เมื่อ logic สั้นจริง
2. ถ้าซับซ้อนให้ใช้ `def`

### แบบฝึกหัด

1. เรียงรายการสินค้าตามราคา
2. สร้าง lambda คูณสาม

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 30 OOP พื้นฐาน

Object-Oriented Programming เป็นวิธีจัดโค้ดอีกแบบ

เหมาะเมื่อข้อมูลและพฤติกรรมเกี่ยวข้องกัน

### คลาสแรก

```python
class Dog:
    def bark(self):
        print("woof")
```

### สร้าง object

```python
dog = Dog()
dog.bark()
```

### ใช้ `__init__`

```python
class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"ฉันชื่อ {self.name} อายุ {self.age} ปี")
```

```python
user = User("Mali", 21)
user.introduce()
```

### อธิบาย

- `class` คือแบบพิมพ์
- object คือข้อมูลที่สร้างจาก class
- `self` อ้างถึง object ปัจจุบัน

### แบบฝึกหัด

1. สร้าง class `Book`
2. ให้มีชื่อหนังสือกับราคา
3. สร้าง method แสดงรายละเอียด

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 31 OOP ระดับใช้งานจริง

### method ที่เปลี่ยนสถานะ object

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("ยอดเงินไม่พอ")
        self.balance -= amount

    def show_balance(self):
        print(f"{self.owner} มียอดเงิน {self.balance}")
```

```python
account = BankAccount("Nok", 1000)
account.deposit(500)
account.withdraw(300)
account.show_balance()
```

### หลักคิด

1. object ควรรับผิดชอบข้อมูลของตัวเอง
2. method ควรมีหน้าที่ชัด
3. validation ควรอยู่ใกล้ข้อมูล

### แบบฝึกหัด

1. สร้าง class `Cart`
2. ให้เพิ่มสินค้าได้
3. คำนวณยอดรวมได้

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 32 Inheritance และ Composition

มือใหม่มักพยายามใช้ inheritance เร็วเกินไป

ควรรู้ทั้งสองแบบ

### Inheritance ตัวอย่าง

```python
class Animal:
    def speak(self):
        print("some sound")

class Cat(Animal):
    def speak(self):
        print("meow")
```

```python
cat = Cat()
cat.speak()
```

### Composition ตัวอย่าง

```python
class Engine:
    def start(self):
        print("engine started")

class Car:
    def __init__(self):
        self.engine = Engine()

    def start(self):
        self.engine.start()
        print("car ready")
```

### คำแนะนำเชิงปฏิบัติ

1. ถ้าความสัมพันธ์เป็น "มี" ให้คิดถึง composition
2. ถ้าเป็น "คือ" จริง ๆ ค่อยคิดถึง inheritance
3. อย่าใช้ inheritance เพียงเพื่อลดบรรทัด

### แบบฝึกหัด

1. สร้าง `Animal` และ `Dog`
2. สร้าง `Computer` ที่มี `CPU`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 33 Dataclass

ถ้าคลาสของคุณเอาไว้เก็บข้อมูลเป็นหลัก

`dataclass` ช่วยลด boilerplate

### ตัวอย่าง

```python
from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float
    stock: int
```

```python
product = Product("Mouse", 590.0, 10)
print(product)
print(product.name)
```

### ข้อดี

1. เขียนสั้น
2. มี `__init__` ให้
3. มี representation ให้อ่านง่าย

### แบบฝึกหัด

1. สร้าง dataclass สำหรับ `Student`
2. เก็บชื่อ อายุ คะแนน

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 34 Type Hint

Type hint ไม่ได้บังคับรันไทม์แบบเข้มเหมือนบางภาษา

แต่ช่วยให้อ่านง่ายและใช้เครื่องมือตรวจสอบได้ดีขึ้น

### ตัวอย่างพื้นฐาน

```python
def add(a: int, b: int) -> int:
    return a + b
```

### กับ list

```python
def average(scores: list[int]) -> float:
    return sum(scores) / len(scores)
```

### กับ dict

```python
def show_user(user: dict[str, str]) -> None:
    print(user)
```

### ใช้กับ dataclass

```python
from dataclasses import dataclass

@dataclass
class User:
    name: str
    age: int
```

### คำแนะนำ

1. ใส่ type hint ใน public function
2. โค้ดทีมจะอ่านง่ายขึ้น
3. editor ช่วย autocomplete และตรวจจับพลาดบางอย่างได้

### แบบฝึกหัด

1. ใส่ type hint ให้ฟังก์ชันในบทก่อน
2. สร้างฟังก์ชันรับ `list[int]`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 35 Iterator และ Generator

หัวข้อนี้สำคัญเมื่อเริ่มจัดการข้อมูลจำนวนมาก

### Generator function

```python
def count_up_to(limit):
    number = 1
    while number <= limit:
        yield number
        number += 1
```

```python
for item in count_up_to(5):
    print(item)
```

### ทำไม generator มีประโยชน์

1. ประหยัดหน่วยความจำ
2. ส่งค่าทีละตัว
3. เหมาะกับข้อมูลขนาดใหญ่

### เปรียบเทียบกับ list

```python
numbers = [n * 2 for n in range(5)]
print(numbers)
```

```python
numbers = (n * 2 for n in range(5))
print(numbers)
for n in numbers:
    print(n)
```

### แบบฝึกหัด

1. เขียน generator ให้เลขคู่ถึง 20
2. วนลูปแสดงผลทีละตัว

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 36 การทำงานกับ JSON

JSON ใช้บ่อยมากกับ API และ config

### แปลง dict เป็น JSON

```python
import json

user = {
    "name": "Nok",
    "age": 20,
    "active": True,
}

json_text = json.dumps(user, ensure_ascii=False, indent=2)
print(json_text)
```

### แปลง JSON กลับเป็น dict

```python
import json

text = '{"name": "Mali", "age": 21}'
data = json.loads(text)
print(data["name"])
```

### อ่าน JSON จากไฟล์

```python
import json

with open("user.json", "r", encoding="utf-8") as file:
    data = json.load(file)
    print(data)
```

### เขียน JSON ลงไฟล์

```python
import json

payload = {"topic": "python", "year": 2026}

with open("config.json", "w", encoding="utf-8") as file:
    json.dump(payload, file, ensure_ascii=False, indent=2)
```

### แบบฝึกหัด

1. สร้าง dict ข้อมูลนักเรียน
2. เขียนเป็นไฟล์ JSON
3. อ่านกลับมาแล้วพิมพ์

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 37 CSV เบื้องต้น

CSV ยังพบได้เยอะในงานสำนักงานและ data import/export

### เขียน CSV

```python
import csv

rows = [
    ["name", "score"],
    ["Ann", 90],
    ["Boy", 85],
]

with open("scores.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)
```

### อ่าน CSV

```python
import csv

with open("scores.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
```

### ใช้ DictReader

```python
import csv

with open("scores.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["name"], row["score"])
```

### แบบฝึกหัด

1. สร้างไฟล์ CSV รายชื่อสินค้า
2. อ่านแล้วหาผลรวมราคา

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 38 Date และ Time

เวลาคือข้อมูลที่ทำให้หลายโปรเจกต์ซับซ้อน

เริ่มจากพื้นฐานให้แม่นก่อน

### วันที่ปัจจุบัน

```python
from datetime import date

today = date.today()
print(today)
```

### วันเวลาแบบเต็ม

```python
from datetime import datetime

now = datetime.now()
print(now)
```

### format เวลา

```python
from datetime import datetime

now = datetime.now()
print(now.strftime("%Y-%m-%d %H:%M:%S"))
```

### แปลงข้อความเป็นวันเวลา

```python
from datetime import datetime

text = "2026-03-20 14:30:00"
dt = datetime.strptime(text, "%Y-%m-%d %H:%M:%S")
print(dt)
```

### คำนวณวัน

```python
from datetime import date, timedelta

today = date.today()
next_week = today + timedelta(days=7)
print(next_week)
```

### แบบฝึกหัด

1. พิมพ์วันเวลาปัจจุบัน
2. บวกวันอีก 30 วัน
3. รับวันเกิดแล้วคำนวณอายุคร่าว ๆ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 39 การอ่าน argument จาก command line

งาน script มักรับค่าเข้าจาก command line

### ใช้ `sys.argv`

```python
import sys

print(sys.argv)
```

### ตัวอย่างโปรแกรมบวกเลข

```python
import sys

first = int(sys.argv[1])
second = int(sys.argv[2])

print(first + second)
```

รัน

```bash
python add.py 10 20
```

### ใช้ `argparse` อย่างเป็นระบบ

```python
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--name", required=True)
parser.add_argument("--age", type=int, required=True)
args = parser.parse_args()

print(args.name)
print(args.age)
```

รัน

```bash
python profile.py --name Nok --age 20
```

### แบบฝึกหัด

1. สร้าง script รับชื่อสินค้าและราคา
2. ใช้ `argparse`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 40 Logging

การใช้ `print()` อย่างเดียวไม่พอสำหรับโปรแกรมจริง

`logging` ช่วยให้ควบคุมระดับข้อความได้

### ตัวอย่างพื้นฐาน

```python
import logging

logging.basicConfig(level=logging.INFO)

logging.debug("debug message")
logging.info("info message")
logging.warning("warning message")
logging.error("error message")
```

### เขียน log ลงไฟล์

```python
import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

logging.info("application started")
```

### คำแนะนำ

1. ใช้ `info` กับเหตุการณ์ปกติที่สำคัญ
2. ใช้ `warning` เมื่อมีสิ่งผิดปกติแต่ยังไปต่อได้
3. ใช้ `error` เมื่อเกิดปัญหา

### แบบฝึกหัด

1. เปลี่ยนโปรแกรมรับ input ให้เขียน log เมื่อรับค่าได้สำเร็จ
2. เขียน error log เมื่อแปลงเลขไม่สำเร็จ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 41 การทดสอบด้วย unittest

การทดสอบทำให้มั่นใจว่าโค้ดยังทำงานถูก

### ไฟล์ `calculator.py`

```python
def add(a, b):
    return a + b
```

### ไฟล์ `test_calculator.py`

```python
import unittest
from calculator import add


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)


if __name__ == "__main__":
    unittest.main()
```

### รัน

```bash
python -m unittest
```

### แนวคิด

1. ทดสอบพฤติกรรมที่คาดหวัง
2. ตั้งชื่อ test ให้สื่อชัด
3. เริ่มจากฟังก์ชันเล็กก่อน

### แบบฝึกหัด

1. เขียน test ให้ฟังก์ชันลบเลข
2. เพิ่มกรณีทดสอบเลขติดลบ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 42 การทดสอบด้วย pytest เบื้องต้น

หลายทีมชอบ `pytest` เพราะเขียนสั้นและอ่านง่าย

### ติดตั้ง

```bash
python -m pip install pytest
```

### ไฟล์ `math_utils.py`

```python
def multiply(a, b):
    return a * b
```

### ไฟล์ `test_math_utils.py`

```python
from math_utils import multiply


def test_multiply():
    assert multiply(3, 4) == 12
```

### รัน

```bash
pytest
```

### แบบฝึกหัด

1. เขียน test ฟังก์ชันหาร
2. ทดสอบกรณีหารด้วยศูนย์

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 43 การแยก config ออกจากโค้ด

อย่าฝังค่า config กระจายไปทั่วโปรเจกต์

### ตัวอย่าง config แบบง่าย

ไฟล์ `config.py`

```python
APP_NAME = "Thai Python App"
DEBUG = True
API_TIMEOUT = 10
```

ไฟล์ `main.py`

```python
import config

print(config.APP_NAME)
print(config.DEBUG)
```

### ใช้ environment variable

```python
import os

debug = os.getenv("DEBUG", "false").lower() == "true"
print(debug)
```

### ทำไม environment variable สำคัญ

1. แยก secret ออกจากโค้ด
2. เปลี่ยนค่าตาม environment ได้
3. ใช้ใน deployment จริงได้ดี

### แบบฝึกหัด

1. สร้าง config ไฟล์
2. อ่านค่า `APP_ENV` จาก environment

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 44 การทำงานกับ Environment Variable

### อ่านค่า

```python
import os

api_key = os.getenv("API_KEY")
print(api_key)
```

### ตั้งค่าก่อนรันใน shell

```bash
export API_KEY="demo-key"
python main.py
```

### ใช้ค่า default

```python
import os

port = int(os.getenv("PORT", "8000"))
print(port)
```

### ข้อควรระวัง

1. อย่า hardcode secret
2. อย่า commit secret ลง git
3. ถ้าค่าจำเป็นมาก ควรตรวจสอบว่ามีจริง

### ตัวอย่างตรวจสอบ

```python
import os

api_key = os.getenv("API_KEY")

if not api_key:
    raise RuntimeError("ต้องตั้งค่า API_KEY ก่อน")
```

### แบบฝึกหัด

1. อ่านค่า `APP_MODE`
2. ตั้งค่า default ถ้าไม่มี
3. ตรวจสอบ `API_KEY` ว่ามีหรือไม่

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 45 การดาวน์โหลดข้อมูลจากเว็บแบบง่าย

หัวข้อนี้ใช้ package ภายนอกบ่อย

เช่น `requests`

### ตัวอย่าง GET request

```python
import requests

response = requests.get("https://httpbin.org/get", timeout=10)
print(response.status_code)
print(response.text)
```

### อ่าน JSON response

```python
import requests

response = requests.get("https://httpbin.org/json", timeout=10)
data = response.json()
print(data)
```

### ส่ง query parameter

```python
import requests

params = {"q": "python", "year": 2026}
response = requests.get("https://httpbin.org/get", params=params, timeout=10)
print(response.json())
```

### ตรวจสอบสถานะ

```python
import requests

response = requests.get("https://httpbin.org/status/200", timeout=10)
response.raise_for_status()
print("ok")
```

### ข้อควรระวัง

1. ตั้ง timeout เสมอ
2. คิดเรื่อง error network
3. อย่า assume ว่า response จะเป็น JSON ทุกครั้ง

### แบบฝึกหัด

1. ดึงข้อมูลจาก endpoint demo
2. พิมพ์ status code
3. จัดการ error หากเชื่อมต่อไม่ได้

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 46 การส่งข้อมูลแบบ POST

### ส่ง JSON

```python
import requests

payload = {
    "name": "Nok",
    "role": "student",
}

response = requests.post(
    "https://httpbin.org/post",
    json=payload,
    timeout=10,
)

print(response.status_code)
print(response.json())
```

### ส่ง form data

```python
import requests

payload = {"username": "demo", "password": "secret"}
response = requests.post("https://httpbin.org/post", data=payload, timeout=10)
print(response.json())
```

### แบบฝึกหัด

1. ส่ง JSON ไปยัง endpoint ทดสอบ
2. ตรวจสอบ response กลับมา

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 47 การเขียน API เล็ก ๆ ด้วย FastAPI ตัวอย่าง

บทนี้ให้ภาพรวม

เพื่อให้คุณเห็นว่าพื้นฐานทั้งหมดก่อนหน้านี้เอาไปต่อยอดอย่างไร

### ติดตั้ง

```bash
python -m pip install fastapi uvicorn
```

### ไฟล์ `app.py`

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "hello"}


@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}
```

### รัน

```bash
uvicorn app:app --reload
```

### สิ่งที่ได้เรียนรู้จากตัวอย่างนี้

1. ฟังก์ชัน Python กลายเป็น endpoint ได้
2. type hint ช่วยแปลงและตรวจสอบข้อมูล
3. การจัด route เป็นงานต่อยอดจากพื้นฐาน function และ module

### แบบฝึกหัด

1. เพิ่ม route `/health`
2. เพิ่ม route รับ query parameter

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 48 การอ่านไฟล์และประมวลผลข้อมูลจริง

สมมติว่าเรามีไฟล์คะแนนนักเรียน

และต้องการสรุปข้อมูล

### ไฟล์ `scores.txt`

```text
Ann,90
Boy,85
Cat,78
```

### โปรแกรมอ่านไฟล์

```python
students = []

with open("scores.txt", "r", encoding="utf-8") as file:
    for line in file:
        name, score_text = line.strip().split(",")
        students.append({"name": name, "score": int(score_text)})

print(students)
```

### คำนวณคะแนนเฉลี่ย

```python
students = [
    {"name": "Ann", "score": 90},
    {"name": "Boy", "score": 85},
    {"name": "Cat", "score": 78},
]

average = sum(student["score"] for student in students) / len(students)
print(average)
```

### หาคนที่ได้คะแนนสูงสุด

```python
top_student = max(students, key=lambda student: student["score"])
print(top_student)
```

### แบบฝึกหัด

1. อ่านไฟล์คะแนนจริง
2. หาค่าเฉลี่ย
3. หาคนคะแนนต่ำสุด
4. สร้างรายงานใหม่เป็นไฟล์

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 49 การเขียนสคริปต์อัตโนมัติ

หนึ่งในงานที่ Python คุ้มค่ามากคือ automation

### ตัวอย่างเปลี่ยนชื่อไฟล์

```python
from pathlib import Path

folder = Path("reports")

for file_path in folder.glob("*.txt"):
    new_name = file_path.with_name(f"done_{file_path.name}")
    file_path.rename(new_name)
```

### ตัวอย่างสร้างรายงานจากข้อมูล

```python
sales = [
    {"item": "Pen", "qty": 10, "price": 15},
    {"item": "Book", "qty": 5, "price": 50},
]

with open("report.txt", "w", encoding="utf-8") as file:
    for row in sales:
        total = row["qty"] * row["price"]
        file.write(f"{row['item']} = {total}\n")
```

### หลักคิดเวลาเขียน automation

1. เริ่มจากงานซ้ำ ๆ ก่อน
2. ทำให้ปลอดภัย
3. ทดสอบกับข้อมูลตัวอย่างก่อน
4. log สิ่งที่โปรแกรมทำ

### แบบฝึกหัด

1. สร้างสคริปต์เปลี่ยนนามสกุลไฟล์
2. สร้างสคริปต์รวมข้อความจากหลายไฟล์

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 50 การใช้ comprehension กับ dictionary และ set

### Dictionary comprehension

```python
scores = {"ann": 90, "boy": 80, "cat": 70}
bonus_scores = {name: score + 5 for name, score in scores.items()}
print(bonus_scores)
```

### Filter ใน dictionary comprehension

```python
passed = {name: score for name, score in scores.items() if score >= 80}
print(passed)
```

### Set comprehension

```python
lengths = {len(word) for word in ["python", "java", "go", "rust"]}
print(lengths)
```

### แบบฝึกหัด

1. สร้าง dictionary ใหม่ที่แปลงชื่อเป็นตัวใหญ่
2. สร้าง set ของตัวเลขยกกำลังสอง

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 51 การ sort ข้อมูลซับซ้อน

งานจริงไม่ได้ sort แค่เลขล้วน

### sort list ของ dict

```python
products = [
    {"name": "Mouse", "price": 590},
    {"name": "Keyboard", "price": 1290},
    {"name": "Monitor", "price": 4500},
]

products_sorted = sorted(products, key=lambda item: item["price"])
print(products_sorted)
```

### sort จากมากไปน้อย

```python
products_sorted = sorted(products, key=lambda item: item["price"], reverse=True)
print(products_sorted)
```

### sort ด้วยหลายเงื่อนไข

```python
users = [
    {"name": "Ann", "score": 90},
    {"name": "Boy", "score": 90},
    {"name": "Cat", "score": 85},
]

users_sorted = sorted(users, key=lambda item: (-item["score"], item["name"]))
print(users_sorted)
```

### แบบฝึกหัด

1. เรียงนักเรียนจากคะแนนมากไปน้อย
2. ถ้าคะแนนเท่ากันให้เรียงตามชื่อ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 52 การใช้ enumerate zip map filter

### `enumerate`

```python
items = ["A", "B", "C"]

for index, item in enumerate(items, start=1):
    print(index, item)
```

### `zip`

```python
names = ["Ann", "Boy"]
scores = [90, 80]

for name, score in zip(names, scores):
    print(name, score)
```

### `map`

```python
numbers = [1, 2, 3]
result = list(map(lambda x: x * 2, numbers))
print(result)
```

### `filter`

```python
numbers = [1, 2, 3, 4, 5]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)
```

### คำแนะนำ

ใน Python สมัยใหม่

หลายครั้ง list comprehension อ่านง่ายกว่า `map` และ `filter`

### แบบฝึกหัด

1. ใช้ `enumerate` แสดงลำดับสินค้า
2. ใช้ `zip` รวมชื่อกับเบอร์โทร
3. ใช้ comprehension แทน `map`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 53 การเขียนไฟล์หลายรูปแบบแบบปลอดภัย

### เขียน text

```python
with open("log.txt", "w", encoding="utf-8") as file:
    file.write("เริ่มต้นระบบ\n")
```

### เขียน JSON

```python
import json

data = {"name": "Demo", "ok": True}

with open("data.json", "w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=2)
```

### เขียน CSV

```python
import csv

with open("items.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "price"])
    writer.writerow(["Pen", 10])
```

### คำแนะนำ

1. ระบุ `encoding="utf-8"` เมื่อทำงานกับภาษาไทย
2. ใช้ `newline=""` กับ CSV
3. ใช้ `with` เสมอ

### แบบฝึกหัด

1. เขียนทั้ง 3 รูปแบบ
2. อ่านกลับมาทดสอบ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 54 Regular Expression เบื้องต้น

ใช้เมื่อต้องตรวจรูปแบบข้อความ

### ตัวอย่างตรวจ email แบบง่ายมาก

```python
import re

email = "user@example.com"
pattern = r"^[^@]+@[^@]+\.[^@]+$"

print(bool(re.match(pattern, email)))
```

### หาเลขทั้งหมดจากข้อความ

```python
import re

text = "order 15 total 300 code 88"
numbers = re.findall(r"\d+", text)
print(numbers)
```

### แทนที่ข้อความ

```python
import re

text = "ราคา 100 บาท"
result = re.sub(r"\d+", "999", text)
print(result)
```

### ข้อควรระวัง

1. regex มีพลังแต่ซับซ้อน
2. ใช้เท่าที่จำเป็น
3. ถ้า parsing ง่ายด้วย string method ให้ใช้วิธีง่ายก่อน

### แบบฝึกหัด

1. ดึงเลขโทรศัพท์จากข้อความ
2. ตรวจสอบรหัสผ่านความยาวขั้นต่ำ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 55 การจัดการกับไฟล์ขนาดใหญ่แบบทีละบรรทัด

อย่าอ่านทุกอย่างเข้าหน่วยความจำถ้าไฟล์ใหญ่มาก

### วิธีที่ถูกต้อง

```python
line_count = 0

with open("big.log", "r", encoding="utf-8") as file:
    for line in file:
        line_count += 1

print(line_count)
```

### filter เฉพาะบรรทัดที่สนใจ

```python
with open("app.log", "r", encoding="utf-8") as file:
    for line in file:
        if "ERROR" in line:
            print(line.strip())
```

### แบบฝึกหัด

1. นับจำนวนบรรทัดไฟล์
2. ดึงเฉพาะบรรทัดที่มีคำสำคัญ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 56 Context Manager

คุณใช้ context manager ผ่าน `with` ไปแล้ว

แต่ควรรู้แนวคิด

### ตัวอย่างง่าย

```python
with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("hello")
```

### อธิบาย

เมื่อออกจาก block

resource จะถูก cleanup

### แนวคิดประโยชน์

1. ปิดไฟล์อัตโนมัติ
2. ปล่อย resource อัตโนมัติ
3. โค้ดปลอดภัยขึ้น

### แบบฝึกหัด

1. เขียนตัวอย่างอ่านไฟล์ด้วย `with`
2. เปรียบเทียบกับการเปิดและปิดเอง

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 57 การใช้ pathlib กับการวนหาไฟล์

### หาไฟล์ `.py`

```python
from pathlib import Path

for path in Path(".").glob("*.py"):
    print(path)
```

### หาแบบ recursive

```python
from pathlib import Path

for path in Path(".").rglob("*.py"):
    print(path)
```

### นับจำนวนไฟล์

```python
from pathlib import Path

count = sum(1 for _ in Path(".").rglob("*.py"))
print(count)
```

### แบบฝึกหัด

1. หาไฟล์ `.txt` ทุกไฟล์
2. นับจำนวนไฟล์ในโฟลเดอร์ย่อย

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 58 หลักการเขียนโค้ดให้อ่านง่าย

หัวข้อนี้ไม่มี syntax ใหม่

แต่สำคัญมากในชีวิตจริง

### หลักพื้นฐาน

1. ตั้งชื่อให้ชัด
2. ฟังก์ชันหนึ่งทำงานหลักอย่างเดียว
3. อย่าเขียนฟังก์ชันยาวเกินไป
4. ลดการซ้อน if ลึกเกินจำเป็น
5. แยกค่าคงที่ออกมาเป็นตัวแปรชื่อดี

### ตัวอย่างก่อนปรับปรุง

```python
def c(x, y, z):
    if z == True:
        return x * y * 0.9
    return x * y
```

### ตัวอย่างหลังปรับ

```python
DISCOUNT_RATE = 0.9


def calculate_total_price(price, quantity, has_discount):
    total = price * quantity

    if has_discount:
        return total * DISCOUNT_RATE

    return total
```

### แบบฝึกหัด

1. ปรับชื่อฟังก์ชันให้สื่อความหมายขึ้น
2. แตกฟังก์ชันที่ยาวเกินไป

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 59 หลักการแบ่งชั้นความรับผิดชอบ

โค้ดที่ดีไม่ใช่แค่รันได้

แต่เปลี่ยนง่ายด้วย

### ตัวอย่างปัญหา

ฟังก์ชันเดียวทำทุกอย่าง

- รับ input
- ตรวจสอบข้อมูล
- คำนวณ
- เขียนไฟล์

### แนวทางที่ดีกว่า

แยกเป็นฟังก์ชันย่อย

```python
def parse_score(text):
    return int(text)


def calculate_grade(score):
    if score >= 80:
        return "A"
    if score >= 70:
        return "B"
    if score >= 60:
        return "C"
    return "D"


def format_report(name, grade):
    return f"{name}: {grade}"
```

### ผลลัพธ์

1. test ง่ายขึ้น
2. debug ง่ายขึ้น
3. เปลี่ยนบางส่วนได้โดยไม่กระทบทั้งหมด

### แบบฝึกหัด

1. นำสคริปต์บทก่อน ๆ มาแยกเป็นฟังก์ชันย่อย

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 60 หลักการเขียน docstring และ comment

comment ไม่ใช่สิ่งที่ควรใส่ทุกบรรทัด

แต่ใช้เมื่อช่วยอธิบายเหตุผลสำคัญ

### docstring ตัวอย่าง

```python
def calculate_vat(amount, rate=0.07):
    """คำนวณ VAT จากยอดเงินและอัตราภาษี"""
    return amount * rate
```

### comment ที่พอดี

```python
def normalize_phone(phone):
    # ตัดช่องว่างและขีดออกเพื่อให้ตรวจสอบรูปแบบได้ง่าย
    return phone.replace("-", "").replace(" ", "")
```

### สิ่งที่ไม่ควรทำ

```python
value = 10  # กำหนดค่า 10 ให้ value
```

### แบบฝึกหัด

1. เพิ่ม docstring ให้ฟังก์ชัน 3 ตัว
2. ลบ comment ที่ไม่จำเป็นออก

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 61 Async เบื้องต้นเพื่อให้เห็นภาพ

หัวข้อนี้ไม่จำเป็นสำหรับมือใหม่วันแรก

แต่ควรรู้ว่ามีอยู่

### ตัวอย่าง

```python
import asyncio


async def say_after(delay, message):
    await asyncio.sleep(delay)
    print(message)


async def main():
    await say_after(1, "hello")
    await say_after(1, "world")


asyncio.run(main())
```

### ตัวอย่างทำงานพร้อมกัน

```python
import asyncio


async def task(name, delay):
    await asyncio.sleep(delay)
    print(name)


async def main():
    await asyncio.gather(
        task("A", 1),
        task("B", 1),
    )


asyncio.run(main())
```

### ควรรู้อะไรจากบทนี้

1. `async def` สร้าง coroutine
2. `await` ใช้รอ async operation
3. ใช้เมื่อมีงาน I/O จำนวนมาก

### แบบฝึกหัด

1. ปรับตัวอย่างให้มี 3 task
2. เปลี่ยน delay ให้ต่างกัน

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 62 การใช้ Decimal เมื่องานการเงินต้องแม่น

float ไม่เหมาะกับบางงานการเงิน

### ตัวอย่างปัญหา

```python
print(0.1 + 0.2)
```

### ใช้ Decimal

```python
from decimal import Decimal

result = Decimal("0.1") + Decimal("0.2")
print(result)
```

### แบบฝึกหัด

1. ทดลองเปรียบเทียบ `float` กับ `Decimal`
2. คำนวณราคารวมสินค้า 3 รายการ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 63 การสุ่มข้อมูลด้วย random

### สุ่มเลข

```python
import random

print(random.randint(1, 10))
```

### สุ่มเลือกจาก list

```python
import random

colors = ["red", "green", "blue"]
print(random.choice(colors))
```

### สลับลำดับ

```python
import random

cards = [1, 2, 3, 4, 5]
random.shuffle(cards)
print(cards)
```

### แบบฝึกหัด

1. สุ่มเลข 1 ถึง 100
2. สุ่มชื่อผู้ชนะจาก list

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 64 การคัดลอกข้อมูล shallow และ deep copy

หัวข้อนี้ช่วยป้องกัน bug แปลก ๆ

### shallow copy

```python
items = [1, 2, 3]
copied = items.copy()
copied.append(4)

print(items)
print(copied)
```

### กรณี list ซ้อนกัน

```python
import copy

matrix = [[1, 2], [3, 4]]
deep = copy.deepcopy(matrix)

deep[0][0] = 99

print(matrix)
print(deep)
```

### แบบฝึกหัด

1. ทดลอง copy list ธรรมดา
2. ทดลอง deep copy list ซ้อน

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 65 การใช้ collections ที่มีประโยชน์

### Counter

```python
from collections import Counter

letters = Counter("banana")
print(letters)
```

### defaultdict

```python
from collections import defaultdict

groups = defaultdict(list)
groups["fruit"].append("apple")
groups["fruit"].append("banana")
print(groups)
```

### namedtuple

```python
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
point = Point(10, 20)
print(point.x, point.y)
```

### แบบฝึกหัด

1. นับจำนวนตัวอักษรในคำ
2. จัดกลุ่มสินค้าเป็นหมวดหมู่

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 66 การใช้ functools เบื้องต้น

### `lru_cache`

```python
from functools import lru_cache


@lru_cache(maxsize=None)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(10))
```

### `partial`

```python
from functools import partial


def multiply(a, b):
    return a * b


double = partial(multiply, 2)
print(double(5))
```

### แบบฝึกหัด

1. ทดลองใช้ `partial`
2. เรียก `fibonacci` หลายครั้ง

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 67 การเขียนโปรแกรมเชิงไฟล์ config แบบง่าย

สมมติว่าคุณมีไฟล์ `settings.json`

```json
{
  "app_name": "Thai Python App",
  "debug": true,
  "port": 8000
}
```

### อ่าน config

```python
import json

with open("settings.json", "r", encoding="utf-8") as file:
    settings = json.load(file)

print(settings["app_name"])
print(settings["port"])
```

### ใช้ config ในโปรแกรม

```python
import json

with open("settings.json", "r", encoding="utf-8") as file:
    settings = json.load(file)

host = settings.get("host", "127.0.0.1")
port = settings.get("port", 8000)

print(f"run on {host}:{port}")
```

### แบบฝึกหัด

1. เพิ่ม key ใหม่ใน config
2. อ่านและใช้ค่า default

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 68 การออกแบบ CLI tool เล็ก ๆ

ลองรวมหลายอย่างเข้าด้วยกัน

เช่น

- อ่าน argument
- ตรวจสอบข้อมูล
- เขียนไฟล์

### ตัวอย่างโปรแกรมบันทึกงาน

```python
import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--task", required=True)
    args = parser.parse_args()

    file_path = Path("tasks.txt")
    with file_path.open("a", encoding="utf-8") as file:
        file.write(args.task + "\n")

    print("บันทึกแล้ว")


if __name__ == "__main__":
    main()
```

### รัน

```bash
python todo_cli.py --task "เรียน Python บทที่ 68"
```

### แบบฝึกหัด

1. เพิ่ม argument `--priority`
2. เขียนข้อมูลลงไฟล์ในรูปแบบ `priority:task`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 69 Mini Project 1 โปรแกรมจัดการ To-do

บทนี้จะพาคุณประกอบของจริงจากพื้นฐานที่เรียนมา

### ความสามารถที่ต้องมี

1. เพิ่มงาน
2. แสดงรายการงาน
3. บันทึกลงไฟล์
4. โหลดงานจากไฟล์

### เวอร์ชันง่ายในหน่วยความจำ

```python
tasks = []


def add_task(task):
    tasks.append(task)


def show_tasks():
    if not tasks:
        print("ยังไม่มีงาน")
        return

    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")


add_task("อ่านบท Python")
add_task("ทำแบบฝึกหัด")
show_tasks()
```

### เวอร์ชันบันทึกไฟล์

```python
from pathlib import Path

FILE_PATH = Path("tasks.txt")


def load_tasks():
    if not FILE_PATH.exists():
        return []
    return FILE_PATH.read_text(encoding="utf-8").splitlines()


def save_tasks(tasks):
    FILE_PATH.write_text("\n".join(tasks), encoding="utf-8")


def add_task(tasks, task):
    tasks.append(task)
    save_tasks(tasks)


tasks = load_tasks()
add_task(tasks, "ฝึกเขียนฟังก์ชัน")
print(tasks)
```

### ขั้นตอนพัฒนาที่แนะนำ

1. ทำเวอร์ชันใน list ก่อน
2. เพิ่มการบันทึกไฟล์
3. เพิ่มเมนู
4. เพิ่มการลบงาน
5. เพิ่มสถานะเสร็จแล้ว

### แบบฝึกหัด

1. เพิ่มฟังก์ชันลบงานตามหมายเลข
2. เพิ่มการเลือกเมนูด้วย `input()`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 70 Mini Project 2 โปรแกรมบันทึกรายรับรายจ่าย

นี่คือโปรเจกต์ที่ใช้ได้จริงในชีวิตประจำวัน

### เป้าหมาย

1. บันทึกรายการ
2. แยกประเภท `income` และ `expense`
3. คำนวณยอดคงเหลือ
4. เก็บข้อมูลเป็น JSON

### โครงสร้างข้อมูล

```python
records = [
    {"type": "income", "amount": 5000, "note": "เงินเดือน"},
    {"type": "expense", "amount": 150, "note": "กาแฟ"},
]
```

### ฟังก์ชันคำนวณยอดคงเหลือ

```python
def calculate_balance(records):
    balance = 0

    for record in records:
        if record["type"] == "income":
            balance += record["amount"]
        else:
            balance -= record["amount"]

    return balance
```

### ตัวอย่างใช้งาน

```python
records = [
    {"type": "income", "amount": 5000, "note": "เงินเดือน"},
    {"type": "expense", "amount": 150, "note": "กาแฟ"},
    {"type": "expense", "amount": 1200, "note": "ค่าเดินทาง"},
]

print(calculate_balance(records))
```

### บันทึกลง JSON

```python
import json

records = [
    {"type": "income", "amount": 5000, "note": "เงินเดือน"},
    {"type": "expense", "amount": 150, "note": "กาแฟ"},
]

with open("finance.json", "w", encoding="utf-8") as file:
    json.dump(records, file, ensure_ascii=False, indent=2)
```

### โหลดจาก JSON

```python
import json

with open("finance.json", "r", encoding="utf-8") as file:
    records = json.load(file)

print(records)
```

### ขั้นตอนต่อยอด

1. เพิ่มเมนูเพิ่มรายการ
2. เพิ่มสรุปตามประเภท
3. เพิ่มรายงานรายเดือน

### แบบฝึกหัด

1. เพิ่มการตรวจสอบว่า amount ต้องมากกว่า 0
2. เพิ่มฟังก์ชันแสดงรายจ่ายทั้งหมด

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 71 Mini Project 3 โปรแกรมวิเคราะห์คะแนนนักเรียน

โปรเจกต์นี้ใช้ list

dict

loop

function

file

และการ sort

### ข้อมูลตัวอย่าง

```python
students = [
    {"name": "Ann", "score": 90},
    {"name": "Boy", "score": 75},
    {"name": "Cat", "score": 82},
]
```

### ฟังก์ชันตัดเกรด

```python
def calculate_grade(score):
    if score >= 80:
        return "A"
    if score >= 70:
        return "B"
    if score >= 60:
        return "C"
    return "D"
```

### ฟังก์ชันสร้างรายงาน

```python
def build_report(students):
    report = []

    for student in students:
        report.append(
            {
                "name": student["name"],
                "score": student["score"],
                "grade": calculate_grade(student["score"]),
            }
        )

    return report
```

### ตัวอย่างใช้งาน

```python
report = build_report(students)

for row in report:
    print(row)
```

### หาค่าเฉลี่ย

```python
def average_score(students):
    return sum(student["score"] for student in students) / len(students)
```

### เรียงตามคะแนน

```python
sorted_students = sorted(students, key=lambda student: student["score"], reverse=True)
print(sorted_students)
```

### แบบฝึกหัด

1. เพิ่มการอ่านจาก CSV
2. เขียนรายงานออกเป็น JSON
3. หาคนได้คะแนนสูงสุด

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 72 ตัวอย่างการ refactor จาก script ยาวเป็นโค้ดที่ดีขึ้น

### เวอร์ชันแรกที่พอทำงานได้

```python
records = []

while True:
    name = input("ชื่อ: ")
    if name == "quit":
        break
    score = int(input("คะแนน: "))
    records.append({"name": name, "score": score})

for record in records:
    if record["score"] >= 80:
        grade = "A"
    elif record["score"] >= 70:
        grade = "B"
    elif record["score"] >= 60:
        grade = "C"
    else:
        grade = "D"
    print(record["name"], grade)
```

### ปัญหาของเวอร์ชันแรก

1. logic ปะปนกัน
2. test ยาก
3. reuse ยาก

### เวอร์ชัน refactor

```python
def calculate_grade(score):
    if score >= 80:
        return "A"
    if score >= 70:
        return "B"
    if score >= 60:
        return "C"
    return "D"


def collect_records():
    records = []

    while True:
        name = input("ชื่อ: ")
        if name == "quit":
            break
        score = int(input("คะแนน: "))
        records.append({"name": name, "score": score})

    return records


def print_report(records):
    for record in records:
        print(record["name"], calculate_grade(record["score"]))


def main():
    records = collect_records()
    print_report(records)


if __name__ == "__main__":
    main()
```

### แบบฝึกหัด

1. แยกการบันทึกไฟล์ออกเป็นอีกฟังก์ชัน
2. เขียน test ให้ `calculate_grade`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 73 แนวทาง debug อย่างเป็นระบบ

เมื่อโปรแกรมพัง

อย่าเดาอย่างเดียว

ให้ debug อย่างมีขั้นตอน

### ขั้นตอน debug ที่แนะนำ

1. อ่าน error message ให้ครบ
2. ดูบรรทัดที่พัง
3. ตรวจค่าตัวแปรก่อนบรรทัดนั้น
4. สร้าง input ที่ทำให้พังซ้ำได้
5. แก้ทีละสาเหตุ

### ตัวอย่าง

```python
age = int(input("age: "))
print(age + 10)
```

ถ้าผู้ใช้กรอก `abc`

จะเกิด `ValueError`

### วิธีแก้

```python
try:
    age = int(input("age: "))
    print(age + 10)
except ValueError:
    print("กรุณากรอกตัวเลข")
```

### ใช้ print debug อย่างมีเป้าหมาย

```python
items = ["1", "2", "x"]

for item in items:
    print("กำลังแปลง:", item)
    print(int(item))
```

### แบบฝึกหัด

1. สร้าง bug เอง 1 ตัวแล้วแก้
2. ฝึกอ่าน traceback

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 74 เรื่องที่มือใหม่พลาดบ่อย

### 1. ลืมแปลงชนิดข้อมูล

```python
age = input("age: ")
print(age + 10)
```

โค้ดนี้พังเพราะ `age` เป็น string

### 2. ใช้ `=` แทน `==`

```python
if age == 18:
    print("ok")
```

### 3. ลืม indent

```python
if True:
    print("ok")
```

### 4. ตั้งชื่อชนกับ built-in

```python
list = [1, 2, 3]
```

### 5. เปิดไฟล์โดยไม่กำหนด encoding เมื่อมีภาษาไทย

### 6. ไม่ใช้ virtual environment

### 7. ไม่อ่าน error message

### แบบฝึกหัด

1. ลองอธิบายว่าทำไมแต่ละข้อผิด
2. แก้ตัวอย่างให้ถูกต้อง

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 75 แผนการฝึก 30 วัน

ถ้าคุณอยากเก่งจริง

ต้องฝึกต่อเนื่อง

### สัปดาห์ที่ 1

1. วัน 1 ติดตั้งเครื่องมือ
2. วัน 2 ตัวแปรและชนิดข้อมูล
3. วัน 3 string และ input
4. วัน 4 list tuple set dict
5. วัน 5 if else
6. วัน 6 for while
7. วัน 7 ทำโจทย์รวม

### สัปดาห์ที่ 2

1. วัน 8 function
2. วัน 9 scope และ comprehension
3. วัน 10 file I/O
4. วัน 11 pathlib
5. วัน 12 try except
6. วัน 13 module และ project structure
7. วัน 14 mini project เล็ก

### สัปดาห์ที่ 3

1. วัน 15 OOP
2. วัน 16 dataclass
3. วัน 17 type hint
4. วัน 18 JSON CSV
5. วัน 19 logging
6. วัน 20 test
7. วัน 21 refactor ของเดิม

### สัปดาห์ที่ 4

1. วัน 22 automation
2. วัน 23 requests
3. วัน 24 CLI tool
4. วัน 25 config
5. วัน 26 async เบื้องต้น
6. วัน 27 mini project กลาง
7. วัน 28 mini project ใหญ่
8. วัน 29 debug และปรับปรุง
9. วัน 30 สรุปและเขียน README

### แบบฝึกหัด

1. ปรับแผนนี้ให้เข้ากับเวลาของคุณ
2. กำหนดโปรเจกต์เป้าหมาย 1 ชิ้น

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 76 โจทย์ฝึกหัดรวม

### โจทย์ 1

เขียนโปรแกรมรับชื่อ 5 คน

แล้วพิมพ์ชื่อทั้งหมดเรียงตามตัวอักษร

### โจทย์ 2

เขียนโปรแกรมรับคะแนนนักเรียนหลายคน

แล้วคำนวณค่าเฉลี่ย

### โจทย์ 3

อ่านไฟล์ข้อความ

นับจำนวนคำว่า `error`

### โจทย์ 4

สร้าง class `InventoryItem`

มีชื่อ ราคา จำนวนคงเหลือ

และ method คำนวณมูลค่ารวม

### โจทย์ 5

สร้าง CLI รับ `--name` และ `--email`

แล้วบันทึกลงไฟล์ CSV

### โจทย์ 6

อ่าน JSON สินค้า

แล้วเรียงตามราคาจากแพงไปถูก

### โจทย์ 7

เขียน test ให้ฟังก์ชันคิดส่วนลด

### โจทย์ 8

ทำโปรแกรม to-do ที่บันทึกลงไฟล์ได้

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 77 เฉลยแนวทางสำหรับบางโจทย์

### แนวทางโจทย์นับคำว่า error

```python
count = 0

with open("app.log", "r", encoding="utf-8") as file:
    for line in file:
        count += line.lower().count("error")

print(count)
```

### แนวทางโจทย์คำนวณค่าเฉลี่ย

```python
scores = [90, 80, 70, 100]
average = sum(scores) / len(scores)
print(average)
```

### แนวทางโจทย์เรียงสินค้า

```python
products = [
    {"name": "A", "price": 50},
    {"name": "B", "price": 10},
]

result = sorted(products, key=lambda item: item["price"], reverse=True)
print(result)
```

### คำแนะนำ

ลองทำเองก่อนเสมอ

เฉลยมีไว้ตรวจแนวคิด ไม่ใช่คัดลอกอย่างเดียว

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 78 แนวทางสร้าง portfolio จาก Python

เมื่อคุณเริ่มเข้าใจพื้นฐานแล้ว

สิ่งต่อไปคือการมีผลงาน

### โปรเจกต์ที่เหมาะกับ portfolio

1. To-do app แบบ CLI
2. Expense tracker
3. Student grade analyzer
4. File organizer
5. CSV report generator
6. API เล็กด้วย FastAPI
7. Web scraping แบบถูกกติกา

### สิ่งที่ควรมีในโปรเจกต์ portfolio

1. README ชัดเจน
2. วิธีติดตั้ง
3. วิธีรัน
4. ตัวอย่าง input output
5. test พื้นฐาน
6. โครงสร้างไฟล์เรียบร้อย

### แบบฝึกหัด

1. เลือกโปรเจกต์ 1 ชิ้น
2. เขียนขอบเขตงาน
3. แตกงานเป็น task ย่อย

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 79 Checklist ก่อนบอกว่าคุณ "ใช้ Python ได้"

คุณไม่ต้องรู้ทุกอย่าง

แต่ควรทำสิ่งต่อไปนี้ได้

- สร้างและใช้งาน virtual environment
- เขียน function ที่อ่านง่าย
- ใช้ list dict loop if ได้คล่อง
- อ่านเขียนไฟล์ได้
- จัดการ error เบื้องต้นได้
- แยกโค้ดเป็นหลายไฟล์ได้
- ติดตั้ง package ได้
- เขียน test ง่าย ๆ ได้
- ทำโปรเจกต์เล็กจบได้

### เช็กลิสต์แบบลงมือ

1. สร้างโปรเจกต์ใหม่จากศูนย์
2. ตั้ง `.venv`
3. เขียน README
4. เขียน main program
5. เพิ่ม tests
6. เพิ่ม config
7. รันจนใช้งานได้

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 80 สรุปสุดท้าย

ถ้าคุณอ่านมาถึงตรงนี้

คุณมีพื้นฐาน Python ที่แข็งแรงพอสำหรับก้าวต่อไปแล้ว

สิ่งสำคัญไม่ใช่การจำ syntax ทุกตัว

แต่คือ

1. รู้ว่าจะหาคำตอบอย่างไร
2. อ่าน error เป็น
3. แบ่งปัญหาใหญ่เป็นปัญหาเล็กได้
4. เขียนโค้ดให้คนอื่นอ่านเข้าใจได้
5. ทำโปรเจกต์จนจบจริง

### ขั้นต่อไปที่แนะนำ

1. เลือกสายที่สนใจ
2. ถ้าอยากทำเว็บ ให้ต่อยอด FastAPI หรือ Django
3. ถ้าอยากทำ data ให้ต่อยอด pandas และ visualization
4. ถ้าอยากทำ automation ให้ต่อยอด file processing และ scheduler
5. ถ้าอยากทำ backend ให้ฝึก API database auth testing deployment

### ข้อสรุปสำคัญ

- Python เรียนง่าย แต่เก่งจริงต้องฝึกสม่ำเสมอ
- พื้นฐานที่แน่นสำคัญกว่าการกระโดดไปหัวข้อยากเร็วเกินไป
- โค้ดที่อ่านง่ายและทดสอบได้คือทักษะระยะยาว

### แบบฝึกหัดปิดท้าย

1. ทำ mini project หนึ่งชิ้นให้เสร็จ
2. เขียน README ภาษาไทยหรืออังกฤษให้ครบ
3. เพิ่ม test อย่างน้อย 3 กรณี
4. ให้เพื่อนลองใช้งาน
5. ปรับปรุงจาก feedback

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก A ตัวอย่างไฟล์ `.gitignore`

```gitignore
.venv/
__pycache__/
*.pyc
.pytest_cache/
dist/
build/
```

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก B ตัวอย่าง `pyproject.toml` แบบง่าย

```toml
[project]
name = "thai-python-2026"
version = "0.1.0"
description = "Python tutorial project"
readme = "README.md"
requires-python = ">=3.11"
dependencies = []
```

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก C ตัวอย่าง README แบบสั้น

```md
# My Python Project

## วิธีติดตั้ง

1. สร้าง virtual environment
2. เปิดใช้งาน
3. ติดตั้ง dependency

## วิธีรัน

python main.py
```

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก D ตัวอย่างโค้ดรวมหลายเรื่อง

ตัวอย่างนี้รวม

- function
- file
- json
- error handling
- main entrypoint

```python
import json
from pathlib import Path

FILE_PATH = Path("users.json")


def load_users():
    if not FILE_PATH.exists():
        return []

    with FILE_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_users(users):
    with FILE_PATH.open("w", encoding="utf-8") as file:
        json.dump(users, file, ensure_ascii=False, indent=2)


def add_user(users, name, age):
    if age < 0:
        raise ValueError("age ต้องไม่ติดลบ")

    users.append({"name": name, "age": age})


def main():
    users = load_users()

    try:
        name = input("ชื่อ: ")
        age = int(input("อายุ: "))
        add_user(users, name, age)
        save_users(users)
        print("บันทึกแล้ว")
    except ValueError as error:
        print("ข้อมูลไม่ถูกต้อง:", error)


if __name__ == "__main__":
    main()
```

### สิ่งที่ควรสังเกต

1. path ถูกแยกเป็นค่าคงที่
2. ฟังก์ชันแต่ละตัวมีหน้าที่เดียว
3. มี validation
4. มี try except ในจุดรับ input

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก E คำศัพท์สำคัญ

### variable

ตัวแปรที่ใช้เก็บข้อมูล

### function

ชุดคำสั่งที่เรียกใช้ซ้ำได้

### module

ไฟล์ Python ที่เก็บโค้ด

### package

กลุ่มของโมดูล

### object

ค่าที่สร้างจาก class

### exception

ข้อผิดพลาดที่เกิดระหว่างรันโปรแกรม

### argument

ค่าที่ส่งเข้าไปตอนเรียกฟังก์ชัน

### return value

ค่าที่ฟังก์ชันส่งกลับ

### dependency

package หรือสิ่งที่โปรเจกต์ต้องใช้

### virtual environment

สภาพแวดล้อมแยกสำหรับ dependency ของโปรเจกต์

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก F แบบฝึกหัดเสริมอีกชุด

1. เขียนโปรแกรมแปลงอุณหภูมิ C เป็น F
2. เขียนโปรแกรมนับจำนวนสระในคำ
3. เขียนโปรแกรมเช็ก palindrome
4. เขียนโปรแกรมอ่านไฟล์แล้วนับจำนวนบรรทัด
5. เขียนโปรแกรมรวมคะแนนจาก CSV
6. เขียนคลาสสินค้าและคลังสินค้า
7. เขียน test ให้คลาสคลังสินค้า
8. เขียน script เปลี่ยนชื่อไฟล์ทั้งหมดในโฟลเดอร์
9. เขียน API route ส่งคืนข้อมูลสินค้า
10. เขียน README สำหรับทุกโปรเจกต์ที่ทำ

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก G แนวคิดการเรียนต่อหลังจบเอกสารนี้

### สาย backend

1. HTTP
2. REST API
3. authentication
4. database
5. deployment

### สาย data

1. pandas
2. numpy
3. matplotlib
4. notebook workflow
5. data cleaning

### สาย automation

1. file processing
2. scheduled jobs
3. browser automation
4. API integration

### สาย testing

1. unit test
2. integration test
3. test fixtures
4. mocking

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก H สรุปแนวคิดสำคัญแบบสั้นมาก

### เขียนง่าย

เริ่มจากโค้ดที่ตรงไปตรงมา

### แก้ทีละส่วน

อย่าพยายามฉลาดเกินจำเป็นตั้งแต่แรก

### ใช้เครื่องมือพื้นฐานให้คล่อง

terminal

editor

venv

pip

test

### พัฒนาแบบรอบสั้น

เขียน

รัน

ดูผล

แก้

ทำซ้ำ

### อ่านโค้ดตัวเองย้อนหลัง

ถ้าอีก 7 วันคุณอ่านไม่รู้เรื่อง

ให้ refactor

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก I ตัวอย่างแบบฝึกหัดพร้อมคำตอบเพิ่ม

### โจทย์

เขียนฟังก์ชันนับคำในประโยค

### เฉลย

```python
def count_words(sentence):
    words = sentence.split()
    return len(words)


print(count_words("ฉัน กำลัง เรียน Python"))
```

### โจทย์

เขียนฟังก์ชันหาผลรวมเลขคู่ใน list

### เฉลย

```python
def sum_even_numbers(numbers):
    return sum(number for number in numbers if number % 2 == 0)


print(sum_even_numbers([1, 2, 3, 4, 5, 6]))
```

### โจทย์

เขียนฟังก์ชันคืนชื่อสินค้าที่ราคาเกิน 100

### เฉลย

```python
def expensive_products(products):
    return [product["name"] for product in products if product["price"] > 100]


items = [
    {"name": "Pen", "price": 10},
    {"name": "Book", "price": 120},
    {"name": "Bag", "price": 800},
]

print(expensive_products(items))
```

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก J ตารางทบทวนหัวข้อ

| หัวข้อ | สิ่งที่ต้องทำได้ |
| --- | --- |
| Variables | สร้างและเปลี่ยนค่า |
| String | ต่อข้อความ ใช้ f-string |
| List | เพิ่ม ลบ วนลูป |
| Dict | อ่าน key-value |
| If | เขียนเงื่อนไขได้ |
| Loop | ใช้ for และ while ได้ |
| Function | รับค่า คืนค่า แยกงาน |
| File | อ่านเขียนข้อความได้ |
| JSON | dump และ load ได้ |
| Error | ใช้ try except ได้ |
| OOP | สร้าง class พื้นฐานได้ |
| venv | สร้างและเปิดใช้งานได้ |
| pip | ติดตั้ง package ได้ |
| Test | เขียน test พื้นฐานได้ |
| Project | จัดโครงสร้างได้ |

---

[กลับไปสารบัญ](#สารบัญ)

จบเอกสาร

ให้กลับไปลงมือทำ

เพราะ Python เก่งขึ้นจากการพิมพ์จริง

ไม่ใช่แค่อ่านจบ
