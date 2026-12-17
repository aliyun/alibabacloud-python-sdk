# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListAlertMetricsResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListAlertMetricsResponseBodyData] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of alert metrics.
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
                temp_model = main_models.ListAlertMetricsResponseBodyData()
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

class ListAlertMetricsResponseBodyData(DaraModel):
    def __init__(
        self,
        alert_level: str = None,
        alert_message_cn: str = None,
        alert_message_en: str = None,
        alert_metric_id: str = None,
        base_unit: str = None,
        display_name_cn: str = None,
        display_name_en: str = None,
        display_statement_cn: str = None,
        display_statement_en: str = None,
        duration: int = None,
        expr_template: main_models.ListAlertMetricsResponseBodyDataExprTemplate = None,
        ext_info: Dict[str, str] = None,
        filters: List[main_models.AlertRuleAlertMetricFilterDef] = None,
        group: str = None,
        params: List[main_models.AlertRuleAlertMetricParamDef] = None,
        unit_cn: str = None,
        unit_en: str = None,
    ):
        # The pre-filled level for the alert rule.
        self.alert_level = alert_level
        # The Chinese message template for the alert, which allows the frontend to pre-fill the message field when creating a rule.
        self.alert_message_cn = alert_message_cn
        # The English message template for the alert, which allows the frontend to pre-fill the message field when creating a rule.
        self.alert_message_en = alert_message_en
        # The unique key of the metric.
        self.alert_metric_id = alert_metric_id
        # The unit used to describe the underlying data.
        self.base_unit = base_unit
        # The Chinese display name.
        self.display_name_cn = display_name_cn
        # The English display name.
        self.display_name_en = display_name_en
        # The Chinese condition description of the alert rule. The referenced param is rendered by the frontend as a user-fillable field.
        self.display_statement_cn = display_statement_cn
        # The Chinese condition description of the alert rule. The referenced param is rendered by the frontend as a user-fillable field.
        self.display_statement_en = display_statement_en
        # The data duration for the alert rule, in seconds.
        self.duration = duration
        # The query statement template.
        self.expr_template = expr_template
        # The extended properties related to business scenarios:
        # - previewPromContent: Used to generate preview charts. The PromQL for the preview chart can differ from the PromQL executed by the actual rule.
        # - previewPromLabel: Used to generate label filter options in the preview chart.
        self.ext_info = ext_info
        # The shared filter conditions for metrics under the group. Metrics automatically inherit these filter conditions without the need for redundant definitions at the metric level.
        self.filters = filters
        # The key of the group to which the metric belongs.
        self.group = group
        # The shared parameters under the group, which are automatically inherited by all metrics. Only read-only text type parameters can be defined at the group level.
        # - If a parameter value references other parameters, the referenced parameters must be defined first.
        self.params = params
        # The Chinese unit of the metric.
        self.unit_cn = unit_cn
        # The English unit of the metric.
        self.unit_en = unit_en

    def validate(self):
        if self.expr_template:
            self.expr_template.validate()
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
        if self.alert_level is not None:
            result['alertLevel'] = self.alert_level

        if self.alert_message_cn is not None:
            result['alertMessageCn'] = self.alert_message_cn

        if self.alert_message_en is not None:
            result['alertMessageEn'] = self.alert_message_en

        if self.alert_metric_id is not None:
            result['alertMetricId'] = self.alert_metric_id

        if self.base_unit is not None:
            result['baseUnit'] = self.base_unit

        if self.display_name_cn is not None:
            result['displayNameCn'] = self.display_name_cn

        if self.display_name_en is not None:
            result['displayNameEn'] = self.display_name_en

        if self.display_statement_cn is not None:
            result['displayStatementCn'] = self.display_statement_cn

        if self.display_statement_en is not None:
            result['displayStatementEn'] = self.display_statement_en

        if self.duration is not None:
            result['duration'] = self.duration

        if self.expr_template is not None:
            result['exprTemplate'] = self.expr_template.to_map()

        if self.ext_info is not None:
            result['extInfo'] = self.ext_info

        result['filters'] = []
        if self.filters is not None:
            for k1 in self.filters:
                result['filters'].append(k1.to_map() if k1 else None)

        if self.group is not None:
            result['group'] = self.group

        result['params'] = []
        if self.params is not None:
            for k1 in self.params:
                result['params'].append(k1.to_map() if k1 else None)

        if self.unit_cn is not None:
            result['unitCn'] = self.unit_cn

        if self.unit_en is not None:
            result['unitEn'] = self.unit_en

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertLevel') is not None:
            self.alert_level = m.get('alertLevel')

        if m.get('alertMessageCn') is not None:
            self.alert_message_cn = m.get('alertMessageCn')

        if m.get('alertMessageEn') is not None:
            self.alert_message_en = m.get('alertMessageEn')

        if m.get('alertMetricId') is not None:
            self.alert_metric_id = m.get('alertMetricId')

        if m.get('baseUnit') is not None:
            self.base_unit = m.get('baseUnit')

        if m.get('displayNameCn') is not None:
            self.display_name_cn = m.get('displayNameCn')

        if m.get('displayNameEn') is not None:
            self.display_name_en = m.get('displayNameEn')

        if m.get('displayStatementCn') is not None:
            self.display_statement_cn = m.get('displayStatementCn')

        if m.get('displayStatementEn') is not None:
            self.display_statement_en = m.get('displayStatementEn')

        if m.get('duration') is not None:
            self.duration = m.get('duration')

        if m.get('exprTemplate') is not None:
            temp_model = main_models.ListAlertMetricsResponseBodyDataExprTemplate()
            self.expr_template = temp_model.from_map(m.get('exprTemplate'))

        if m.get('extInfo') is not None:
            self.ext_info = m.get('extInfo')

        self.filters = []
        if m.get('filters') is not None:
            for k1 in m.get('filters'):
                temp_model = main_models.AlertRuleAlertMetricFilterDef()
                self.filters.append(temp_model.from_map(k1))

        if m.get('group') is not None:
            self.group = m.get('group')

        self.params = []
        if m.get('params') is not None:
            for k1 in m.get('params'):
                temp_model = main_models.AlertRuleAlertMetricParamDef()
                self.params.append(temp_model.from_map(k1))

        if m.get('unitCn') is not None:
            self.unit_cn = m.get('unitCn')

        if m.get('unitEn') is not None:
            self.unit_en = m.get('unitEn')

        return self

class ListAlertMetricsResponseBodyDataExprTemplate(DaraModel):
    def __init__(
        self,
        tpl: str = None,
        type: str = None,
    ):
        # The PromQL template.
        self.tpl = tpl
        # The expression template type. Valid values: SIMPLE_EXPR_TPL and LOOP_JOIN_EXPR_TPL.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tpl is not None:
            result['tpl'] = self.tpl

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('tpl') is not None:
            self.tpl = m.get('tpl')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

