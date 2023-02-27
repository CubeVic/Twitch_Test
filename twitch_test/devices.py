from enum import Enum


class MobileEmulator(Enum):
    IPHONE_6_7_8 = dict({'deviceName': 'iPhone 6/7/8'})
    IPHONE_6_7_8_PLUS = dict({'deviceName': 'iPhone 6/7/8 plus'})
    IPHONE_X = dict({'deviceName': 'iPhone X'})
    IPHONE_SE = dict({'deviceName': 'iPhone SE'})
    IPHONE_XR = dict({'deviceName': 'iPhone XR'})
    IPHONE_12_PRO = dict({'deviceName': 'iPhone 12 Pro'})

    IPAD = dict({'deviceName': 'iPad'})
    IPAD_PRO = dict({'deviceName': 'iPad Pro'})
    IPAD_AIR = dict({'deviceName': 'iPad Air'})
    IPAD_MINI = dict({'deviceName': 'iPad Mini'})

    PIXEL_5 = dict({'deviceName': 'Pixel 5'})
    NEST_HUB = dict({'deviceName': 'Nest Hub'})
    NEST_HUB_MAX = dict({'deviceName': 'Nest Hub Max'})

    SAMSUNG_GALAXY_S8 = dict({'deviceName': 'Samsung Galaxy S8+'})
    SAMSUNG_GALAXY_S20_ULTRA = dict({'deviceName': 'Samsung Galaxy S20 Ultra'})
    SAMSUNG_GALAXY_A51 = dict({'deviceName': 'Samsung Galaxy A51/71'})
    GALAXY_FOLD = dict({'deviceName': 'Galaxy Fold'})
    SURFACE_PRO_7 = dict({'deviceName': 'Surface Pro 7'})
    SURFACE_DUO = dict({'deviceName': 'Surface Duo'})



class customMobileEmulator():

    def __init__(
        self,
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
            'deviceMetrics': {
                'width': self.width,
                'height': self.height,
                'pixelRatio': self.pixel_ratio,
            },
            'userAgent': self.user_Agent,
        }
