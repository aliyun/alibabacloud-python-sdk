# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeDashboardRequest(DaraModel):
    def __init__(
        self,
        app_key: str = None,
        app_type: int = None,
        app_version: str = None,
        end_time: int = None,
        keyword: str = None,
        proxy_action: str = None,
        service_name: str = None,
        start_time: int = None,
    ):
        # The AppKey of the application, which uniquely identifies the application.
        self.app_key = app_key
        # The application type. Valid values:
        # - 1: iOS.
        # - 2: Android.
        # - 8: Mobi web client.
        # - 9: Mobi mobile client.
        self.app_type = app_type
        # The application version. Default value: the latest version.
        self.app_version = app_version
        # The end time of the query. The value is a UNIX timestamp accurate to milliseconds.
        self.end_time = end_time
        # An unused field.
        self.keyword = keyword
        # The sub-query action. This parameter takes effect only when ServiceName is set to apm. Valid sub-queries: query application versions, query performance monitoring overview, and query crash overview.
        self.proxy_action = proxy_action
        # The product name.
        self.service_name = service_name
        # The start time of the query. The value is a UNIX timestamp accurate to milliseconds.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_key is not None:
            result['AppKey'] = self.app_key

        if self.app_type is not None:
            result['AppType'] = self.app_type

        if self.app_version is not None:
            result['AppVersion'] = self.app_version

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.proxy_action is not None:
            result['ProxyAction'] = self.proxy_action

        if self.service_name is not None:
            result['ServiceName'] = self.service_name

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppKey') is not None:
            self.app_key = m.get('AppKey')

        if m.get('AppType') is not None:
            self.app_type = m.get('AppType')

        if m.get('AppVersion') is not None:
            self.app_version = m.get('AppVersion')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('ProxyAction') is not None:
            self.proxy_action = m.get('ProxyAction')

        if m.get('ServiceName') is not None:
            self.service_name = m.get('ServiceName')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

