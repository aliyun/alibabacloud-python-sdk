# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ManageAlertRulesUnifiedActionInput(DaraModel):
    def __init__(
        self,
        action: str = None,
        action_integration_config: main_models.ActionIntegrationConfig = None,
        annotations: Dict[str, str] = None,
        arms_integration_config: main_models.ArmsIntegrationConfig = None,
        biz_source: str = None,
        condition_config: main_models.ConditionConfigUnified = None,
        content_template: str = None,
        datasource_config: main_models.DatasourceConfigUnified = None,
        display_name: str = None,
        drill_eval_time: int = None,
        drill_mode: str = None,
        drill_time_range: main_models.ManageAlertRulesUnifiedActionInputDrillTimeRange = None,
        enabled: bool = None,
        labels: Dict[str, str] = None,
        notify_config: main_models.NotifyConfigUnified = None,
        observe_resource_config: main_models.ObserveResourceConfig = None,
        observe_resource_instance_id: str = None,
        observe_resource_type: str = None,
        query_config: main_models.QueryConfigUnified = None,
        rca_config: main_models.AlertRuleRcaConfig = None,
        region_id: str = None,
        schedule_config: main_models.ScheduleConfigUnified = None,
        uuid: str = None,
        uuid_list: List[str] = None,
        workspace: str = None,
    ):
        # The operation type.
        # 
        # This parameter is required.
        self.action = action
        # The action integration configuration.
        self.action_integration_config = action_integration_config
        # The annotations.
        self.annotations = annotations
        # The ARMS integration configuration.
        self.arms_integration_config = arms_integration_config
        # The business source. This parameter is optional. Valid values include managed_service_for_prometheus, umodel, application_insights, cloud_monitoring, and sls. Specify this parameter as needed for CREATE, UPDATE, and PATCH operations.
        self.biz_source = biz_source
        # The aggregated condition configuration.
        self.condition_config = condition_config
        # The content template.
        self.content_template = content_template
        # The aggregated data source configuration.
        self.datasource_config = datasource_config
        # The display name.
        self.display_name = display_name
        # The alert drill time, specified as a UNIX timestamp in milliseconds. This parameter is required by the backend when drillMode is set to ONE_SHOT. The time cannot be later than the current time and cannot be more than 90 days before the current time.
        self.drill_eval_time = drill_eval_time
        # The alert drill mode. This parameter is required by the backend when action is set to DRILL_ALERT. Valid values: ONE_SHOT: specifies a single point in time to simulate a complete lifecycle, generating three events: OCCURRED, PERSISTENT, and RECOVERED. TIME_TRAVEL: specifies a time range to simulate the lifecycle in multiple rounds based on the rule scheduling interval, generating events from OCCURRED to PERSISTENT and finally RECOVERED.
        self.drill_mode = drill_mode
        # The time range for the alert drill, specified as UNIX timestamps in milliseconds. This parameter is required by the backend when drillMode is set to TIME_TRAVEL. The endTime must be later than the startTime and cannot be later than the current time. The duration between endTime and startTime cannot exceed 1 hour. Otherwise, the backend returns a 400 error. The drill is simulated in multiple rounds based on the rule scheduling interval, with a maximum of 500 rounds. If the number of rounds exceeds 500, the backend returns a 400 error.
        self.drill_time_range = drill_time_range
        # Specifies whether the rule is enabled.
        self.enabled = enabled
        # The labels.
        self.labels = labels
        # The aggregated notification configuration.
        self.notify_config = notify_config
        # The observability resource configuration.
        self.observe_resource_config = observe_resource_config
        # **[Deprecated]** The ID of the monitored object instance. For new integrations, use observeResourceConfig.resources instead. This parameter is retained only for compatibility with legacy SDKs.
        self.observe_resource_instance_id = observe_resource_instance_id
        # **[Deprecated]** The resource type of the monitored object. For new integrations, use observeResourceConfig.entityType instead. This parameter is retained only for compatibility with legacy SDKs.
        self.observe_resource_type = observe_resource_type
        # The aggregated query configuration.
        self.query_config = query_config
        # The root cause analysis (RCA) configuration. This parameter is optional. Specify this parameter as needed for CREATE, UPDATE, and PATCH operations.
        self.rca_config = rca_config
        # The region ID. This parameter aligns with V1 AlertRule.regionId. If this parameter is not provided, the callerRegionId of the gateway is used.
        self.region_id = region_id
        # The aggregated schedule configuration.
        self.schedule_config = schedule_config
        # The UUID of the rule. This parameter is required for UPDATE and PATCH operations.
        self.uuid = uuid
        # The list of UUIDs of the rules to be deleted. This parameter is used for the BATCH_DELETE operation.
        self.uuid_list = uuid_list
        # The workspace. This parameter is used for operations such as CREATE and UPDATE.
        self.workspace = workspace

    def validate(self):
        if self.action_integration_config:
            self.action_integration_config.validate()
        if self.arms_integration_config:
            self.arms_integration_config.validate()
        if self.condition_config:
            self.condition_config.validate()
        if self.datasource_config:
            self.datasource_config.validate()
        if self.drill_time_range:
            self.drill_time_range.validate()
        if self.notify_config:
            self.notify_config.validate()
        if self.observe_resource_config:
            self.observe_resource_config.validate()
        if self.query_config:
            self.query_config.validate()
        if self.rca_config:
            self.rca_config.validate()
        if self.schedule_config:
            self.schedule_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['action'] = self.action

        if self.action_integration_config is not None:
            result['actionIntegrationConfig'] = self.action_integration_config.to_map()

        if self.annotations is not None:
            result['annotations'] = self.annotations

        if self.arms_integration_config is not None:
            result['armsIntegrationConfig'] = self.arms_integration_config.to_map()

        if self.biz_source is not None:
            result['bizSource'] = self.biz_source

        if self.condition_config is not None:
            result['conditionConfig'] = self.condition_config.to_map()

        if self.content_template is not None:
            result['contentTemplate'] = self.content_template

        if self.datasource_config is not None:
            result['datasourceConfig'] = self.datasource_config.to_map()

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.drill_eval_time is not None:
            result['drillEvalTime'] = self.drill_eval_time

        if self.drill_mode is not None:
            result['drillMode'] = self.drill_mode

        if self.drill_time_range is not None:
            result['drillTimeRange'] = self.drill_time_range.to_map()

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.labels is not None:
            result['labels'] = self.labels

        if self.notify_config is not None:
            result['notifyConfig'] = self.notify_config.to_map()

        if self.observe_resource_config is not None:
            result['observeResourceConfig'] = self.observe_resource_config.to_map()

        if self.observe_resource_instance_id is not None:
            result['observeResourceInstanceId'] = self.observe_resource_instance_id

        if self.observe_resource_type is not None:
            result['observeResourceType'] = self.observe_resource_type

        if self.query_config is not None:
            result['queryConfig'] = self.query_config.to_map()

        if self.rca_config is not None:
            result['rcaConfig'] = self.rca_config.to_map()

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.schedule_config is not None:
            result['scheduleConfig'] = self.schedule_config.to_map()

        if self.uuid is not None:
            result['uuid'] = self.uuid

        if self.uuid_list is not None:
            result['uuidList'] = self.uuid_list

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')

        if m.get('actionIntegrationConfig') is not None:
            temp_model = main_models.ActionIntegrationConfig()
            self.action_integration_config = temp_model.from_map(m.get('actionIntegrationConfig'))

        if m.get('annotations') is not None:
            self.annotations = m.get('annotations')

        if m.get('armsIntegrationConfig') is not None:
            temp_model = main_models.ArmsIntegrationConfig()
            self.arms_integration_config = temp_model.from_map(m.get('armsIntegrationConfig'))

        if m.get('bizSource') is not None:
            self.biz_source = m.get('bizSource')

        if m.get('conditionConfig') is not None:
            temp_model = main_models.ConditionConfigUnified()
            self.condition_config = temp_model.from_map(m.get('conditionConfig'))

        if m.get('contentTemplate') is not None:
            self.content_template = m.get('contentTemplate')

        if m.get('datasourceConfig') is not None:
            temp_model = main_models.DatasourceConfigUnified()
            self.datasource_config = temp_model.from_map(m.get('datasourceConfig'))

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('drillEvalTime') is not None:
            self.drill_eval_time = m.get('drillEvalTime')

        if m.get('drillMode') is not None:
            self.drill_mode = m.get('drillMode')

        if m.get('drillTimeRange') is not None:
            temp_model = main_models.ManageAlertRulesUnifiedActionInputDrillTimeRange()
            self.drill_time_range = temp_model.from_map(m.get('drillTimeRange'))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('notifyConfig') is not None:
            temp_model = main_models.NotifyConfigUnified()
            self.notify_config = temp_model.from_map(m.get('notifyConfig'))

        if m.get('observeResourceConfig') is not None:
            temp_model = main_models.ObserveResourceConfig()
            self.observe_resource_config = temp_model.from_map(m.get('observeResourceConfig'))

        if m.get('observeResourceInstanceId') is not None:
            self.observe_resource_instance_id = m.get('observeResourceInstanceId')

        if m.get('observeResourceType') is not None:
            self.observe_resource_type = m.get('observeResourceType')

        if m.get('queryConfig') is not None:
            temp_model = main_models.QueryConfigUnified()
            self.query_config = temp_model.from_map(m.get('queryConfig'))

        if m.get('rcaConfig') is not None:
            temp_model = main_models.AlertRuleRcaConfig()
            self.rca_config = temp_model.from_map(m.get('rcaConfig'))

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('scheduleConfig') is not None:
            temp_model = main_models.ScheduleConfigUnified()
            self.schedule_config = temp_model.from_map(m.get('scheduleConfig'))

        if m.get('uuid') is not None:
            self.uuid = m.get('uuid')

        if m.get('uuidList') is not None:
            self.uuid_list = m.get('uuidList')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class ManageAlertRulesUnifiedActionInputDrillTimeRange(DaraModel):
    def __init__(
        self,
        end_time: int = None,
        start_time: int = None,
    ):
        # The end time of the drill, specified as a UNIX timestamp in milliseconds. The end time must be later than the start time, and the duration between the start time and the end time cannot exceed 1 hour.
        self.end_time = end_time
        # The start time of the drill, specified as a UNIX timestamp in milliseconds.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.start_time is not None:
            result['startTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        return self

