# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class BatchCreateDerivedIndexesRequest(DaraModel):
    def __init__(
        self,
        command: main_models.BatchCreateDerivedIndexesRequestCommand = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # Required. The JSON object. The following example uses a common atomic metric and a business condition to calculate statistics across the entire table. Example: {"Items":[{"Name":"paid_amount_1d","DisplayName":"Payment amount in the last day","AtomicIndexId":501,"StatPeriodId":601,"Parents":[{"AtomicIndexId":501,"BizConditionId":701}]}]}. Replace the IDs, names, and expressions in the example with actual values.
        # 
        # This parameter is required.
        self.command = command
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator.
        self.op_user_id = op_user_id
        # Required. The positive integer ID of the target project. In Basic mode, operations are performed in the production environment. In Standard mode, operations are performed in the development environment. You do not need to pass the Env parameter.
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
            temp_model = main_models.BatchCreateDerivedIndexesRequestCommand()
            self.command = temp_model.from_map(m.get('Command'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

class BatchCreateDerivedIndexesRequestCommand(DaraModel):
    def __init__(
        self,
        items: List[main_models.BatchCreateDerivedIndexesRequestCommandItems] = None,
    ):
        # Required. The non-empty array of derived metric definitions. The array cannot contain null values. All items are written to the same project. Each item independently selects an atomic metric and a statistical period. The data type inherits the data type of the selected atomic metric. The results correspond to the input by array index.
        # 
        # This parameter is required.
        self.items = items

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.BatchCreateDerivedIndexesRequestCommandItems()
                self.items.append(temp_model.from_map(k1))

        return self

class BatchCreateDerivedIndexesRequestCommandItems(DaraModel):
    def __init__(
        self,
        atomic_index_id: int = None,
        description: str = None,
        display_name: str = None,
        metric_definition: str = None,
        name: str = None,
        parents: List[main_models.BatchCreateDerivedIndexesRequestCommandItemsParents] = None,
        stat_period_id: int = None,
    ):
        # Required. The ID of the submitted atomic metric to be calculated for this item. It must be consistent with the input parameter of GetDerivedIndexOptions. You can select a native or derived atomic metric.
        # 
        # This parameter is required.
        self.atomic_index_id = atomic_index_id
        # Optional. The business meaning of the metric.
        self.description = description
        # Required. The non-empty Chinese display name. It is used for display in the product console and for name-based search.
        # 
        # This parameter is required.
        self.display_name = display_name
        # Optional. The business definition description of the metric, such as "Calculated based on the actual payment amount of orders, excluding refunds". It is not used to execute calculations.
        self.metric_definition = metric_definition
        # Required. The full English name. Each derived metric must be named individually. Use different names within the same batch.
        # 
        # This parameter is required.
        self.name = name
        # Optional. The parent items. If omitted or set to [], it indicates full-table statistics without conditions. Fill in the items separately according to the sources returned by GetDerivedIndexOptions. When selecting dimensions, the dimension IDs and role sets of all sources must be consistent, but the statistical paths can be different.
        self.parents = parents
        # Required. The statistical period ID obtained from ListStatPeriods. It must be consistent with the period used to query candidate configurations for this item. Do not pass enumeration names such as DAY.
        # 
        # This parameter is required.
        self.stat_period_id = stat_period_id

    def validate(self):
        if self.parents:
            for v1 in self.parents:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.atomic_index_id is not None:
            result['AtomicIndexId'] = self.atomic_index_id

        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.metric_definition is not None:
            result['MetricDefinition'] = self.metric_definition

        if self.name is not None:
            result['Name'] = self.name

        result['Parents'] = []
        if self.parents is not None:
            for k1 in self.parents:
                result['Parents'].append(k1.to_map() if k1 else None)

        if self.stat_period_id is not None:
            result['StatPeriodId'] = self.stat_period_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AtomicIndexId') is not None:
            self.atomic_index_id = m.get('AtomicIndexId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('MetricDefinition') is not None:
            self.metric_definition = m.get('MetricDefinition')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.parents = []
        if m.get('Parents') is not None:
            for k1 in m.get('Parents'):
                temp_model = main_models.BatchCreateDerivedIndexesRequestCommandItemsParents()
                self.parents.append(temp_model.from_map(k1))

        if m.get('StatPeriodId') is not None:
            self.stat_period_id = m.get('StatPeriodId')

        return self

class BatchCreateDerivedIndexesRequestCommandItemsParents(DaraModel):
    def __init__(
        self,
        atomic_index_id: int = None,
        biz_condition_id: int = None,
        dimensions: List[main_models.BatchCreateDerivedIndexesRequestCommandItemsParentsDimensions] = None,
    ):
        # Required for each source. The corresponding Parents[].AtomicIndexId returned by GetDerivedIndexOptions. The same source can only appear once. For derived atomic metrics, you must specify the actual source IDs separately.
        # 
        # This parameter is required.
        self.atomic_index_id = atomic_index_id
        # Optional. The business condition ID. You can select at most one business condition for each source. You can only use the BizConditionId from the BizConditions list of the same source. If omitted, no condition is applied to the source.
        self.biz_condition_id = biz_condition_id
        # Optional. The dimensions. If omitted or set to [], it indicates that this source is not divided by dimension. For multiple sources, you must select the same combination of dimensions and roles. The same dimension and role cannot be repeated.
        self.dimensions = dimensions

    def validate(self):
        if self.dimensions:
            for v1 in self.dimensions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.atomic_index_id is not None:
            result['AtomicIndexId'] = self.atomic_index_id

        if self.biz_condition_id is not None:
            result['BizConditionId'] = self.biz_condition_id

        result['Dimensions'] = []
        if self.dimensions is not None:
            for k1 in self.dimensions:
                result['Dimensions'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AtomicIndexId') is not None:
            self.atomic_index_id = m.get('AtomicIndexId')

        if m.get('BizConditionId') is not None:
            self.biz_condition_id = m.get('BizConditionId')

        self.dimensions = []
        if m.get('Dimensions') is not None:
            for k1 in m.get('Dimensions'):
                temp_model = main_models.BatchCreateDerivedIndexesRequestCommandItemsParentsDimensions()
                self.dimensions.append(temp_model.from_map(k1))

        return self

class BatchCreateDerivedIndexesRequestCommandItemsParentsDimensions(DaraModel):
    def __init__(
        self,
        model_id: int = None,
        path: str = None,
        role: str = None,
    ):
        # Required for each dimension. The dimension table ID, which is obtained from Dimensions[].ModelId of the current source.
        # 
        # This parameter is required.
        self.model_id = model_id
        # Optional. The path. Copy Paths[].Path from the source as is. This parameter is required only when the path cannot be uniquely determined by ModelId and Role. Do not concatenate the path manually.
        self.path = path
        # Optional. The role. Use the original value of the corresponding Paths[].Role. Pass this parameter to eliminate ambiguity when a dimension has multiple roles. You cannot use the Chinese name of the role.
        self.role = role

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.path is not None:
            result['Path'] = self.path

        if self.role is not None:
            result['Role'] = self.role

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('Role') is not None:
            self.role = m.get('Role')

        return self

