# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class UpdateDerivedIndexRequest(DaraModel):
    def __init__(
        self,
        command: main_models.UpdateDerivedIndexRequestCommand = None,
        derived_index_id: int = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # Required. Pass this parameter as a JSON object. Specify at least one field to modify. Unspecified fields retain their original values. Example: {"MetricDefinition":"Statistics by actual paid amount"}. Replace the IDs, names, and expressions in the example with actual values.
        # 
        # This parameter is required.
        self.command = command
        # Required. The ID of a single automatically calculated derived metric. Obtain this value from Data.Items[].DerivedIndexId in the response of BatchCreateDerivedIndexes or from ListDerivedIndex.
        # 
        # This parameter is required.
        self.derived_index_id = derived_index_id
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator.
        self.op_user_id = op_user_id
        # Required. The positive integer ID of the target project. In basic mode, operations are performed in the production environment. In standard mode, operations are performed in the development environment. You do not need to specify the Env parameter.
        # 
        # This parameter is required.
        self.project_id = project_id

    def validate(self):
        if self.command:
            self.command.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.command is not None:
            result['Command'] = self.command.to_map()

        if self.derived_index_id is not None:
            result['DerivedIndexId'] = self.derived_index_id

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Command') is not None:
            temp_model = main_models.UpdateDerivedIndexRequestCommand()
            self.command = temp_model.from_map(m.get('Command'))

        if m.get('DerivedIndexId') is not None:
            self.derived_index_id = m.get('DerivedIndexId')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

class UpdateDerivedIndexRequestCommand(DaraModel):
    def __init__(
        self,
        description: str = None,
        display_name: str = None,
        metric_definition: str = None,
        parents: List[main_models.UpdateDerivedIndexRequestCommandParents] = None,
        schedule: main_models.UpdateDerivedIndexRequestCommandSchedule = None,
    ):
        # Optional. The business meaning of the metric. If omitted, the current description is retained. Maximum length: 1,000 characters.
        self.description = description
        # Optional. The new Chinese name. If you only modify the Chinese name, you must still provide other required parameters. Maximum length: 128 characters.
        self.display_name = display_name
        # Optional. The business definition of the metric, such as "Statistics by actual paid amount of orders, excluding refunds". This field is not used for calculation. Maximum length: 1,000 characters.
        self.metric_definition = metric_definition
        # Optional. If omitted, the original filters are retained. If provided, it replaces the filters for all sources. An empty array [] clears all filters, and sources not listed will also have their filters cleared. This does not change dimensions and statistical paths.
        self.parents = parents
        # Optional. Updates the existing scheduling configuration as needed. Omitted sub-fields retain their original values. You must provide at least one scheduling field to modify the schedule.
        self.schedule = schedule

    def validate(self):
        if self.parents:
            for v1 in self.parents:
                 if v1:
                    v1.validate()
        if self.schedule:
            self.schedule.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.metric_definition is not None:
            result['MetricDefinition'] = self.metric_definition

        result['Parents'] = []
        if self.parents is not None:
            for k1 in self.parents:
                result['Parents'].append(k1.to_map() if k1 else None)

        if self.schedule is not None:
            result['Schedule'] = self.schedule.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('MetricDefinition') is not None:
            self.metric_definition = m.get('MetricDefinition')

        self.parents = []
        if m.get('Parents') is not None:
            for k1 in m.get('Parents'):
                temp_model = main_models.UpdateDerivedIndexRequestCommandParents()
                self.parents.append(temp_model.from_map(k1))

        if m.get('Schedule') is not None:
            temp_model = main_models.UpdateDerivedIndexRequestCommandSchedule()
            self.schedule = temp_model.from_map(m.get('Schedule'))

        return self

class UpdateDerivedIndexRequestCommandSchedule(DaraModel):
    def __init__(
        self,
        cron_expression: str = None,
        schedule_interval_type: str = None,
    ):
        # Optional. The cron expression for scheduling the derived metric. It must match the scheduling period set in this request. If the period is not modified, it must match the original period. If omitted, the original expression is retained.
        self.cron_expression = cron_expression
        # Optional. The scheduling period of the derived metric. Valid values:
        # - DAILY: Daily.
        # - HOURLY: Hourly.
        # - MINUTELY: Minutely.
        # When adjusting the period, you must also provide a CronExpression that matches the new period. If omitted, the original period is retained.
        self.schedule_interval_type = schedule_interval_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cron_expression is not None:
            result['CronExpression'] = self.cron_expression

        if self.schedule_interval_type is not None:
            result['ScheduleIntervalType'] = self.schedule_interval_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CronExpression') is not None:
            self.cron_expression = m.get('CronExpression')

        if m.get('ScheduleIntervalType') is not None:
            self.schedule_interval_type = m.get('ScheduleIntervalType')

        return self

class UpdateDerivedIndexRequestCommandParents(DaraModel):
    def __init__(
        self,
        atomic_index_id: int = None,
        biz_condition_id: int = None,
    ):
        # Required for each source. Pass the corresponding Parents[].AtomicIndexId returned by GetDerivedIndexOptions. Each source can appear only once. For derived atomic metrics, you must specify the actual source IDs separately.
        # 
        # This parameter is required.
        self.atomic_index_id = atomic_index_id
        # You can select at most one business filter for each source. You can only use a BizConditionId from the BizConditions list of the same source. If Parents is provided, leaving this field empty or omitting the source clears its original filter.
        self.biz_condition_id = biz_condition_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.atomic_index_id is not None:
            result['AtomicIndexId'] = self.atomic_index_id

        if self.biz_condition_id is not None:
            result['BizConditionId'] = self.biz_condition_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AtomicIndexId') is not None:
            self.atomic_index_id = m.get('AtomicIndexId')

        if m.get('BizConditionId') is not None:
            self.biz_condition_id = m.get('BizConditionId')

        return self

