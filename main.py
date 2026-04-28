from playwright.sync_api import sync_playwright

activities = [
        {
            "activity": f"Menjadi petugas upacara / apel",
            "duration": "30 menit",
            "volume": 1,
            "description": "melaksanakan apel pagi",
            "start_time": {
                "hour": 7,
                "minute": 30
            },
            "end_time": {
                "hour": 7,
                "minute": 45
            }
        },
        {
            "activity": f"Melaksanakan arahan pimpinan",
            "duration": "15 menit",
            "volume": 1,
            "description": "melasanakan serah terima tugas jaga",
            "start_time": {
                "hour": 7,
                "minute": 45
            },
            "end_time": {
                "hour": 8,
                "minute": "00"
            }
        },
        {
            "activity": f"Memelihara peralatan operasional truk / bis / kendaraan lain",
            "duration": "60 menit",
            "volume": 1,
            "description": "melaksanakan pemeriksaan jumlah peralatan operasional",
            "start_time": {
                "hour": 8,
                "minute": "00"
            },
            "end_time": {
                "hour": 8,
                "minute": 30
            }
        },
        {
            "activity": f"Melaksanakan pemeliharaan / perawatan / pembersihan prasarana dan sarana",
            "duration": "15 menit",
            "volume": 1,
            "description": "melaksanakan pemeriksaan fungsi peralatan operasional",
            "start_time": {
                "hour": 9,
                "minute": 15
            },
            "end_time": {
                "hour": 9,
                "minute": 30
            }
        },
        {
            "activity": f"Menerima dan menyampaikan berita lewat rig",
            "duration": "5 menit",
            "volume": 1,
            "description": "Memeriksa dan menguji fungsi radio komunikasi",
            "start_time": {
                "hour": 9,
                "minute": "00"
            },
            "end_time": {
                "hour": 9,
                "minute": "05"
            }
        },
        {
            "activity": f"Membuat laporan",
            "duration": "15 menit",
            "volume": 1,
            "description": "membuat laporan sesuai dengan form checklist",
            "start_time": {
                "hour": 9,
                "minute": 30
            },
            "end_time": {
                "hour": 9,
                "minute": 45
            }
        },
        {
            "activity": f"Melakukan pendampingan kegiatan",
            "duration": "120 menit",
            "volume": 1,
            "description": "Melaksanakan piket sesuai dengan consignus jaga (tata kelola)",
            "start_time": {
                "hour": 12,
                "minute": "00"
            },
            "end_time": {
                "hour": 14,
                "minute": "00"
            }
        },
        {
            "activity": f"Mempersiapkan alat kerja",
            "duration": "15 menit",
            "volume": 1,
            "description": "Mempersiapkan peralatan operasional pemadam dan penyelamatan",
            "start_time": {
                "hour": 9,
                "minute": 45
            },
            "end_time": {
                "hour": 10,
                "minute": "00"
            }
        },
        {
            "activity": f"Menjadi petugas upacara / apel",
            "duration": "30 menit",
            "volume": 1,
            "description": "melaksanakan apel malam",
            "start_time": {
                "hour": 21,
                "minute": "00"
            },
            "end_time": {
                "hour": 21,
                "minute": 30
            }
        },
        {
            "activity": f"Memelihara peralatan operasional truk / bis / kendaraan lain",
            "duration": "60 menit",
            "volume": 1,
            "description": "melaksanakan pemeriksaan jumlah peralatan operasional",
            "start_time": {
                "hour": 19,
                "minute": "00"
            },
            "end_time": {
                "hour": 19,
                "minute": 30
            }
        },
        {
            "activity": f"Melaksanakan pemeliharaan / perawatan / pembersihan prasarana dan sarana",
            "duration": "30 menit",
            "volume": 1,
            "description": "melaksanakan pemeriksaan fungsi peralatan operasional",
            "start_time": {
                "hour": 19,
                "minute": 30
            },
            "end_time": {
                "hour": 20,
                "minute": "00"
            }
        },
        {
            "activity": f"Menerima dan menyampaikan berita lewat rig",
            "duration": "5 menit",
            "volume": 1,
            "description": "Memeriksa dan menguji fungsi radio komunikasi",
            "start_time": {
                "hour": 17,
                "minute": "00"
            },
            "end_time": {
                "hour": 17,
                "minute": "05"
            }
        },
        {
            "activity": f"Membuat laporan",
            "duration": "15 menit",
            "volume": 1,
            "description": "membuat laporan sesuai dengan form checklist",
            "start_time": {
                "hour": 20,
                "minute": "00"
            },
            "end_time": {
                "hour": 20,
                "minute": 15
            }
        },
        {
            "activity": f"Mempersiapkan alat kerja",
            "duration": "30 menit",
            "volume": 1,
            "description": "Mempersiapkan peralatan latihan",
            "start_time": {
                "hour": 10,
                "minute": "00"
            },
            "end_time": {
                "hour": 10,
                "minute": 30
            }
        },
        {
            "activity": f"Melaksanakan kegiatan pembinaan",
            "duration": "60 menit",
            "volume": 1,
            "description": "Melakukan latihan penggunaan peralatan khusus (fisik)",
            "start_time": {
                "hour": 10,
                "minute": 30
            },
            "end_time": {
                "hour": 11,
                "minute": 30
            }
        },
        {
            "activity": f"Melaksanakan pemeliharaan / perawatan / pembersihan prasarana dan sarana",
            "duration": "30 menit",
            "volume": 1,
            "description": "Merapikan kembali peralatan yang telah digunakan",
            "start_time": {
                "hour": 11,
                "minute": 30
            },
            "end_time": {
                "hour": 12,
                "minute": "00"
            }
        },
        {
            "activity": f"Melaksanakan kegiatan pembinaan",
            "duration": "60 menit",
            "volume": 1,
            "description": "Melaksanakan kegiatan pembinaan fisik (fisik)",
            "start_time": {
                "hour": 17,
                "minute": "05"
            },
            "end_time": {
                "hour": 18,
                "minute": "00"
            }
        },
        {
            "activity": f"Mengikuti kegiatan kerja bakti",
            "duration": "60 menit",
            "volume": 1,
            "description": "Melaksanakan korve di lingkungan kerja",
            "start_time": {
                "hour": 16,
                "minute": "00"
            },
            "end_time": {
                "hour": 17,
                "minute": "00"
            }
        },
    ]

ETPP_DATA = {
    "06": activities,
    "09": activities,
    "12": activities,
    "15": activities,
    "18": activities,
    "21": activities,
    "24": activities,
    "27": activities,
}



def fill_clock(page, input_selector, time_data):
    """Helper to handle clockpickers reliably on slow networks"""
    # 1. Click input to trigger popover
    input_field = page.locator(input_selector)
    input_field.click()
    
    # 2. Wait for the specific popover to actually appear in the DOM and be visible
    popover = page.locator("div.popover.clockpicker-popover:visible")
    popover.wait_for(state="visible")
    
    # 3. Handle Hour (Ensuring exact match for 1-digit vs 2-digit)
    hour_val = str(time_data["hour"])
    popover.locator(".clockpicker-hours").get_by_text(hour_val, exact=True).click()
    
    # 4. Handle Minute (Ensuring '0' becomes '00' to match UI)
    min_val = str(time_data["minute"]).zfill(2)
    popover.locator(".clockpicker-minutes").get_by_text(min_val, exact=True).click()
    
    # 5. Wait for popover to hide before moving to next field
    popover.wait_for(state="hidden")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=100, args=[
        "--disable-blink-features=AutomationControlled", # Hides bot status
        "--no-sandbox", 
        "--disable-setuid-sandbox"
    ]) # slow_mo helps slow networks
    page = browser.new_page()
    # Set a very high timeout for slow government servers
    page.set_default_timeout(60000*5)  # 5 minutes

    page.goto("https://etpp.jakarta.go.id/login")

    page.wait_for_load_state("networkidle")

    # Clear potential popups
    page.mouse.click(5, 5)

    # Login
    page.fill("#username", "223613")
    page.fill("#password", "Poker#rivals#378")
    captcha_value = input("Enter CAPTCHA value: ")
    page.fill("#captcha", captcha_value)
    page.click("button[type=submit]")

    # Navigate to Activity Page
    # page.wait_for_url("**/dashboard")
    page.get_by_text("Input Aktivitas & Kinerja").click()
    page.locator('a[title="Aktivitas"]').click()

    page.wait_for_load_state("networkidle")
    
    # Ensure calendar is loaded
    page.wait_for_selector(".fc-view-harness", state="visible")

    # Month Check
    current_month_element = page.locator("#fullCalendar-panel > div:nth-child(1) > div:nth-child(1)").get_by_text("April")
    current_month_element.wait_for(state="visible")
    month_text = current_month_element.text_content().strip().split(" ")[0].strip()

    if month_text != "April":
        page.locator("button:has(i.fa-chevron-left)").click()
        # Wait for the calendar to refresh the dates
        page.wait_for_load_state("networkidle")

    for key, activities_list in ETPP_DATA.items():
        for activity in activities_list:
            # Open the day
            day_cell = page.locator(f'td[data-date="2026-04-{key}"] > div.fc-daygrid-day-frame.fc-scrollgrid-sync-inner > div.fc-daygrid-day-top')
            day_cell.scroll_into_view_if_needed()
            day_cell.click()

            # Wait for Modal to be fully ready
            modal = page.locator(".modal-content:visible")
            modal.wait_for(state="visible")
            
            page.locator('li.nav-item.umum > a.nav-link').click()

            # Fill Times using our reliable helper
            fill_clock(page, 'label[for="input-jam-mulai"] + div#c-clockpicker input', activity["start_time"])
            fill_clock(page, 'label[for="input-jam-selesai"] + div#c-clockpicker input', activity["end_time"])

            # Activity Reference
            page.locator('#input-ref-aktivitas').focus()
            page.fill('#input-ref-aktivitas', activity["activity"])
            # Wait for dropdown list item
            dropdown_item = page.locator(f'li:has-text("{activity["activity"]}"):has-text("{activity["duration"]}")')
            dropdown_item.wait_for(state="visible")
            dropdown_item.click()

            # Volume
            page.locator('div.input-volume-aktivitas').click()
            page.locator("div.multiselect.input-volume-aktivitas .multiselect__option span", has_text=str(activity["volume"])).first.click()

            # Description
            page.fill('#input-keterangan-aktivitas', activity["description"])

            # Save and CRITICAL WAIT
            page.get_by_text("Simpan", exact=True).click()
            
            # This prevents the script from opening the next date before the current one is saved
            page.locator(".modal-content").wait_for(state="hidden")
            # Extra buffer for the server to process
            page.wait_for_timeout(500)

    print("Automation Complete!")
    input("Press ENTER to exit…")
