# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_mhub20170825 import models as main_models
from darabonba.model import DaraModel

class CreateAppResponseBody(DaraModel):
    def __init__(
        self,
        app_info: main_models.CreateAppResponseBodyAppInfo = None,
        request_id: str = None,
    ):
        # The basic information of the application.
        self.app_info = app_info
        # The unique identifier of the request.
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
            temp_model = main_models.CreateAppResponseBodyAppInfo()
            self.app_info = temp_model.from_map(m.get('AppInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self



class CreateAppResponseBodyAppInfo(DaraModel):
    def __init__(
        self,
        app_key: str = None,
        bundle_id: str = None,
        create_time: str = None,
        data_region: str = None,
        description: str = None,
        modify_time: str = None,
        name: str = None,
        package_name: str = None,
        product_id: int = None,
        type: int = None,
    ):
        # The AppKey of the application, which uniquely identifies the application in API requests.
        self.app_key = app_key
        # The bundle ID of the iOS application.
        self.bundle_id = bundle_id
        # The UTC time when the application was created.
        self.create_time = create_time
        self.data_region = data_region
        # The description of the application.
        self.description = description
        # The UTC time when the application was last modified.
        self.modify_time = modify_time
        # The name of the application.
        self.name = name
        # The package name of the Android application.
        self.package_name = package_name
        # The ID of the workspace to which the application belongs.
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
        if self.app_key is not None:
            result['AppKey'] = self.app_key

        if self.bundle_id is not None:
            result['BundleId'] = self.bundle_id

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.data_region is not None:
            result['DataRegion'] = self.data_region

        if self.description is not None:
            result['Description'] = self.description

        if self.modify_time is not None:
            result['ModifyTime'] = self.modify_time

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
        if m.get('AppKey') is not None:
            self.app_key = m.get('AppKey')

        if m.get('BundleId') is not None:
            self.bundle_id = m.get('BundleId')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('DataRegion') is not None:
            self.data_region = m.get('DataRegion')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ModifyTime') is not None:
            self.modify_time = m.get('ModifyTime')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PackageName') is not None:
            self.package_name = m.get('PackageName')

        if m.get('ProductId') is not None:
            self.product_id = m.get('ProductId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

