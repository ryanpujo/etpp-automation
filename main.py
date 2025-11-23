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
    "10": activities,
    "13": activities,
    "16": activities,
    "19": activities,
    "22": activities,
}

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://etpp.jakarta.go.id/login")
    page.wait_for_load_state("networkidle")

    # Important: Wait for popup to appear
    # page.wait_for_timeout(1000)

    # Get page size
    width = page.evaluate("() => document.body.clientWidth")
    height = page.evaluate("() => document.body.clientHeight")

    # Click far outside the popup (top-left corner at 5,5 is safest)
    page.mouse.click(5, 5)
    page.wait_for_timeout(500)

    # Now fill the form
    page.fill("#username", "nrk")
    page.fill("#password", "password")

    captcha_value = input("Enter CAPTCHA value: ")
    page.fill("#captcha", captcha_value)

    page.click("button[type=submit]")

    page.wait_for_load_state("networkidle")

    page.locator("text=Input Aktivitas & Kinerja").click()
    page.wait_for_timeout(500)

    page.locator('a[title="Aktivitas"]').click()
    page.wait_for_load_state("networkidle")

    for key, activities in ETPP_DATA.items():
        for index, activity in enumerate(activities):

            page.locator(f'td[data-date="2025-11-{key}"] > div.fc-daygrid-day-frame.fc-scrollgrid-sync-inner > div.fc-daygrid-day-top').click()
            # page.wait_for_timeout(500)
            
            # if index > 1:
            #     # Click the "Tambah Aktivitas" button
            #     page.locator(f'td[data-date="2025-11-{key}"] > div.fc-daygrid-day-frame.fc-scrollgrid-sync-inner > div.fc-daygrid-day-top').click()
            #     page.wait_for_timeout(500)
            # else:
            #     formActivity = page.locator(f'td[data-date="2025-11-{key}"]')
            #     formActivity.click()

            page.locator('li.nav-item.umum > a.nav-link').click()

            page.locator('label[for="input-jam-mulai"] + div#c-clockpicker > div.form-group > input').focus()

            startTime = activity["start_time"]

            page.locator('div.popover-body > div.clockpicker-plate > div.clockpicker-dial.clockpicker-hours:visible').locator('div').get_by_text(f'{startTime["hour"]}', exact=True).click()

            page.locator('div.popover-body > div.clockpicker-plate > div.clockpicker-dial.clockpicker-minutes:visible').locator('div').get_by_text(f'{startTime["minute"]}', exact=True).click()

            # page.locator('div.popover').wait_for(state="hidden")

            page.locator('label[for="input-jam-selesai"] + div#c-clockpicker > div.form-group > input').click()

            # Wait for the clockpicker to appear
            page.wait_for_timeout(500)

            endTime = activity["end_time"]
    
            page.locator('div.popover-body > div.clockpicker-plate > div.clockpicker-dial.clockpicker-hours:visible').locator('div').get_by_text(f'{endTime["hour"]}', exact=True).click()

            page.locator('div.popover-body > div.clockpicker-plate > div.clockpicker-dial.clockpicker-minutes:visible').locator('div').get_by_text(f'{endTime["minute"]}', exact=True).click()

            page.wait_for_timeout(500)

            page.locator('#input-ref-aktivitas').focus()
            page.locator('#input-ref-aktivitas').fill(activity["activity"])

            page.wait_for_timeout(500)

            page.locator(f'li:has-text("{activity["activity"]}"):has-text("{activity["duration"]}")').click()

            page.locator('div.input-volume-aktivitas[tabindex="9"]').click()
            # page.locator('span.multiselect__option.multiselect__option--highlight').click()
            page.locator("div.multiselect.input-volume-aktivitas .multiselect__option span", has_text=f'{activity["volume"]}').click()

            page.fill('#input-keterangan-aktivitas', f'{activity["description"]}')

            page.get_by_text("Simpan", exact=True).click()


    input("Press ENTER to exit…")
