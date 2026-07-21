import pystray
from PIL import Image, ImageDraw
from hdate import HDate
from datetime import date

# יצירת אייקון פשוט למגש המערכת (ריבוע כחול עם האות ת')
def create_image():
    image = Image.new('RGB', (64, 64), color=(30, 144, 255))
    dc = ImageDraw.Draw(image)
    dc.text((16, 16), "ת", fill=(255, 255, 255))
    return image

# קבלת התאריך העברי של היום
def get_hebrew_date_str():
    today = date.today()
    h = HDate(today)
    return str(h) # מחזיר את המחרוזת של התאריך העברי

# יצירת התפריט והאייקון
def setup_tray():
    hebrew_date_text = get_hebrew_date_str()
    
    # יצירת האייקון עם טקסט ריחוף (Tooltip) שמציג את התאריך העברי
    icon = pystray.Icon(
        "HebrewTray",
        create_image(),
        title=f"תאריך עברי: {hebrew_date_text}",
        menu=pystray.Menu(
            pystray.MenuItem(f"היום: {hebrew_date_text}", lambda: None, enabled=False),
            pystray.MenuItem("יציאה", lambda icon, item: icon.stop())
        )
    )
    icon.run()

if __name__ == "__main__":
    setup_tray()