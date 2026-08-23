from twitch_test import page_object
from twitch_test import TestDrive
from twitch_test.devices import customMobileEmulator
from twitch_test.devices import MobileEmulator

user_agent = 'Mozilla/5.0 (Linux; Android 4.2.1; en-us; Nexus 5 Build/JOP40D) AppleWebKit/535.19 (KHTML, like Gecko) Chrome/18.0.1025.166 Mobile Safari/535.19'
b = customMobileEmulator(
    user_agent=user_agent,
    width=375,
    height=812,
    pixel_ratio=3.0,
)
# print(MobileEmulator.IPAD.value)
browser = TestDrive.Twitch(emulator_type=MobileEmulator.IPAD.value)
# browser = TestDrive.Twitch(emulator_type=MobileEmulator.IPAD.value)
# browser = TestDrive.Twitch(emulator_type=b.get_device())
browser.go_landing_page(url=page_object.URL)
browser.click_on(element=page_object.search_button)
browser.use_serach_bar_to_search_for(
    element=page_object.search_field,
    keyword='Monster Hunter World',
)
browser.switch_to_tab(tab=page_object.channels_tab)
browser.scroll_down(element=page_object.anchor_video_list)

# browser.scroll_down_search(element=page_object.anchor_video_list, times=3)
# browser.close_modal()
# browser.click_on(element=page_object.start_streaming_button)
# browser.wait_number_second()
# browser.take_snapshot(element=page_object.full_page)
# browser.quit()
