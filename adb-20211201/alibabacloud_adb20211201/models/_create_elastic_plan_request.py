# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateElasticPlanRequest(DaraModel):
    def __init__(
        self,
        auto_scale: bool = None,
        cron_expression: str = None,
        dbcluster_id: str = None,
        elastic_plan_name: str = None,
        enabled: bool = None,
        end_time: str = None,
        resource_group_name: str = None,
        start_time: str = None,
        target_size: str = None,
        type: str = None,
    ):
        # Specifies whether to enable **proportional elastic scaling for Elastic IO Units (EIUs)**.
        # Valid values:
        # - true: Enables the feature. After this feature is enabled, storage resources scale along with compute resources. You cannot specify the target specifications or cron expression.
        # - false: Disables the feature.
        # > - This parameter is required when Type is set to WORKER. Do not specify this parameter when Type is set to EXECUTOR.
        # > - Each cluster supports only one storage elastic plan with proportional elastic scaling for EIUs enabled. After you enable this type of elastic plan, you cannot enable other storage elastic plans.
        self.auto_scale = auto_scale
        # The cron expression that specifies the scaling cycle and scaling time of the elastic plan.
        # 
        # > This parameter is required when the Type parameter is set to EXECUTOR.
        self.cron_expression = cron_expression
        # The cluster ID.
        # > You can call the [DescribeDBClusters](https://help.aliyun.com/document_detail/454250.html) operation to query the cluster ID.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The name of the elastic plan.
        # > The name must be 2 to 30 characters in length. It must start with a letter and can contain only letters, digits, and underscores (_).
        # 
        # This parameter is required.
        self.elastic_plan_name = elastic_plan_name
        # Specifies whether to enable the elastic plan immediately after it is created.
        # Valid values:
        # - true: Enables the elastic plan immediately.
        # - false: Does not enable the elastic plan.
        # 
        # This parameter is required.
        self.enabled = enabled
        # The end time.
        # 
        # > Specify the time in the yyyy-MM-ddTHH:mm:ssZ format.
        self.end_time = end_time
        # The name of the resource group.
        # 
        # > - If you want to create an elastic plan for an Interactive resource group (that is, an elastic plan for compute resources), you must specify the resource group name. If you want to create an elastic plan for Elastic IO Units (EIUs), you do not need to specify the resource group name.
        # - You can call the [DescribeDBResourceGroup](https://help.aliyun.com/document_detail/459446.html) operation to query the resource group name of a specified cluster.
        self.resource_group_name = resource_group_name
        # The start time.
        # 
        # > Specify the time in the yyyy-MM-ddTHH:mm:ssZ format.
        self.start_time = start_time
        # The target specifications.
        # > - This parameter is required unless the elastic resource type is **Elastic IO Unit (EIU) elastic plan** and **proportional default scaling for EIUs** is enabled.
        # > - You can call the [DescribeElasticPlanSpecifications](https://help.aliyun.com/document_detail/601278.html) operation to query the supported scaling specifications for elastic plans.
        self.target_size = target_size
        # The type of the elastic plan.
        # Valid values:
        # - EXECUTOR: Interactive resource group, which indicates compute resources.
        # - WORKER: Elastic IO Units (EIUs).
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_scale is not None:
            result['AutoScale'] = self.auto_scale

        if self.cron_expression is not None:
            result['CronExpression'] = self.cron_expression

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.elastic_plan_name is not None:
            result['ElasticPlanName'] = self.elastic_plan_name

        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.resource_group_name is not None:
            result['ResourceGroupName'] = self.resource_group_name

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.target_size is not None:
            result['TargetSize'] = self.target_size

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoScale') is not None:
            self.auto_scale = m.get('AutoScale')

        if m.get('CronExpression') is not None:
            self.cron_expression = m.get('CronExpression')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('ElasticPlanName') is not None:
            self.elastic_plan_name = m.get('ElasticPlanName')

        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('ResourceGroupName') is not None:
            self.resource_group_name = m.get('ResourceGroupName')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TargetSize') is not None:
            self.target_size = m.get('TargetSize')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

