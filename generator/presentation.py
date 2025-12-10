from pptx import Presentation
from generator.sentral import process_excel_files
from io import BytesIO

def get_photo(first: str, last: str, photos: list):
    for file in photos:
        if file.filename.split('/')[-1].startswith(f"{last}, {first}"):
            return file.stream

def generate(template_fp: str, calendar_year: int, activities: BytesIO, awards: BytesIO, old_photos: list, new_photos: list) -> BytesIO:
    template = Presentation(template_fp)

    students = sorted(
        process_excel_files(activities, awards), key=lambda x: x["last"]
    )

    for student in students:
        photo_slide = template.slides.add_slide(template.slide_layouts.get_by_name("Student Photos"))
        title, photo_left, photo_right, year = photo_slide.placeholders
        first, last = student["first"], student["last"]

        title.text = f"{first} {last}"
        year.text = str(calendar_year)
        
        try:
            photo_left.insert_picture(get_photo(first, last, old_photos))
        except Exception as e:
            print(e)

        try:
            photo_right.insert_picture(get_photo(first, last, new_photos))
        except Exception:
            pass

        points = student["awards"] + student["activities"]
        for i in range(0, len(points), 8):
            slide = template.slides.add_slide(template.slide_layouts.get_by_name("Student Info"))
            title, info, year = slide.placeholders
            title.text = f"{first} {last}"
            year.text = str(calendar_year)
            info.text = '\n'.join(points[i:i+8])

    output = BytesIO()
    template.save(output)

    return output