# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_mhub20170825 import models as main_models
from darabonba.model import DaraModel

class QueryProductInfoResponseBody(DaraModel):
    def __init__(
        self,
        product_info: main_models.QueryProductInfoResponseBodyProductInfo = None,
        request_id: str = None,
    ):
        # The details of the project.
        self.product_info = product_info
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.product_info:
            self.product_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.product_info is not None:
            result['ProductInfo'] = self.product_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ProductInfo') is not None:
            temp_model = main_models.QueryProductInfoResponseBodyProductInfo()
            self.product_info = temp_model.from_map(m.get('ProductInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class QueryProductInfoResponseBodyProductInfo(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        description: str = None,
        encoded_icon: str = None,
        icon_name: str = None,
        industry_id: int = None,
        name: str = None,
        platforms: str = None,
        product_id: int = None,
        readonly: bool = None,
    ):
        # The time when the application was created, in UTC format.
        self.create_time = create_time
        # The brief description of the project.
        self.description = description
        # The Base64 string of the icon image.
        self.encoded_icon = encoded_icon
        # The name of the icon image.
        self.icon_name = icon_name
        # The industry ID. Valid values:
        #      * 0: Social Networking
        #      * 1: Photo and Video
        #      * 2: Productivity
        #      * 3: Lifestyle
        #      * 4: Food and Drink
        #      * 5: Utilities
        #      * 6: Entertainment
        #      * 7: Games
        #      * 8: Kids
        #      * 9: Education
        #      * 10: Newsstand
        #      * 11: Health and Fitness
        #      * 12: Travel
        #      * 13: Music
        #      * 14: Sports
        #      * 15: Business
        #      * 16: News
        #      * 17: Finance
        #      * 18: Reference
        #      * 19: Navigation
        #      * 20: Medical
        #      * 21: Books
        #      * 22: Weather
        #      * 23: AIoT
        self.industry_id = industry_id
        # The name of the project.
        self.name = name
        # The platforms of the applications in the project, including Android and iOS.
        self.platforms = platforms
        # The ID of the project.
        self.product_id = product_id
        # Indicates whether the project is read-only.
        # 
        # > This field is used in specific scenarios and can be ignored if not needed.
        self.readonly = readonly

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.encoded_icon is not None:
            result['EncodedIcon'] = self.encoded_icon

        if self.icon_name is not None:
            result['IconName'] = self.icon_name

        if self.industry_id is not None:
            result['IndustryId'] = self.industry_id

        if self.name is not None:
            result['Name'] = self.name

        if self.platforms is not None:
            result['Platforms'] = self.platforms

        if self.product_id is not None:
            result['ProductId'] = self.product_id

        if self.readonly is not None:
            result['Readonly'] = self.readonly

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EncodedIcon') is not None:
            self.encoded_icon = m.get('EncodedIcon')

        if m.get('IconName') is not None:
            self.icon_name = m.get('IconName')

        if m.get('IndustryId') is not None:
            self.industry_id = m.get('IndustryId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Platforms') is not None:
            self.platforms = m.get('Platforms')

        if m.get('ProductId') is not None:
            self.product_id = m.get('ProductId')

        if m.get('Readonly') is not None:
            self.readonly = m.get('Readonly')

        return self

