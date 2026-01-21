import os
from flask import Flask

app = Flask(__name__, static_folder='BACKGROUND')

categories = [
    {"name": "العطور", "img": "/BACKGROUND/perfume_bg.jpg", "desc": "عالم من الروائح الساحرة"},
    {"name": "المجوهرات والإكسسوارات", "img": "/BACKGROUND/jewelry_bg.jpg", "desc": "تألقي بلمسة ملكية"},
    {"name": "العناية الشخصية والمكياج", "img": "/BACKGROUND/care_bg.jpg", "desc": "اهتمام يستحقه جمالك"},
    {"name": "الملابس والهدايا", "img": "/BACKGROUND/clothes_bg.jpg", "desc": "أحدث صيحات الموضة"}
]

@app.route('/')
def home():
    sections_html = ""
    for cat in categories:
        sections_html += f'''
        <div style="position: relative; margin: 9px auto; max-width: 750px; height: 180px; border-radius: 40px; overflow: hidden; box-shadow: 0 4px 12px rgba(0,0,0,0.08); border: 1px solid #000000;">
            <img src="{cat['img']}" style="width: 100%; height: 100%; object-fit: cover; filter: brightness(0.70);">
            <div style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; display: flex; flex-direction: column; justify-content: center; align-items: center; background: rgba(255, 255, 255, 0.2);">
                <h2 style="color: #000000; font-size: 28px; margin: 0; text-shadow: 1px 1px 2px rgba(255,255,255,0.8);">قسم {cat['name']}</h2>
                <p style="color: #0B3C5D; font-size: 20px; margin: 5px 0 15px 0;">{cat['desc']}</p>
                <a href="/category/{cat['name']}" style="background: #5d4037; color: white; text-decoration: none; padding: 8px 25px; border-radius: 20px; font-weight: bold; font-size: 14px; transition: 0.3s; display: inline-block;">
                    عرض المزيد من المنتجات ←
                </a>
            </div>
        </div>
        '''
    return f'''
    <html>
        <head><title>Rody Brand</title></head>
        <body style="background-color: #f5eee6; margin: 0; font-family: 'Segoe UI', sans-serif; direction: rtl;">
            <header style="background: white; padding: 25px; text-align: center; border-bottom: 2px solid #d4c4b5;">
                <h1 style="color: #5d4037; margin: 0; letter-spacing: 2px; font-size: 32px;">RODY BRAND</h1>
                <p style="color: #a1887f; font-size: 14px; margin-top: 5px;">جمالك يكتمل مع رودي براند</p>
            </header>
            <div style="padding: 20px 10px;">{sections_html}</div>
            <footer style="background: #5d4037; color: white; padding: 40px 5%; margin-top: 50px;">
                <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 15px;">
                    <div style="flex: 1; text-align: right;"><a href="https://chat.whatsapp.com/B5NH3W6A1ZiINUVnZ6AojN" style="background: #25D366; color: white; text-decoration: none; padding: 12px 20px; border-radius: 25px; font-size: 14px; font-weight: bold; display: inline-block;">انضم لجروب الواتساب 💬</a></div>
                    <div style="flex: 1; text-align: center;"><p style="margin: 0; font-size: 18px; font-weight: bold;">تواصل معنا</p><p style="margin: 5px 0;"><a href="tel:+201220401559" style="color: white; text-decoration: none;">1559 2040 12 20+ 📞</a></p></div>
                    <div style="flex: 1; text-align: left;"><p style="margin: 0; font-size: 14px; font-weight: bold; color: #d4c4b5;">🚚 التوصيل داخل إسكندرية ورشيد فقط</p></div>
                </div>
            </footer>
        </body>
    </html>
    '''

@app.route('/category/<category_name>')
def category_page(category_name):
    folder_map = {
        "العطور": "perfumes",
        "المجوهرات والإكسسوارات": "jewelry",
        "العناية الشخصية والمكياج": "care",
        "الملابس والهدايا": "clothes"
    }
    
    folder_name = folder_map.get(category_name, "")
    
    # التعديل الجوهري هنا: بنستخدم os.path.join مع اسم الفولدر بتاع الـ static
    # عشان يروح لـ c:\Users\yousef\Desktop\Rody Brand\BACKGROUND\perfumes
    current_dir = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join(current_dir, 'BACKGROUND', folder_name)
    
    product_cards = ""
    
    if os.path.exists(full_path):
        images = [f for f in os.listdir(full_path) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        for img_file in images:
            # هنا بنعمل رابط الصورة للمتصفح
            img_url = f"/BACKGROUND/{folder_name}/{img_file}"
            product_cards += f'''
            <div style="background: white; border-radius: 20px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); padding: 15px; text-align: center; border: 1px solid #d4c4b5;">
                <img src="{img_url}" style="width: 100%; height: 250px; object-fit: cover; border-radius: 15px;">
                <h3 style="color: #5d4037; margin: 15px 0 5px 0;">{category_name}</h3>
                <a href="https://wa.me/201220401559?text=طلب منتج من قسم {category_name}" style="background: #25D366; color: white; text-decoration: none; padding: 10px 20px; border-radius: 15px; font-size: 14px; display: inline-block;">طلب واتساب 💬</a>
            </div>
            '''
    
    return f'''
    <body style="background-color: #f5eee6; direction: rtl; font-family: 'Segoe UI', sans-serif; margin: 0; padding: 20px;">
        <div style="text-align: center; margin-bottom: 40px;">
            <h1 style="color: #5d4037; font-size: 35px;">قسم {category_name}</h1>
            <a href="/" style="color: #a1887f; text-decoration: none; font-weight: bold;">← العودة للرئيسية</a>
        </div>
        <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 25px; max-width: 1100px; margin: 0 auto;">
            {product_cards if product_cards else '<h2>لا توجد صور حالياً في المجلد! تأكد من وجود الصور داخل BACKGROUND/' + folder_name + '</h2>'}
        </div>
    </body>
    '''

if __name__ == '__main__':
    app.run(debug=True)
