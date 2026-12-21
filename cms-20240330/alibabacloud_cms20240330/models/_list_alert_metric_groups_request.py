# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAlertMetricGroupsRequest(DaraModel):
    def __init__(
        self,
        alert_metric_group_id: str = None,
        alert_metric_group_id_prefix: str = None,
        datasource_type: str = None,
        include_details: bool = None,
        lang: str = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # The ID of the alert metric group.
        self.alert_metric_group_id = alert_metric_group_id
        # Filters the results by the prefix of the alert metric group ID. If a non-empty value is specified, only groups whose IDs start with this value are returned.
        self.alert_metric_group_id_prefix = alert_metric_group_id_prefix
        # The data source type used to filter alert metric groups that support a specific data source type.
        self.datasource_type = datasource_type
        # Specifies whether to include configuration details such as params and filters.
        self.include_details = include_details
        # Specifies the display language for the alert metric group content. If you specify `en`, the English version of the group content is queried. The value `en` is case-insensitive.
        self.lang = lang
        # The maximum number of results to return.
        self.max_results = max_results
        # The pagination token.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_metric_group_id is not None:
            result['alertMetricGroupId'] = self.alert_metric_group_id

        if self.alert_metric_group_id_prefix is not None:
            result['alertMetricGroupIdPrefix'] = self.alert_metric_group_id_prefix

        if self.datasource_type is not None:
            result['datasourceType'] = self.datasource_type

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
        if m.get('alertMetricGroupId') is not None:
            self.alert_metric_group_id = m.get('alertMetricGroupId')

        if m.get('alertMetricGroupIdPrefix') is not None:
            self.alert_metric_group_id_prefix = m.get('alertMetricGroupIdPrefix')

        if m.get('datasourceType') is not None:
            self.datasource_type = m.get('datasourceType')

        if m.get('includeDetails') is not None:
            self.include_details = m.get('includeDetails')

        if m.get('lang') is not None:
            self.lang = m.get('lang')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

