# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_mhub20170825 import models as main_models
from darabonba.model import DaraModel

class ListAppsResponseBody(DaraModel):
    def __init__(
        self,
        app_infos: main_models.ListAppsResponseBodyAppInfos = None,
        request_id: str = None,
        total: int = None,
        ubsms_status: str = None,
    ):
        self.app_infos = app_infos
        # The unique identifier of the request.
        self.request_id = request_id
        # The total number of applications.
        self.total = total
        # The current account status. Valid values:
        # - enabled: Activated.
        # - disabled: Disabled.
        # - inDebt: Suspended for 24 hours or less.
        # - inDebt24h: Suspended for more than 24 hours.
        self.ubsms_status = ubsms_status

    def validate(self):
        if self.app_infos:
            self.app_infos.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_infos is not None:
            result['AppInfos'] = self.app_infos.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total is not None:
            result['Total'] = self.total

        if self.ubsms_status is not None:
            result['UbsmsStatus'] = self.ubsms_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppInfos') is not None:
            temp_model = main_models.ListAppsResponseBodyAppInfos()
            self.app_infos = temp_model.from_map(m.get('AppInfos'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        if m.get('UbsmsStatus') is not None:
            self.ubsms_status = m.get('UbsmsStatus')

        return self

class ListAppsResponseBodyAppInfos(DaraModel):
    def __init__(
        self,
        app_info: List[main_models.ListAppsResponseBodyAppInfosAppInfo] = None,
    ):
        self.app_info = app_info

    def validate(self):
        if self.app_info:
            for v1 in self.app_info:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AppInfo'] = []
        if self.app_info is not None:
            for k1 in self.app_info:
                result['AppInfo'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.app_info = []
        if m.get('AppInfo') is not None:
            for k1 in m.get('AppInfo'):
                temp_model = main_models.ListAppsResponseBodyAppInfosAppInfo()
                self.app_info.append(temp_model.from_map(k1))

        return self

class ListAppsResponseBodyAppInfosAppInfo(DaraModel):
    def __init__(
        self,
        app_key: str = None,
        app_name: str = None,
        bundle_id: str = None,
        data_region: str = None,
        encoded_icon: str = None,
        industry_id: int = None,
        name: str = None,
        package_name: str = None,
        readonly: bool = None,
        type: int = None,
    ):
        self.app_key = app_key
        self.app_name = app_name
        self.bundle_id = bundle_id
        self.data_region = data_region
        self.encoded_icon = encoded_icon
        self.industry_id = industry_id
        self.name = name
        self.package_name = package_name
        self.readonly = readonly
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

        if self.readonly is not None:
            result['Readonly'] = self.readonly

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

        if m.get('Readonly') is not None:
            self.readonly = m.get('Readonly')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

