from selenium import webdriver
from selenium.common import ElementClickInterceptedException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

from twitch_test import page_object
from twitch_test import utils


class Twitch:
    """This class represent the test"""

    def __init__(self, mobile_emulator):
        """
        :arg
            mobile_emulator: Emulator
        """
        self.service = Service(ChromeDriverManager().install())
        options = Options()

        self.mobile_emulator = mobile_emulator
        options.add_experimental_option(
            name='mobileEmulation', value=self.mobile_emulator,
        )
        self.drive = webdriver.Chrome(service=self.service, options=options)
        # self._drive = drive
        self.drive.implicitly_wait(30)

    def wait_for(self, item, for_seconds=30):
        """ Waiting for specific amount of time
        :arg
            item (str): item to wait for
            for_seconds (int): time to wait for
        """
        WebDriverWait(self.drive, for_seconds).until(
            EC.visibility_of(item),
        )

    def go_landing_page(self):
        """Go to the URL"""
        self.drive.get(url=page_object.URL)

    def click_on(self, element, locator: str = By.XPATH):
        element = self.drive.find_element(locator, element)
        element.click()

    def search_for(self, keyword):
        """Search for specific keyword (channel)"""
        search_field = self.drive.find_element(
            By.XPATH, page_object.search_field,
        )
        search_field.send_keys(keyword + Keys.RETURN)

    def switch_to_tab_channels(self):
        """Switch to Tab Channel"""
        switch_to_channels = self.drive.find_element(
            By.XPATH, page_object.channels_tab,
        )
        switch_to_channels.click()

    def scroll_down(self):
        videos = self.drive.find_elements(
            By.XPATH, page_object.anchor_video_list,
        )
        self.drive.execute_script('arguments[0].scrollIntoView();', videos[-1])

    def search(self, channel):
        """Search for specific channel"""
        element = self.drive.find_elements(
            By.XPATH, page_object.anchor_video_list,
        )
        try:
            WebDriverWait(self.drive, 30).until(
                EC.visibility_of(element[1]),
            )
        except IndexError as e:
            print(e)

        creators_elements = self.drive.find_elements(By.TAG_NAME, 'h4')
        creators_list = {i.text: i for i in creators_elements}
        if channel in creators_list.keys():
            print('Found it ')
            return True

    def grap_random_channel(self):
        """Grap random channel"""
        videos = self.drive.find_elements(
            By.XPATH, page_object.anchor_video_list,
        )
        self.wait_for(item=videos[0], for_seconds=30)
        self.drive.execute_script('arguments[0].click();', videos[1])

    def scroll_down_search(self, times, channel='Miltrivd'):
        """Scroll Down and search for a channel"""
        flag = True
        for _ in range(times):
            if self.search(channel=channel):
                user_name = utils.clean_user_name(channel).lower()
                self.click_on_video(video=f"//a[@href='/{user_name}']")
                flag = False
                break
            else:
                self.scroll_down()
        if flag:
            self.grap_random_channel()

    def click_on_video(self, video=page_object.video_on_list):
        """Click on video"""
        video_tag = self.drive.find_element(By.XPATH, '//video')
        self.wait_for(item=video_tag, for_seconds=30)
        try:
            video = self.drive.find_element(By.XPATH, video)
            video.click()
        except ElementClickInterceptedException:
            print('Element cannot be click')

    def close_modal(self):
        """Close modal suggesting lightweight"""
        # TODO: add a decorator to wrap this in a try/catch
        video_tag = self.drive.find_element(By.XPATH, '//video')
        self.wait_for(item=video_tag, for_seconds=30)
        if x := self.drive.find_element(
                By.XPATH, page_object.close_try_lightweight_twitch_modal,
        ):
            x.click()

    def take_snapshot(self):
        """Take a snapshot"""
        body = self.drive.find_element(By.XPATH, page_object.full_page)
        current_time = utils.get_current_date()
        body.screenshot(filename=f'{current_time}.png')

    def quit(self):
        self.drive.quit()
