# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class UpdateAtomicIndexRequest(DaraModel):
    def __init__(
        self,
        atomic_index_id: int = None,
        command: main_models.UpdateAtomicIndexRequestCommand = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # Required. The ID of the native atomic metric returned by CreateAtomicIndex.
        # 
        # This parameter is required.
        self.atomic_index_id = atomic_index_id
        # Required. Pass the value as a JSON object. Specify at least one item to be modified. Unpassed fields retain their original values. The following example uses an event fact table. Example: {"Logics":[{"ModelId":301,"Expression":"SUM(net_amount)","IsAccSum":true}]}. Replace the IDs, names, and expressions in the example with actual values.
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
        if self.atomic_index_id is not None:
            result['AtomicIndexId'] = self.atomic_index_id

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
        if m.get('AtomicIndexId') is not None:
            self.atomic_index_id = m.get('AtomicIndexId')

        if m.get('Command') is not None:
            temp_model = main_models.UpdateAtomicIndexRequestCommand()
            self.command = temp_model.from_map(m.get('Command'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

class UpdateAtomicIndexRequestCommand(DaraModel):
    def __init__(
        self,
        data_type: str = None,
        description: str = None,
        display_name: str = None,
        logics: List[main_models.UpdateAtomicIndexRequestCommandLogics] = None,
        metric_definition: str = None,
    ):
        # Optional. Cannot be blank if specified. The data type of the metric result, such as BIGINT or DOUBLE. It must match the calculation result and the project engine.
        self.data_type = data_type
        # Optional. The business meaning. If omitted, the current description is retained.
        self.description = description
        # Optional. The new Chinese name. If you only modify the Chinese name, you must still retain other required parameters.
        self.display_name = display_name
        # Optional. If omitted, the original value is retained. If provided, it must be non-empty and completely replace the logic for each time granularity. Configure each time granularity only once. You must specify IsAccSum for each item, including false.
        self.logics = logics
        # Optional. The business caliber description of the metric, such as "Statistics based on the actual paid amount of orders, excluding refunds". It is not used for calculation.
        self.metric_definition = metric_definition

    def validate(self):
        if self.logics:
            for v1 in self.logics:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_type is not None:
            result['DataType'] = self.data_type

        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        result['Logics'] = []
        if self.logics is not None:
            for k1 in self.logics:
                result['Logics'].append(k1.to_map() if k1 else None)

        if self.metric_definition is not None:
            result['MetricDefinition'] = self.metric_definition

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        self.logics = []
        if m.get('Logics') is not None:
            for k1 in m.get('Logics'):
                temp_model = main_models.UpdateAtomicIndexRequestCommandLogics()
                self.logics.append(temp_model.from_map(k1))

        if m.get('MetricDefinition') is not None:
            self.metric_definition = m.get('MetricDefinition')

        return self

class UpdateAtomicIndexRequestCommandLogics(DaraModel):
    def __init__(
        self,
        expression: str = None,
        is_acc_sum: bool = None,
        model_id: int = None,
        time_column_id: int = None,
        time_format: str = None,
    ):
        # Required. The calculation expression based on the source field of this item, such as SUM(amount). Do not pass a complete SELECT statement.
        # 
        # This parameter is required.
        self.expression = expression
        # Required for each calculation logic. Pass the Boolean value true or false to specify whether the result can be accumulated. Do not omit this parameter instead of passing false.
        # 
        # This parameter is required.
        self.is_acc_sum = is_acc_sum
        # Required. For a business object, select its associated dimension table. For a business activity, select its associated fact table. Pass the ID of a submitted logical table that you have view permissions for. Configure one logic for each time granularity. Streaming tables are not supported.
        # 
        # This parameter is required.
        self.model_id = model_id
        # Optional for event fact tables. Required for process fact tables. Pass the ID of the submitted event time field of the table. Required for dimension tables and snapshot fact tables. Pass the ID of the statistical period identifier field, and specify TimeFormat.
        self.time_column_id = time_column_id
        # Required for dimension tables and snapshot fact tables. Specify the time format consistent with the data in TimeColumnId, such as yyyyMMdd. Optional for event and process fact tables.
        self.time_format = time_format

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expression is not None:
            result['Expression'] = self.expression

        if self.is_acc_sum is not None:
            result['IsAccSum'] = self.is_acc_sum

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.time_column_id is not None:
            result['TimeColumnId'] = self.time_column_id

        if self.time_format is not None:
            result['TimeFormat'] = self.time_format

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Expression') is not None:
            self.expression = m.get('Expression')

        if m.get('IsAccSum') is not None:
            self.is_acc_sum = m.get('IsAccSum')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('TimeColumnId') is not None:
            self.time_column_id = m.get('TimeColumnId')

        if m.get('TimeFormat') is not None:
            self.time_format = m.get('TimeFormat')

        return self

