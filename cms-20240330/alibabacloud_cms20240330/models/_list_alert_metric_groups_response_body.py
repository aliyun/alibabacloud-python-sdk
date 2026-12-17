# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListAlertMetricGroupsResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListAlertMetricGroupsResponseBodyData] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of alert metric groups.
        self.data = data
        # The maximum number of results to return.
        self.max_results = max_results
        # The pagination token.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # The total number of entries.
        self.total_count = total_count

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.ListAlertMetricGroupsResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListAlertMetricGroupsResponseBodyData(DaraModel):
    def __init__(
        self,
        alert_metric_group_id: str = None,
        datasource_types: str = None,
        description_cn: str = None,
        description_en: str = None,
        display_name_cn: str = None,
        display_name_en: str = None,
        filters: List[main_models.AlertRuleAlertMetricFilterDef] = None,
        order_index: int = None,
        params: List[main_models.AlertRuleAlertMetricParamDef] = None,
    ):
        # The unique ID of the alert metric group. You can use a period (.) as a separator to distinguish the hierarchical structure.
        self.alert_metric_group_id = alert_metric_group_id
        # The list of supported data source types.
        self.datasource_types = datasource_types
        # The Chinese description.
        self.description_cn = description_cn
        # The English description.
        self.description_en = description_en
        # The Chinese display name.
        self.display_name_cn = display_name_cn
        # The English display name.
        self.display_name_en = display_name_en
        # The shared filters for metrics under the group. Metrics automatically inherit these filters without the need for redundant definitions at the metric level.
        self.filters = filters
        # The sort priority. A larger value indicates a higher priority among items at the same level.
        self.order_index = order_index
        # The shared parameters for the group, which are automatically inherited by all metrics. Only read-only text parameters can be defined at the group level. If a parameter value references other parameters, the referenced parameters must be defined first.
        self.params = params

    def validate(self):
        if self.filters:
            for v1 in self.filters:
                 if v1:
                    v1.validate()
        if self.params:
            for v1 in self.params:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_metric_group_id is not None:
            result['alertMetricGroupId'] = self.alert_metric_group_id

        if self.datasource_types is not None:
            result['datasourceTypes'] = self.datasource_types

        if self.description_cn is not None:
            result['descriptionCn'] = self.description_cn

        if self.description_en is not None:
            result['descriptionEn'] = self.description_en

        if self.display_name_cn is not None:
            result['displayNameCn'] = self.display_name_cn

        if self.display_name_en is not None:
            result['displayNameEn'] = self.display_name_en

        result['filters'] = []
        if self.filters is not None:
            for k1 in self.filters:
                result['filters'].append(k1.to_map() if k1 else None)

        if self.order_index is not None:
            result['orderIndex'] = self.order_index

        result['params'] = []
        if self.params is not None:
            for k1 in self.params:
                result['params'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertMetricGroupId') is not None:
            self.alert_metric_group_id = m.get('alertMetricGroupId')

        if m.get('datasourceTypes') is not None:
            self.datasource_types = m.get('datasourceTypes')

        if m.get('descriptionCn') is not None:
            self.description_cn = m.get('descriptionCn')

        if m.get('descriptionEn') is not None:
            self.description_en = m.get('descriptionEn')

        if m.get('displayNameCn') is not None:
            self.display_name_cn = m.get('displayNameCn')

        if m.get('displayNameEn') is not None:
            self.display_name_en = m.get('displayNameEn')

        self.filters = []
        if m.get('filters') is not None:
            for k1 in m.get('filters'):
                temp_model = main_models.AlertRuleAlertMetricFilterDef()
                self.filters.append(temp_model.from_map(k1))

        if m.get('orderIndex') is not None:
            self.order_index = m.get('orderIndex')

        self.params = []
        if m.get('params') is not None:
            for k1 in m.get('params'):
                temp_model = main_models.AlertRuleAlertMetricParamDef()
                self.params.append(temp_model.from_map(k1))

        return self

