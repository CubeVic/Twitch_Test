from enum import Enum


class MobileEmulator(Enum):
    IPHONE_6_7_8 = {'devicename', 'iPhone 6/7/8'}
    IPHONE_6_7_8_PLUS = {'devicename', 'iPhone 6/7/8 plus'}
    IPHONE_X = {'devicename', 'iPhone X'}
    IPHONE_SE = {'devicename', 'iPhone SE'}
    IPHONE_XR = {'devicename', 'iPhone XR'}
    IPHONE_12_PRO = {'devicename', 'iPhone 12 Pro'}

    IPAD = {'devicename', 'iPad'}
    IPAD_PRO = {'devicename', 'iPad Pro'}
    IPAD_AIR = {'devicename', 'iPad Air'}
    IPAD_MINI = {'devicename', 'iPad Mini'}

    PIXEL_5 = {'devicename', 'Pixel 5'}
    NEST_HUB = {'devicename', 'Nest Hub'}
    NEST_HUB_MAX = {'devicename', 'Nest Hub Max'}

    SAMSUNG_GALAXY_S8 = {'devicename', 'Samsung Galaxy S8+'}
    SAMSUNG_GALAXY_S20_ULTRA = {'devicename', 'Samsung Galaxy S20 Ultra'}
    SAMSUNG_GALAXY_A51 = {'devicename', 'Samsung Galaxy A51/71'}
    GALAXY_FOLD = {'devicename', 'Galaxy Fold'}
    SURFACE_PRO_7 = {'devicename', 'Surface Pro 7'}
    SURFACE_DUO = {'devicename', 'Surface Duo'}

# mobile_emulation = {
#     "deviceMetrics": { "width": 375, "height": 812, "pixelRatio": 3.0 },
#     "userAgent": "Mozilla/5.0 (Linux; Android 4.2.1; en-us; Nexus 5 Build/JOP40D) AppleWebKit/535.19 (KHTML, like Gecko) Chrome/18.0.1025.166 Mobile Safari/535.19"}


class customMobileEmulator():

    def __init__(self,
                 user_agent: str,
                 width: int = 375,
                 height: int = 812,
                 pixel_ratio: float = 3.0,
                 ) -> None:
        self.width = width
        self.height = height
        self.pixel_ratio = pixel_ratio
        self.user_Agent = user_agent

    def get_device(self) -> dict:
        return {
            "deviceMetrics": {
                "width": self.width,
                "height": self.height,
                "pixelRatio": self.pixel_ratio
            },
            "userAgent": self.user_Agent}
