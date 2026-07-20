import time
import threading
from PIL import Image, ImageDraw
import pystray
from pyluach import dates

def get_hebrew_date_string():
    """מחשב ומחזיר את התאריך העברי הנוכחי כטקסט"""
    today = dates.HebrewDate.today()
    return today.hebrew_date_string()

def create_image():
    """מייצר תמונת אייקון פשוטה (ריבוע כחול עם סימן עננים/לוח)"""
    # את יכולה להחליף את זה בטעינת קובץ תמונה אמיתי (.ico או .png) באמצעות Image.open()
    image = Image.new('RGB', (64, 64), color='#3498db')
    dc = ImageDraw.Draw(image)
    # ציור ריבוע לבן קטן בפנים כסמל ללוח שנה
    dc.rectangle([16, 16, 48, 48], fill='white')
    return image

def on_quit(icon, item):
    """פונקציה לסגירת התוכנה מהתפריט"""
    icon.stop()

def update_loop(icon):
    """לולאה הרצה ברקע ומעדכנת את הטקסט בכל שעה"""
    while icon.visible:
        current_date = get_hebrew_date_string()
        # עדכון הטקסט שיופיע כאשר מרחפים עם העכבר מעל האייקון
        icon.title = f"תאריך עברי: {current_date}"
        time.sleep(3600) # בדיקה מחדש בכל שעה

def main():
    # יצירת תפריט לחיצה ימנית
    menu = pystray.Menu(
        pystray.MenuItem('יציאה', on_quit)
    )
    
    # הגדרת האייקון
    initial_date = get_hebrew_date_string()
    icon = pystray.Icon(
        "hebrew_date", 
        create_image(), 
        title=f"תאריך עברי: {initial_date}", 
        menu=menu
    )
    
    # הרצת לולאת העדכון ב-Thread נפרד כדי שלא תתקע את האייקון
    threading.Thread(target=update_loop, args=(icon,), daemon=True).start()
    
    # הפעלת האייקון במגש המערכת
    icon.run()

if __name__ == "__main__":
    main()