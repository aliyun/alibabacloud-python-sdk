# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class CountAlertHistoriesByTimeRequest(DaraModel):
    def __init__(
        self,
        alert_rule_id: str = None,
        biz_source: str = None,
        display_name_key_word: str = None,
        instance_key: str = None,
        interval: int = None,
        label_filter: main_models.AlertRuleLabelFilter = None,
        latest_level: str = None,
        max_level: str = None,
        notification_filter: main_models.AlertRuleNotificationFilter = None,
        observe_resource_global_scope: bool = None,
        observe_resource_instance_id: str = None,
        observe_resource_type: str = None,
        start_time_from: int = None,
        start_time_to: int = None,
        status: str = None,
        sub_group_by_field: str = None,
        workspace: str = None,
    ):
        # The ID of the alert rule used to filter the history of a specific rule.
        self.alert_rule_id = alert_rule_id
        # The business source, such as CI for CloudInsight.
        self.biz_source = biz_source
        # The keyword used to filter the display name of the alert rule.
        self.display_name_key_word = display_name_key_word
        # The unique identifier of the alert object.
        self.instance_key = instance_key
        # The statistical time interval, in seconds. Default value: 300.
        self.interval = interval
        # The label filter conditions.
        self.label_filter = label_filter
        # The latest alert level of the alert records.
        self.latest_level = latest_level
        # The maximum alert level of the alert records.
        self.max_level = max_level
        # The filter used for the alert rule list. Only rules that contain at least one Notification Recipient specified in notifyTargets are included in the result list.
        self.notification_filter = notification_filter
        # The filtering method for the monitored resource scope. If you set this parameter to `true`, only alert records in the global monitoring scope are counted, and instance IDs are ignored. If you set this parameter to `false`, alert records are filtered by instance ID. In this case, you must also specify `observeResourceInstanceId`. Alert records triggered by global rules that meet the instance conditions are also counted.
        self.observe_resource_global_scope = observe_resource_global_scope
        # The ID of the monitored resource instance used to filter the alert history. Separate multiple IDs with commas (,). The system matches any of the specified instances. When you specify instance IDs, you must explicitly specify `observeResourceGlobalScope`. If `observeResourceGlobalScope` is set to `false`, the system filters by instance. If it is set to `true`, the system ignores the instance IDs.
        self.observe_resource_instance_id = observe_resource_instance_id
        # The identifier of the monitored resource type used to filter the alert history. For example, `apm.service` indicates the application monitoring service.
        self.observe_resource_type = observe_resource_type
        # The start timestamp of the alert start time range, in milliseconds. Example: 1739866071668. If you do not specify this parameter, the default value is the time one hour ago.
        self.start_time_from = start_time_from
        # The end timestamp of the alert start time range, in milliseconds. Example: 1739866071668. If you do not specify this parameter, the default value is the current time.
        self.start_time_to = start_time_to
        # The status used to filter the alert history.
        self.status = status
        # The name of the sub-grouping query field. If you specify this parameter, you can group and count the results by this field.
        self.sub_group_by_field = sub_group_by_field
        # The name of the workspace.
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

        if self.display_name_key_word is not None:
            result['displayNameKeyWord'] = self.display_name_key_word

        if self.instance_key is not None:
            result['instanceKey'] = self.instance_key

        if self.interval is not None:
            result['interval'] = self.interval

        if self.label_filter is not None:
            result['labelFilter'] = self.label_filter.to_map()

        if self.latest_level is not None:
            result['latestLevel'] = self.latest_level

        if self.max_level is not None:
            result['maxLevel'] = self.max_level

        if self.notification_filter is not None:
            result['notificationFilter'] = self.notification_filter.to_map()

        if self.observe_resource_global_scope is not None:
            result['observeResourceGlobalScope'] = self.observe_resource_global_scope

        if self.observe_resource_instance_id is not None:
            result['observeResourceInstanceId'] = self.observe_resource_instance_id

        if self.observe_resource_type is not None:
            result['observeResourceType'] = self.observe_resource_type

        if self.start_time_from is not None:
            result['startTimeFrom'] = self.start_time_from

        if self.start_time_to is not None:
            result['startTimeTo'] = self.start_time_to

        if self.status is not None:
            result['status'] = self.status

        if self.sub_group_by_field is not None:
            result['subGroupByField'] = self.sub_group_by_field

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertRuleId') is not None:
            self.alert_rule_id = m.get('alertRuleId')

        if m.get('bizSource') is not None:
            self.biz_source = m.get('bizSource')

        if m.get('displayNameKeyWord') is not None:
            self.display_name_key_word = m.get('displayNameKeyWord')

        if m.get('instanceKey') is not None:
            self.instance_key = m.get('instanceKey')

        if m.get('interval') is not None:
            self.interval = m.get('interval')

        if m.get('labelFilter') is not None:
            temp_model = main_models.AlertRuleLabelFilter()
            self.label_filter = temp_model.from_map(m.get('labelFilter'))

        if m.get('latestLevel') is not None:
            self.latest_level = m.get('latestLevel')

        if m.get('maxLevel') is not None:
            self.max_level = m.get('maxLevel')

        if m.get('notificationFilter') is not None:
            temp_model = main_models.AlertRuleNotificationFilter()
            self.notification_filter = temp_model.from_map(m.get('notificationFilter'))

        if m.get('observeResourceGlobalScope') is not None:
            self.observe_resource_global_scope = m.get('observeResourceGlobalScope')

        if m.get('observeResourceInstanceId') is not None:
            self.observe_resource_instance_id = m.get('observeResourceInstanceId')

        if m.get('observeResourceType') is not None:
            self.observe_resource_type = m.get('observeResourceType')

        if m.get('startTimeFrom') is not None:
            self.start_time_from = m.get('startTimeFrom')

        if m.get('startTimeTo') is not None:
            self.start_time_to = m.get('startTimeTo')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('subGroupByField') is not None:
            self.sub_group_by_field = m.get('subGroupByField')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

