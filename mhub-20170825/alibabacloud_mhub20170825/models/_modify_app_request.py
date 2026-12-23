# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyAppRequest(DaraModel):
    def __init__(
        self,
        app_key: str = None,
        bundle_id: str = None,
        encoded_icon: str = None,
        industry_id: int = None,
        name: str = None,
        package_name: str = None,
    ):
        # The AppKey of the application, which uniquely identifies the application in API requests.
        # 
        # This parameter is required.
        self.app_key = app_key
        # The bundle ID of the iOS application.
        self.bundle_id = bundle_id
        # The Base64-encoded string of the image.
        self.encoded_icon = encoded_icon
        # The ID of the industry. Valid values:  
        #    
        #      * 0: social
        #      * 1: photography and videography
        #      * 2: productivity
        #      * 3: lifestyle
        #      * 4: food and drink
        #      * 5: utilities
        #      * 6: entertainment
        #      * 7: games
        #      * 8: kids
        #      * 9: education
        #      * 10: newspapers and magazines
        #      * 11: health and fitness
        #      * 12: travel
        #      * 13: music
        #      * 14: sports
        #      * 15: business
        #      * 16: news
        #      * 17: finance
        #      * 18: reference
        #      * 19: navigation
        #      * 20: medical
        #      * 21: books
        #      * 22: weather
        #      * 23: smart IoT
        self.industry_id = industry_id
        # The name of the application.
        self.name = name
        # The package name of the Android application.
        self.package_name = package_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_key is not None:
            result['AppKey'] = self.app_key

        if self.bundle_id is not None:
            result['BundleId'] = self.bundle_id

        if self.encoded_icon is not None:
            result['EncodedIcon'] = self.encoded_icon

        if self.industry_id is not None:
            result['IndustryId'] = self.industry_id

        if self.name is not None:
            result['Name'] = self.name

        if self.package_name is not None:
            result['PackageName'] = self.package_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppKey') is not None:
            self.app_key = m.get('AppKey')

        if m.get('BundleId') is not None:
            self.bundle_id = m.get('BundleId')

        if m.get('EncodedIcon') is not None:
            self.encoded_icon = m.get('EncodedIcon')

        if m.get('IndustryId') is not None:
            self.industry_id = m.get('IndustryId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PackageName') is not None:
            self.package_name = m.get('PackageName')

        return self

