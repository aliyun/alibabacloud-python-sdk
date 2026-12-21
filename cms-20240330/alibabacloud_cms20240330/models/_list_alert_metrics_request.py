# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAlertMetricsRequest(DaraModel):
    def __init__(
        self,
        alert_metric_id: str = None,
        group: str = None,
        include_details: bool = None,
        lang: str = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # The unique ID of the metric.
        self.alert_metric_id = alert_metric_id
        # The metric group ID used to filter metrics within the group.
        self.group = group
        # Specifies whether to include detail fields such as exprTemplate, params, and filters.
        self.include_details = include_details
        # Specifies the language for the alert metric text. If you pass `en` (case-insensitive), the English metric data is used. If you omit this parameter or pass other values, the default metric data is used.
        self.lang = lang
        # The maximum number of results to return.
        self.max_results = max_results
        # The page number to query, passed as a string. The starting page and default page are both page 1.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_metric_id is not None:
            result['alertMetricId'] = self.alert_metric_id

        if self.group is not None:
            result['group'] = self.group

        if self.include_details is not None:
            result['includeDetails'] = self.include_details

        if self.lang is not None:
            result['lang'] = self.lang

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertMetricId') is not None:
            self.alert_metric_id = m.get('alertMetricId')

        if m.get('group') is not None:
            self.group = m.get('group')

        if m.get('includeDetails') is not None:
            self.include_details = m.get('includeDetails')

        if m.get('lang') is not None:
            self.lang = m.get('lang')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

