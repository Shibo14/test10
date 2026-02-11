import subprocess
import os
import sys
import time


def download_with_ytdlp(profile_url):
    """yt-dlp orqali Instagram profilini yuklab olish"""

    download_folder = "downloads"
    if not os.path.exists(download_folder):
        os.makedirs(download_folder)

    print("=" * 70)
    print("📱 yt-dlp orqali Instagram Yuklab Olish")
    print("=" * 70)
    print(f"🔗 Profil: {profile_url}")
    print(f"📂 Papka: {download_folder}")
    print("=" * 70)

    # Username ajratish
    username = profile_url.rstrip('/').split('/')[-1].split('?')[0]
    print(f"👤 Username: {username}\n")

    try:
        # yt-dlp buyrugi
        command = [
            'yt-dlp',
            '--no-warnings',
            '-o', os.path.join(download_folder, '%(title)s.%(ext)s'),
            '--socket-timeout', '30',
            profile_url
        ]

        print("⏳ Profil yuklab olinmoqda (vaqt olishi mumkin)...\n")

        # Buyruqni ishga tushirish
        result = subprocess.run(command, capture_output=False, text=True, timeout=300)

        if result.returncode == 0:
            # Papkadagi fayllarni sanash
            files = []
            for root, dirs, filenames in os.walk(download_folder):
                files.extend(filenames)

            print("\n" + "=" * 70)
            print("✨ TAYYOR!")
            print(f"✅ {len(files)} ta fayl saqlandi")
            print(f"📂 Papka: {os.path.abspath(download_folder)}")
            print("=" * 70)

            # Fayllarni ko'rsatish
            if files:
                print(f"\n📋 Saqlangan fayllar:")
                for file in sorted(files)[-20:]:
                    filepath = os.path.join(download_folder, file)
                    if os.path.isfile(filepath):
                        size = os.path.getsize(filepath) / (1024 * 1024)
                        print(f"  • {file} ({size:.2f} MB)")
                if len(files) > 20:
                    print(f"  ... va yana {len(files) - 20} ta fayl")
        else:
            print("\n❌ Xato yuz berdi")
            print("💡 Maslahat: VPN orqali urinib ko'ring")

    except FileNotFoundError:
        print("❌ Xato: yt-dlp o'rnatilmagan!")
        print("\n🔧 O'rnatish buyrugi:")
        print("   pip install yt-dlp")
        print("\nKeyin qayta urinib ko'ring!")
        sys.exit(1)
    except subprocess.TimeoutExpired:
        print("❌ Timeout - profileda ko'p postlar bo'lishi mumkin")
    except Exception as e:
        print(f"❌ Xato: {e}")
        sys.exit(1)


def download_with_instaloader_updated(profile_url):
    """gallery-dl orqali Instagram profilini yuklab olish"""

    download_folder = "downloads"
    if not os.path.exists(download_folder):
        os.makedirs(download_folder)

    print("=" * 70)
    print("📱 gallery-dl orqali Instagram Yuklab Olish")
    print("=" * 70)
    print(f"🔗 Profil: {profile_url}")
    print(f"📂 Papka: {download_folder}")
    print("=" * 70)

    # Username ajratish
    username = profile_url.rstrip('/').split('/')[-1].split('?')[0]
    print(f"👤 Username: {username}\n")

    try:
        # gallery-dl buyrugi
        command = [
            'gallery-dl',
            '-D', download_folder,
            profile_url
        ]

        print("⏳ Profil yuklab olinmoqda (vaqt olishi mumkin)...\n")

        # Buyruqni ishga tushirish
        result = subprocess.run(command, capture_output=False, text=True, timeout=300)

        if result.returncode == 0:
            # Papkadagi fayllarni sanash
            files = []
            for root, dirs, filenames in os.walk(download_folder):
                files.extend(filenames)

            print("\n" + "=" * 70)
            print("✨ TAYYOR!")
            print(f"✅ {len(files)} ta fayl saqlandi")
            print(f"📂 Papka: {os.path.abspath(download_folder)}")
            print("=" * 70)

            # Fayllarni ko'rsatish
            if files:
                print(f"\n📋 Saqlangan fayllar:")
                for file in sorted(files)[-20:]:
                    filepath = os.path.join(download_folder, file)
                    if os.path.isfile(filepath):
                        size = os.path.getsize(filepath) / (1024 * 1024)
                        print(f"  • {file} ({size:.2f} MB)")
                if len(files) > 20:
                    print(f"  ... va yana {len(files) - 20} ta fayl")
        else:
            print("\n⚠️  gallery-dl ishlamadi")
            return False

    except FileNotFoundError:
        print("❌ Xato: gallery-dl o'rnatilmagan!")
        return False
    except subprocess.TimeoutExpired:
        print("❌ Timeout")
        return False
    except Exception as e:
        print(f"❌ Xato: {e}")
        return False

    return True


def main():
    print("\n")
    print("=" * 70)
    print("🔧 YUKLAB OLISH USULINI TANLANG")
    print("=" * 70)
    print("1. yt-dlp bilan (eng yaxshi)")
    print("2. gallery-dl bilan")
    print("3. Tor bilan (Tor Browser kerak)")

    choice = input("\nTanlang (1/2/3): ").strip()

    print("\n" + "=" * 70)

    # Profil linkini olish
    profile_input = input(
        "\nInstagram profil linkini kiriting:\n(Masalan: https://www.instagram.com/_mamurakhan94/)\n\nLink: ").strip()

    if not profile_input:
        print("❌ Link kiritilmadi!")
        return

    # Link to'g'rilash
    if not profile_input.startswith('http'):
        profile_input = f"https://www.instagram.com/{profile_input}/"

    if not profile_input.endswith('/'):
        profile_input += '/'

    # UTM parametrlarni o'chirish
    profile_input = profile_input.split('?')[0]

    print(f"\n🔗 Link: {profile_input}")

    # Yuklab olish
    if choice == "1":
        download_with_ytdlp(profile_input)
    elif choice == "2":
        if not download_with_instaloader_updated(profile_input):
            print("\n💡 Maslahat: yt-dlp o'rnating:")
            print("   pip install yt-dlp")
    elif choice == "3":
        print("\n🔌 Tor ishlatish uchun:")
        print("1. Tor Browser o'rnating: https://www.torproject.org/download/")
        print("2. Tor Browser-ni ishga tushiring")
        print("3. Keyin bu dasturni qayta ishga tushiring")
    else:
        print("❌ Noto'g'ri tanlov!")


if __name__ == "__main__":
    main()