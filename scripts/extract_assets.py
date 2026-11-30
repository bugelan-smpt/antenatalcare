import os
import shutil
import zipfile
import json
import xml.etree.ElementTree as ET
from PIL import Image

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOOC_DIR = os.path.join(BASE_DIR, "MOOC")
STATIC_SLIDES_DIR = os.path.join(BASE_DIR, "static", "slides")
STATIC_VIDEOS_DIR = os.path.join(BASE_DIR, "static", "videos")
DATA_DIR = os.path.join(BASE_DIR, "src", "lib", "data")

os.makedirs(STATIC_SLIDES_DIR, exist_ok=True)
os.makedirs(STATIC_VIDEOS_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)

# Copy evaluasi/soal_kuis.json
src_soal = os.path.join(MOOC_DIR, "evaluasi", "soal_kuis.json")
dst_soal = os.path.join(DATA_DIR, "soal_kuis.json")
if os.path.exists(src_soal):
    shutil.copyfile(src_soal, dst_soal)
    print("Copied soal_kuis.json successfully.")

# Map and copy videos
video_mapping = {
    1: "Create_a_second_educational (1).mp4",
    2: "Create_an_second_soft_educat.mp4",
    3: "Create_an_second_cinematic_e.mp4",
    4: "Create_a_second_educational (2).mp4",
    5: "Create_an_second_cinematic_p.mp4",
    6: "Create_an_second_calm_closin.mp4",
    7: "Create_an_second_soft_educat.mp4",
    8: "Create_an_second_calm_closin.mp4"
}

for mod_id, vid_name in video_mapping.items():
    src_v = os.path.join(MOOC_DIR, "video", vid_name)
    dst_v = os.path.join(STATIC_VIDEOS_DIR, f"video-{mod_id}.mp4")
    if os.path.exists(src_v):
        shutil.copyfile(src_v, dst_v)
        print(f"Copied video for module {mod_id}: {vid_name} -> video-{mod_id}.mp4")

# Module definitions
MODULES_DEF = [
    {
        "id": 1,
        "title": "Konsep Dasar Kehamilan",
        "description": "Memahami proses awal pembuahan, fase trimester kehamilan, dan adaptasi biologis tubuh ibu sejak dini.",
        "icon": "Baby",
        "color": "pink",
        "badgeBg": "#FDF2F4",
        "badgeBorder": "#FCE7F3",
        "badgeColor": "#E95585",
        "files": [
            {"title": "Langkah Awal Kehamilan", "file": "modul 1/materi 1 Langkah_Awal_Kehamilan.pptx"},
            {"title": "Trimester dalam Kehamilan", "file": "modul 1/materi 2 trimester dalam kehamilan.pptx"},
            {"title": "Perubahan Ibu Hamil", "file": "modul 1/materi 3 perubahan ibu hamil.pptx"}
        ]
    },
    {
        "id": 2,
        "title": "Nutrisi dan Gaya Hidup Sehat pada Ibu Hamil",
        "description": "Panduan asupan gizi makro & mikro esensial, pantangan makanan, dan aktivitas fisik aman selama kehamilan.",
        "icon": "Apple",
        "color": "purple",
        "badgeBg": "#F5F3FF",
        "badgeBorder": "#EDE9FE",
        "badgeColor": "#7C6CB5",
        "files": [
            {"title": "Kebutuhan Nutrisi Ibu Hamil", "file": "modul 2/materi 1 modul 2 nutrisi.pptx"},
            {"title": "Pola Hidup Sehat & Kebugaran", "file": "modul 2/materi 2 modul 2.pptx"}
        ]
    },
    {
        "id": 3,
        "title": "Perubahan Fisik dan Psikologis Kehamilan",
        "description": "Mengenali dinamika hormonal, fluktuasi emosi, serta strategi menjaga kesehatan mental Bunda.",
        "icon": "HeartHandshake",
        "color": "teal",
        "badgeBg": "#F0FDF4",
        "badgeBorder": "#DCFCE7",
        "badgeColor": "#00A389",
        "files": [
            {"title": "Perubahan Fisik dan Psikologis", "file": "modul 3/modul 3.pptx"}
        ]
    },
    {
        "id": 4,
        "title": "Tanda Bahaya Kehamilan",
        "description": "Kewaspadaan tanda bahaya seperti perdarahan, preeklamsia, dan indikasi segera ke fasilitas kesehatan.",
        "icon": "ShieldAlert",
        "color": "amber",
        "badgeBg": "#FFFBEB",
        "badgeBorder": "#FEF3C7",
        "badgeColor": "#F59E0B",
        "files": [
            {"title": "Deteksi Dini Tanda Bahaya Kehamilan", "file": "modul 4/modul 4 tanda bahaya.pptx"}
        ]
    },
    {
        "id": 5,
        "title": "Pemeriksaan Antenatal Care (ANC)",
        "description": "Pentingnya standar pemeriksaan ANC terpadu (minimal 6 kali) untuk memantau tumbuh kembang janin.",
        "icon": "Stethoscope",
        "color": "blue",
        "badgeBg": "#EFF6FF",
        "badgeBorder": "#DBEAFE",
        "badgeColor": "#193963",
        "files": [
            {"title": "Pemeriksaan Antenatal Care Rutin", "file": "modul 5/modul 5.pptx"}
        ]
    },
    {
        "id": 6,
        "title": "Persiapan Persalinan (Birth Plan)",
        "description": "Menyusun rencana persalinan matang, pendamping persalinan, transportasi siaga, dan donor darah.",
        "icon": "CalendarCheck",
        "color": "pink",
        "badgeBg": "#FDF2F4",
        "badgeBorder": "#FCE7F3",
        "badgeColor": "#E95585",
        "files": [
            {"title": "Perencanaan Persalinan Aman", "file": "modul 6/modul 6.pptx"}
        ]
    },
    {
        "id": 7,
        "title": "Masa Nifas dan Menyusui",
        "description": "Perawatan luka perineum/caesar, kebersihan diri masa nifas, inisiasi menyusu dini, dan manajemen ASI.",
        "icon": "Smile",
        "color": "purple",
        "badgeBg": "#F5F3FF",
        "badgeBorder": "#EDE9FE",
        "badgeColor": "#7C6CB5",
        "files": [
            {"title": "Perawatan Masa Nifas & Menyusui", "file": "modul 7/modul 7.pptx"}
        ]
    },
    {
        "id": 8,
        "title": "Perawatan Bayi Baru Lahir",
        "description": "Perawatan tali pusat, memandikan bayi, mengenali pola tidur, jadwal imunisasi, dan tanda bahaya bayi baru lahir.",
        "icon": "Sparkles",
        "color": "teal",
        "badgeBg": "#F0FDF4",
        "badgeBorder": "#DCFCE7",
        "badgeColor": "#00A389",
        "files": [
            {"title": "Perawatan Esensial Bayi Baru Lahir", "file": "modul 8/modul 8.pptx"}
        ]
    }
]

def extract_pptx_slides(pptx_path, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    z = zipfile.ZipFile(pptx_path)
    
    # Get rels
    rels_files = [x for x in z.namelist() if x.startswith('ppt/slides/_rels/slide') and x.endswith('.xml.rels')]
    def get_num(s):
        base = os.path.basename(s).replace('slide', '').replace('.xml.rels', '')
        return int(base) if base.isdigit() else 999
    rels_files.sort(key=get_num)
    
    slides_out = []
    for idx, r in enumerate(rels_files, start=1):
        tree = ET.fromstring(z.read(r))
        target_imgs = [elem.attrib.get('Target') for elem in tree if 'media/image' in elem.attrib.get('Target', '')]
        if target_imgs:
            img_rel = target_imgs[0]
            # normalize ppt/media/imageX.png
            img_zip_path = 'ppt/' + img_rel.replace('../', '')
            if img_zip_path in z.namelist():
                # Read image
                img_data = z.read(img_zip_path)
                # Save as webp for fast loading
                webp_name = f"slide-{idx:02d}.webp"
                webp_path = os.path.join(out_dir, webp_name)
                
                # Also save original png as fallback
                png_name = f"slide-{idx:02d}.png"
                png_path = os.path.join(out_dir, png_name)
                with open(png_path, "wb") as f_out:
                    f_out.write(img_data)
                
                try:
                    img = Image.open(png_path)
                    img.save(webp_path, "WEBP", quality=85)
                except Exception as e:
                    print(f"Error converting to webp: {e}")
                    webp_name = png_name
                
                slides_out.append(webp_name)
    return slides_out

modules_manifest = []

for mod in MODULES_DEF:
    mod_id = mod["id"]
    print(f"\nProcessing Modul {mod_id}: {mod['title']}...")
    mod_dir = os.path.join(STATIC_SLIDES_DIR, f"modul-{mod_id}")
    os.makedirs(mod_dir, exist_ok=True)
    
    parts_data = []
    total_slides = 0
    
    for p_idx, f_info in enumerate(mod["files"], start=1):
        pptx_rel = f_info["file"]
        pptx_abs = os.path.join(MOOC_DIR, "modul", pptx_rel)
        part_dir = os.path.join(mod_dir, f"part-{p_idx}")
        
        if os.path.exists(pptx_abs):
            slide_names = extract_pptx_slides(pptx_abs, part_dir)
            slide_urls = [f"/slides/modul-{mod_id}/part-{p_idx}/{s}" for s in slide_names]
            total_slides += len(slide_urls)
            parts_data.append({
                "partNumber": p_idx,
                "title": f_info["title"],
                "slideCount": len(slide_urls),
                "slides": slide_urls
            })
            print(f"  Part {p_idx} ({f_info['title']}): {len(slide_urls)} slides extracted.")
        else:
            print(f"  WARNING: File not found {pptx_abs}")
            
    modules_manifest.append({
        "id": mod_id,
        "title": mod["title"],
        "description": mod["description"],
        "icon": mod["icon"],
        "color": mod["color"],
        "badgeBg": mod["badgeBg"],
        "badgeBorder": mod["badgeBorder"],
        "badgeColor": mod["badgeColor"],
        "videoUrl": f"/videos/video-{mod_id}.mp4",
        "totalSlideCount": total_slides,
        "parts": parts_data
    })

manifest_path = os.path.join(DATA_DIR, "modules.json")
with open(manifest_path, "w", encoding="utf-8") as f:
    json.dump(modules_manifest, f, indent=2, ensure_ascii=False)

print(f"\nCompleted! Generated manifest with {len(modules_manifest)} modules at {manifest_path}")
