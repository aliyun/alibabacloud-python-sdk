# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CountAlertRulesByFieldsShrinkRequest(DaraModel):
    def __init__(
        self,
        biz_source: str = None,
        datasource_type: str = None,
        display_name_key_word: str = None,
        enabled: bool = None,
        field_list_shrink: str = None,
        label_filter_shrink: str = None,
        notification_filter_shrink: str = None,
        observe_resource_global_scope: bool = None,
        observe_resource_instance_id: str = None,
        observe_resource_type: str = None,
        severity_levels: str = None,
        status: str = None,
        workspace: str = None,
    ):
        # The business source, which is the monitoring type. The valid values are the same as the app codes in CloudMonitor 2.0.
        self.biz_source = biz_source
        # Filters alert rules by data source type. For example, `ENTITY_DS` indicates an entity data source.
        self.datasource_type = datasource_type
        # The keyword contained in the display name of the rule.
        self.display_name_key_word = display_name_key_word
        # Specifies whether the rule is enabled.
        self.enabled = enabled
        # The names of the fields used for aggregation. Valid values: status, level, workspace, enabled, and bizSource.
        self.field_list_shrink = field_list_shrink
        # The filter condition for rule tags.
        self.label_filter_shrink = label_filter_shrink
        # The filter list for notification recipients.
        self.notification_filter_shrink = notification_filter_shrink
        # Filters alert rules by the scope of monitored resources. A value of `true` includes only rules that monitor all resources. A value of `false` includes only rules that monitor specific resources, and you must also specify observeResourceInstanceId. If observeResourceInstanceId is specified, this parameter is processed as `false`.
        self.observe_resource_global_scope = observe_resource_global_scope
        # Filters alert rules by resource instance ID. If specified, only rules that do not monitor all resources and include this ID in the monitored resource list are included in the statistics.
        self.observe_resource_instance_id = observe_resource_instance_id
        # Filters alert rules by the type of monitored resources. For example, `acs.polardb.cluster` indicates a PolarDB cluster.
        self.observe_resource_type = observe_resource_type
        # Filters alert rules by the configured severity levels. Valid values: `CRITICAL`, `ERROR`, `WARNING`, and `INFO`. Separate multiple levels with commas (`,`). Rules that match any of the specified levels are included in the statistics.
        self.severity_levels = severity_levels
        # The status used to filter alert rules. Valid values: OK, ALARM, and NODATA.
        self.status = status
        # The name of the workspace.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_source is not None:
            result['bizSource'] = self.biz_source

        if self.datasource_type is not None:
            result['datasourceType'] = self.datasource_type

        if self.display_name_key_word is not None:
            result['displayNameKeyWord'] = self.display_name_key_word

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.field_list_shrink is not None:
            result['fieldList'] = self.field_list_shrink

        if self.label_filter_shrink is not None:
            result['labelFilter'] = self.label_filter_shrink

        if self.notification_filter_shrink is not None:
            result['notificationFilter'] = self.notification_filter_shrink

        if self.observe_resource_global_scope is not None:
            result['observeResourceGlobalScope'] = self.observe_resource_global_scope

        if self.observe_resource_instance_id is not None:
            result['observeResourceInstanceId'] = self.observe_resource_instance_id

        if self.observe_resource_type is not None:
            result['observeResourceType'] = self.observe_resource_type

        if self.severity_levels is not None:
            result['severityLevels'] = self.severity_levels

        if self.status is not None:
            result['status'] = self.status

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizSource') is not None:
            self.biz_source = m.get('bizSource')

        if m.get('datasourceType') is not None:
            self.datasource_type = m.get('datasourceType')

        if m.get('displayNameKeyWord') is not None:
            self.display_name_key_word = m.get('displayNameKeyWord')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('fieldList') is not None:
            self.field_list_shrink = m.get('fieldList')

        if m.get('labelFilter') is not None:
            self.label_filter_shrink = m.get('labelFilter')

        if m.get('notificationFilter') is not None:
            self.notification_filter_shrink = m.get('notificationFilter')

        if m.get('observeResourceGlobalScope') is not None:
            self.observe_resource_global_scope = m.get('observeResourceGlobalScope')

        if m.get('observeResourceInstanceId') is not None:
            self.observe_resource_instance_id = m.get('observeResourceInstanceId')

        if m.get('observeResourceType') is not None:
            self.observe_resource_type = m.get('observeResourceType')

        if m.get('severityLevels') is not None:
            self.severity_levels = m.get('severityLevels')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

