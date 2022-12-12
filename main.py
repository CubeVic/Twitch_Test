# -*- coding: utf-8 -*-
from twitch_test import TestDrive
from twitch_test import page_object
# mobile_emulation = {
#     "deviceMetrics": { "width": 375, "height": 812, "pixelRatio": 3.0 },
#     "userAgent": "Mozilla/5.0 (Linux; Android 4.2.1; en-us; Nexus 5 Build/JOP40D) AppleWebKit/535.19 (KHTML, like Gecko) Chrome/18.0.1025.166 Mobile Safari/535.19"
# }

mobile_emulation = {"deviceName": "iPhone XR"}
browser = TestDrive.Twitch(mobile_emulator=mobile_emulation)
browser.go_landing_page()
browser.click_on(element=page_object.search_button)
browser.search_for(keyword="Monster Hunter World")
browser.switch_to_tab_channels()
browser.scroll_down_search(times=3)
browser.close_modal()
browser.click_on(element=page_object.start_streaming_button)
browser.wait_number_second()
browser.take_snapshot()
browser.quit()
