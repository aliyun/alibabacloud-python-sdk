# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListAlertRulesRequest(DaraModel):
    def __init__(
        self,
        alert_rule_id: str = None,
        biz_source: str = None,
        datasource_type: str = None,
        display_name_key_word: str = None,
        enabled: bool = None,
        label_filter: main_models.AlertRuleLabelFilter = None,
        max_results: int = None,
        next_token: str = None,
        notification_filter: main_models.AlertRuleNotificationFilter = None,
        notify_strategy_id: str = None,
        observe_resource_global_scope: bool = None,
        observe_resource_instance_id: str = None,
        observe_resource_type: str = None,
        page_number: int = None,
        page_size: int = None,
        partition_key: str = None,
        severity_levels: str = None,
        status: str = None,
        workspace: str = None,
    ):
        self.alert_rule_id = alert_rule_id
        self.biz_source = biz_source
        self.datasource_type = datasource_type
        self.display_name_key_word = display_name_key_word
        self.enabled = enabled
        self.label_filter = label_filter
        self.max_results = max_results
        self.next_token = next_token
        self.notification_filter = notification_filter
        self.notify_strategy_id = notify_strategy_id
        self.observe_resource_global_scope = observe_resource_global_scope
        self.observe_resource_instance_id = observe_resource_instance_id
        self.observe_resource_type = observe_resource_type
        self.page_number = page_number
        self.page_size = page_size
        self.partition_key = partition_key
        self.severity_levels = severity_levels
        self.status = status
        self.workspace = workspace

    def validate(self):
        if self.label_filter:
            self.label_filter.validate()
        if self.notification_filter:
            self.notification_filter.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_rule_id is not None:
            result['alertRuleId'] = self.alert_rule_id

        if self.biz_source is not None:
            result['bizSource'] = self.biz_source

        if self.datasource_type is not None:
            result['datasourceType'] = self.datasource_type

        if self.display_name_key_word is not None:
            result['displayNameKeyWord'] = self.display_name_key_word

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.label_filter is not None:
            result['labelFilter'] = self.label_filter.to_map()

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.notification_filter is not None:
            result['notificationFilter'] = self.notification_filter.to_map()

        if self.notify_strategy_id is not None:
            result['notifyStrategyId'] = self.notify_strategy_id

        if self.observe_resource_global_scope is not None:
            result['observeResourceGlobalScope'] = self.observe_resource_global_scope

        if self.observe_resource_instance_id is not None:
            result['observeResourceInstanceId'] = self.observe_resource_instance_id

        if self.observe_resource_type is not None:
            result['observeResourceType'] = self.observe_resource_type

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.partition_key is not None:
            result['partitionKey'] = self.partition_key

        if self.severity_levels is not None:
            result['severityLevels'] = self.severity_levels

        if self.status is not None:
            result['status'] = self.status

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertRuleId') is not None:
            self.alert_rule_id = m.get('alertRuleId')

        if m.get('bizSource') is not None:
            self.biz_source = m.get('bizSource')

        if m.get('datasourceType') is not None:
            self.datasource_type = m.get('datasourceType')

        if m.get('displayNameKeyWord') is not None:
            self.display_name_key_word = m.get('displayNameKeyWord')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('labelFilter') is not None:
            temp_model = main_models.AlertRuleLabelFilter()
            self.label_filter = temp_model.from_map(m.get('labelFilter'))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('notificationFilter') is not None:
            temp_model = main_models.AlertRuleNotificationFilter()
            self.notification_filter = temp_model.from_map(m.get('notificationFilter'))

        if m.get('notifyStrategyId') is not None:
            self.notify_strategy_id = m.get('notifyStrategyId')

        if m.get('observeResourceGlobalScope') is not None:
            self.observe_resource_global_scope = m.get('observeResourceGlobalScope')

        if m.get('observeResourceInstanceId') is not None:
            self.observe_resource_instance_id = m.get('observeResourceInstanceId')

        if m.get('observeResourceType') is not None:
            self.observe_resource_type = m.get('observeResourceType')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('partitionKey') is not None:
            self.partition_key = m.get('partitionKey')

        if m.get('severityLevels') is not None:
            self.severity_levels = m.get('severityLevels')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

