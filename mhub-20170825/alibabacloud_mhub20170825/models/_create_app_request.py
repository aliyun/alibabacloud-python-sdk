# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAppRequest(DaraModel):
    def __init__(
        self,
        bundle_id: str = None,
        compliance_confirmed: bool = None,
        data_region: str = None,
        encoded_icon: str = None,
        industry_id: str = None,
        name: str = None,
        package_name: str = None,
        product_id: str = None,
        type: int = None,
    ):
        # The bundle ID of the iOS application. This parameter is required when you create an iOS application.
        self.bundle_id = bundle_id
        self.compliance_confirmed = compliance_confirmed
        self.data_region = data_region
        # The Base64-encoded string of the image.
        self.encoded_icon = encoded_icon
        # The ID of the industry to which the application belongs. Valid values:
        # - 0: Social
        # - 1: Photo and video
        # - 2: Productivity
        # - 3: Lifestyle
        # - 4: Food and drink
        # - 5: Utilities
        # - 6: Entertainment
        # - 7: Games
        # - 8: Kids
        # - 9: Education
        # - 10: Newspapers and magazines
        # - 11: Health and fitness
        # - 12: Travel
        # - 13: Music
        # - 14: Sports
        # - 15: Business
        # - 16: News
        # - 17: Finance
        # - 18: Reference
        # - 19: Navigation
        # - 20: Medical
        # - 21: Books
        # - 22: Weather
        # - 23: Smart IoT
        self.industry_id = industry_id
        # The name of the application. The name can be up to 26 characters in length and cannot contain special characters other than underscores.
        # 
        # This parameter is required.
        self.name = name
        # The package name of the Android application. This parameter is required when you create an Android application.
        self.package_name = package_name
        # The ID of the workspace where the application is created.
        # 
        # This parameter is required.
        self.product_id = product_id
        # The type of the application. Valid values:
        # - 1: iOS
        # - 2: Android
        # - 8: Mobi web
        # - 9: Mobi mobile
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bundle_id is not None:
            result['BundleId'] = self.bundle_id

        if self.compliance_confirmed is not None:
            result['ComplianceConfirmed'] = self.compliance_confirmed

        if self.data_region is not None:
            result['DataRegion'] = self.data_region

        if self.encoded_icon is not None:
            result['EncodedIcon'] = self.encoded_icon

        if self.industry_id is not None:
            result['IndustryId'] = self.industry_id

        if self.name is not None:
            result['Name'] = self.name

        if self.package_name is not None:
            result['PackageName'] = self.package_name

        if self.product_id is not None:
            result['ProductId'] = self.product_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BundleId') is not None:
            self.bundle_id = m.get('BundleId')

        if m.get('ComplianceConfirmed') is not None:
            self.compliance_confirmed = m.get('ComplianceConfirmed')

        if m.get('DataRegion') is not None:
            self.data_region = m.get('DataRegion')

        if m.get('EncodedIcon') is not None:
            self.encoded_icon = m.get('EncodedIcon')

        if m.get('IndustryId') is not None:
            self.industry_id = m.get('IndustryId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PackageName') is not None:
            self.package_name = m.get('PackageName')

        if m.get('ProductId') is not None:
            self.product_id = m.get('ProductId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

