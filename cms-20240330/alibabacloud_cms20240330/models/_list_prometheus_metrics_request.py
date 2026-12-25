# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListPrometheusMetricsRequest(DaraModel):
    def __init__(
        self,
        aliyun_lang: str = None,
        end_time: int = None,
        max_results: int = None,
        resource_group_id: str = None,
        start_time: int = None,
    ):
        # The language. Default value: zh. Valid values: zh, en.
        self.aliyun_lang = aliyun_lang
        # The end time, in seconds. Default value: the current time. Limit: endTime - startTime <= 10 minutes.
        self.end_time = end_time
        # The maximum number of records to return. Maximum value: 3000.
        self.max_results = max_results
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The start time, in seconds. Default value: 10 minutes before the end time.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aliyun_lang is not None:
            result['aliyunLang'] = self.aliyun_lang

        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        if self.start_time is not None:
            result['startTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aliyunLang') is not None:
            self.aliyun_lang = m.get('aliyunLang')

        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        return self

