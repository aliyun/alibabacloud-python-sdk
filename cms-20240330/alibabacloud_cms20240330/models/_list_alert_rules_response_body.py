# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListAlertRulesResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListAlertRulesResponseBodyData] = None,
        max_results: int = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of alert rules that meet the query conditions.
        self.data = data
        # The maximum number of results to return.
        self.max_results = max_results
        # The pagination token.
        self.next_token = next_token
        # The page number. Default value: 1.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total number of alert rules that meet the conditions.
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

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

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
                temp_model = main_models.ListAlertRulesResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListAlertRulesResponseBodyData(DaraModel):
    def __init__(
        self,
        alert_rule_id: str = None,
        annotations: Dict[str, str] = None,
        biz_source: str = None,
        condition: main_models.AlertRuleCondition = None,
        created_by: str = None,
        datasource: main_models.AlertRuleDataSource = None,
        datasource_type: str = None,
        display_name: str = None,
        enabled: bool = None,
        gmt_create: int = None,
        gmt_modified: int = None,
        interval: int = None,
        labels: Dict[str, str] = None,
        level: str = None,
        message: str = None,
        observe_resource_global_scope: bool = None,
        observe_resource_list: str = None,
        observe_resource_type: str = None,
        query: main_models.AlertRuleQuery = None,
        region_id: str = None,
        send: main_models.AlertRuleSend = None,
        severity_flags: int = None,
        status: str = None,
        workspace: str = None,
    ):
        # The unique ID of the alert rule.
        self.alert_rule_id = alert_rule_id
        # The annotations.
        self.annotations = annotations
        # The business source, which indicates the monitoring type and serves as the business source identifier for the rule.
        self.biz_source = biz_source
        # The alert condition.
        self.condition = condition
        # A read-only property that indicates the caller who created the rule if it was not manually created by a user, such as rules from automatic creation in the integration center.
        self.created_by = created_by
        # The datasource config.
        self.datasource = datasource
        # The data source type of the alert rule, which is the same as datasource.type. Examples include CMS_BASIC_DS for the CloudMonitor basic monitoring data source and PROMETHEUS_DS for the Prometheus data source.
        self.datasource_type = datasource_type
        # The display name.
        self.display_name = display_name
        # Specifies whether the alert rule is enabled.
        self.enabled = enabled
        # The creation time.
        self.gmt_create = gmt_create
        # The modification time.
        self.gmt_modified = gmt_modified
        # The alert check interval, in seconds.
        self.interval = interval
        # The labels of the alert rule, which are active and can be used to filter rules or alert events generated by this rule.
        self.labels = labels
        # The alert level.
        self.level = level
        # The notification message content of the alert rule.
        self.message = message
        # Specifies whether the alert rule applies to all resources of the specified type in the account and region. A value of true indicates a global scope, and false indicates a non-global scope. This field does not indicate whether the rule is enabled; the enabled status is represented by the enabled field.
        self.observe_resource_global_scope = observe_resource_global_scope
        # The list of monitored resource IDs associated with the alert rule, represented as a comma-separated string rather than a JSON array. Depending on the resource type, this may include APM service IDs, instance IDs, monitoring task IDs, bucket names, or group IDs.
        self.observe_resource_list = observe_resource_list
        # The monitored resource or entity type associated with the alert rule, such as acs.ecs.instance for ECS instances or apm.service for APM services.
        self.observe_resource_type = observe_resource_type
        # The alert query configuration.
        self.query = query
        # The region ID.
        self.region_id = region_id
        # The alert sending configuration.
        self.send = send
        # The bitmap of alert severity levels configured for the rule, not a single level number or the currently triggered level. CRITICAL, ERROR, WARNING, and INFO correspond to bit values 1, 2, 4, and 8, respectively. Multiple levels are combined using bitwise OR. For example, 3 indicates that both CRITICAL and ERROR are configured. The levels are preferentially extracted from the alert condition; if unavailable, the outermost level of the rule is used.
        self.severity_flags = severity_flags
        # The current alert status of the rule.
        self.status = status
        # The workspace identifier to which the alert rule belongs. The business source is represented by bizSource, which is different from the workspace.
        self.workspace = workspace

    def validate(self):
        if self.condition:
            self.condition.validate()
        if self.datasource:
            self.datasource.validate()
        if self.query:
            self.query.validate()
        if self.send:
            self.send.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_rule_id is not None:
            result['alertRuleId'] = self.alert_rule_id

        if self.annotations is not None:
            result['annotations'] = self.annotations

        if self.biz_source is not None:
            result['bizSource'] = self.biz_source

        if self.condition is not None:
            result['condition'] = self.condition.to_map()

        if self.created_by is not None:
            result['createdBy'] = self.created_by

        if self.datasource is not None:
            result['datasource'] = self.datasource.to_map()

        if self.datasource_type is not None:
            result['datasourceType'] = self.datasource_type

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.gmt_create is not None:
            result['gmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['gmtModified'] = self.gmt_modified

        if self.interval is not None:
            result['interval'] = self.interval

        if self.labels is not None:
            result['labels'] = self.labels

        if self.level is not None:
            result['level'] = self.level

        if self.message is not None:
            result['message'] = self.message

        if self.observe_resource_global_scope is not None:
            result['observeResourceGlobalScope'] = self.observe_resource_global_scope

        if self.observe_resource_list is not None:
            result['observeResourceList'] = self.observe_resource_list

        if self.observe_resource_type is not None:
            result['observeResourceType'] = self.observe_resource_type

        if self.query is not None:
            result['query'] = self.query.to_map()

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.send is not None:
            result['send'] = self.send.to_map()

        if self.severity_flags is not None:
            result['severityFlags'] = self.severity_flags

        if self.status is not None:
            result['status'] = self.status

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertRuleId') is not None:
            self.alert_rule_id = m.get('alertRuleId')

        if m.get('annotations') is not None:
            self.annotations = m.get('annotations')

        if m.get('bizSource') is not None:
            self.biz_source = m.get('bizSource')

        if m.get('condition') is not None:
            temp_model = main_models.AlertRuleCondition()
            self.condition = temp_model.from_map(m.get('condition'))

        if m.get('createdBy') is not None:
            self.created_by = m.get('createdBy')

        if m.get('datasource') is not None:
            temp_model = main_models.AlertRuleDataSource()
            self.datasource = temp_model.from_map(m.get('datasource'))

        if m.get('datasourceType') is not None:
            self.datasource_type = m.get('datasourceType')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('gmtCreate') is not None:
            self.gmt_create = m.get('gmtCreate')

        if m.get('gmtModified') is not None:
            self.gmt_modified = m.get('gmtModified')

        if m.get('interval') is not None:
            self.interval = m.get('interval')

        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('level') is not None:
            self.level = m.get('level')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('observeResourceGlobalScope') is not None:
            self.observe_resource_global_scope = m.get('observeResourceGlobalScope')

        if m.get('observeResourceList') is not None:
            self.observe_resource_list = m.get('observeResourceList')

        if m.get('observeResourceType') is not None:
            self.observe_resource_type = m.get('observeResourceType')

        if m.get('query') is not None:
            temp_model = main_models.AlertRuleQuery()
            self.query = temp_model.from_map(m.get('query'))

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('send') is not None:
            temp_model = main_models.AlertRuleSend()
            self.send = temp_model.from_map(m.get('send'))

        if m.get('severityFlags') is not None:
            self.severity_flags = m.get('severityFlags')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

