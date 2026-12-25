# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20190101 import models as main_models
from darabonba.model import DaraModel

class DescribeSiteMonitorExecutionPackageResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.DescribeSiteMonitorExecutionPackageResponseBodyData = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The data returned for the packet capture query, which includes a list of download links for the packet capture files.
        self.data = data
        # The ID of the request, which is used to troubleshoot issues.
        self.request_id = request_id
        # Indicates whether the API request was processed successfully. A value of true indicates success, and a value of false indicates failure. The download links for the packet capture files are returned in Data.Urls.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.DescribeSiteMonitorExecutionPackageResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class DescribeSiteMonitorExecutionPackageResponseBodyData(DaraModel):
    def __init__(
        self,
        urls: List[main_models.DescribeSiteMonitorExecutionPackageResponseBodyDataUrls] = None,
    ):
        # The list of download links for the packet capture files.
        self.urls = urls

    def validate(self):
        if self.urls:
            for v1 in self.urls:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Urls'] = []
        if self.urls is not None:
            for k1 in self.urls:
                result['Urls'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.urls = []
        if m.get('Urls') is not None:
            for k1 in m.get('Urls'):
                temp_model = main_models.DescribeSiteMonitorExecutionPackageResponseBodyDataUrls()
                self.urls.append(temp_model.from_map(k1))

        return self

class DescribeSiteMonitorExecutionPackageResponseBodyDataUrls(DaraModel):
    def __init__(
        self,
        url: str = None,
    ):
        # The download link for the packet capture file.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

