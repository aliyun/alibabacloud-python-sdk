# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_mhub20170825 import models as main_models
from darabonba.model import DaraModel

class QueryAppInfoResponseBody(DaraModel):
    def __init__(
        self,
        app_info: main_models.QueryAppInfoResponseBodyAppInfo = None,
        request_id: str = None,
    ):
        # The basic information about the application.
        self.app_info = app_info
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.app_info:
            self.app_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_info is not None:
            result['AppInfo'] = self.app_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppInfo') is not None:
            temp_model = main_models.QueryAppInfoResponseBodyAppInfo()
            self.app_info = temp_model.from_map(m.get('AppInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class QueryAppInfoResponseBodyAppInfo(DaraModel):
    def __init__(
        self,
        app_key: str = None,
        app_name: str = None,
        bundle_id: str = None,
        cert_develop_avail: bool = None,
        cert_develop_expiration: str = None,
        cert_product_avail: bool = None,
        cert_product_expiration: str = None,
        create_time: str = None,
        data_region: str = None,
        encoded_icon: str = None,
        industry_id: int = None,
        package_name: str = None,
        product_id: int = None,
        readonly: bool = None,
        status: int = None,
        type: int = None,
    ):
        # The AppKey that uniquely identifies the application.
        self.app_key = app_key
        # The name of the application.
        self.app_name = app_name
        # The bundle ID of the iOS application.
        self.bundle_id = bundle_id
        # Indicates whether the developer push certificate in the push configuration is available.
        self.cert_develop_avail = cert_develop_avail
        # The expiration time of the push developer certificate, in UTC format.
        self.cert_develop_expiration = cert_develop_expiration
        # Indicates whether the production push certificate in the push configuration is available.
        self.cert_product_avail = cert_product_avail
        # The expiration time of the push production certificate, in UTC format.
        self.cert_product_expiration = cert_product_expiration
        # The time when the application was created, in UTC format.
        self.create_time = create_time
        self.data_region = data_region
        # The Base64-encoded string of the icon image.
        self.encoded_icon = encoded_icon
        # The industry ID. Valid values:
        # - 0: Social.
        # - 1: Photo and Video.
        # - 2: Productivity.
        # - 3: Lifestyle.
        # - 4: Food and Drink.
        # - 5: Utilities.
        # - 6: Entertainment.
        # - 7: Games.
        # - 8: Kids.
        # - 9: Education.
        # - 10: Newspapers and Magazines.
        # - 11: Health and Fitness.
        # - 12: Travel.
        # - 13: Music.
        # - 14: Sports.
        # - 15: Business.
        # - 16: News.
        # - 17: Finance.
        # - 18: Reference.
        # - 19: Navigation.
        # - 20: Medical.
        # - 21: Books.
        # - 22: Weather.
        # - 23: Smart IoT.
        self.industry_id = industry_id
        # The package name of the Android application.
        self.package_name = package_name
        # The ID of the workspace to which the application belongs.
        self.product_id = product_id
        # Indicates whether the application is in a read-only state.
        # 
        # > This field is used in specific scenarios and can be ignored if not needed.
        self.readonly = readonly
        # The status of the application. Valid values:
        # - 0: Normal.
        # - -1: Soft deleted.
        # - -2: Permanently deleted.
        self.status = status
        # The type of the application. Valid values:
        # - 1: iOS.
        # - 2: Android.
        # - 8: Mobi web.
        # - 9: Mobi mobile.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_key is not None:
            result['AppKey'] = self.app_key

        if self.app_name is not None:
            result['AppName'] = self.app_name

        if self.bundle_id is not None:
            result['BundleId'] = self.bundle_id

        if self.cert_develop_avail is not None:
            result['CertDevelopAvail'] = self.cert_develop_avail

        if self.cert_develop_expiration is not None:
            result['CertDevelopExpiration'] = self.cert_develop_expiration

        if self.cert_product_avail is not None:
            result['CertProductAvail'] = self.cert_product_avail

        if self.cert_product_expiration is not None:
            result['CertProductExpiration'] = self.cert_product_expiration

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.data_region is not None:
            result['DataRegion'] = self.data_region

        if self.encoded_icon is not None:
            result['EncodedIcon'] = self.encoded_icon

        if self.industry_id is not None:
            result['IndustryId'] = self.industry_id

        if self.package_name is not None:
            result['PackageName'] = self.package_name

        if self.product_id is not None:
            result['ProductId'] = self.product_id

        if self.readonly is not None:
            result['Readonly'] = self.readonly

        if self.status is not None:
            result['Status'] = self.status

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppKey') is not None:
            self.app_key = m.get('AppKey')

        if m.get('AppName') is not None:
            self.app_name = m.get('AppName')

        if m.get('BundleId') is not None:
            self.bundle_id = m.get('BundleId')

        if m.get('CertDevelopAvail') is not None:
            self.cert_develop_avail = m.get('CertDevelopAvail')

        if m.get('CertDevelopExpiration') is not None:
            self.cert_develop_expiration = m.get('CertDevelopExpiration')

        if m.get('CertProductAvail') is not None:
            self.cert_product_avail = m.get('CertProductAvail')

        if m.get('CertProductExpiration') is not None:
            self.cert_product_expiration = m.get('CertProductExpiration')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('DataRegion') is not None:
            self.data_region = m.get('DataRegion')

        if m.get('EncodedIcon') is not None:
            self.encoded_icon = m.get('EncodedIcon')

        if m.get('IndustryId') is not None:
            self.industry_id = m.get('IndustryId')

        if m.get('PackageName') is not None:
            self.package_name = m.get('PackageName')

        if m.get('ProductId') is not None:
            self.product_id = m.get('ProductId')

        if m.get('Readonly') is not None:
            self.readonly = m.get('Readonly')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

