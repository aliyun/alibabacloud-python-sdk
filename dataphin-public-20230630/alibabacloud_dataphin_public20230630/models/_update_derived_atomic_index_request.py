# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class UpdateDerivedAtomicIndexRequest(DaraModel):
    def __init__(
        self,
        atomic_index_id: int = None,
        command: main_models.UpdateDerivedAtomicIndexRequestCommand = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # Required. The ID of the derived atomic metric returned by CreateDerivedAtomicIndex.
        # 
        # This parameter is required.
        self.atomic_index_id = atomic_index_id
        # Required. Pass a JSON object. Specify at least one field to modify. Unspecified fields retain their original values. Example: {"Expression":"pay_amount / pay_order_count"}. Replace the IDs, names, and expressions in the example with actual values.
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
            temp_model = main_models.UpdateDerivedAtomicIndexRequestCommand()
            self.command = temp_model.from_map(m.get('Command'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

class UpdateDerivedAtomicIndexRequestCommand(DaraModel):
    def __init__(
        self,
        data_domain_id: int = None,
        data_type: str = None,
        description: str = None,
        display_name: str = None,
        expression: str = None,
        metric_definition: str = None,
    ):
        # Optional. If omitted, the original data domain is retained. Pass the ID of the data domain in the business unit to which the target project belongs. Do not pass the project or business unit ID.
        self.data_domain_id = data_domain_id
        # Optional. Cannot be empty if specified. The data type of the metric result, such as BIGINT or DOUBLE. Must match the calculation result and the project engine.
        self.data_type = data_type
        # Optional. The business meaning. If omitted, the current description is retained.
        self.description = description
        # Optional. The new Chinese name. If you only modify the Chinese name, you must still provide other required parameters.
        self.display_name = display_name
        # Optional. If omitted, the original formula is retained. Write the formula using the English names of submitted atomic metrics in the same business unit, such as pay_amount / pay_order_count. Reference at least one metric. Do not pass @ID, the metric itself, or unsubmitted metrics.
        self.expression = expression
        # Optional. The business definition of the metric, such as "Calculated based on the actual paid amount of orders, excluding refunds". Not used for calculation.
        self.metric_definition = metric_definition

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_domain_id is not None:
            result['DataDomainId'] = self.data_domain_id

        if self.data_type is not None:
            result['DataType'] = self.data_type

        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.expression is not None:
            result['Expression'] = self.expression

        if self.metric_definition is not None:
            result['MetricDefinition'] = self.metric_definition

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataDomainId') is not None:
            self.data_domain_id = m.get('DataDomainId')

        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Expression') is not None:
            self.expression = m.get('Expression')

        if m.get('MetricDefinition') is not None:
            self.metric_definition = m.get('MetricDefinition')

        return self

