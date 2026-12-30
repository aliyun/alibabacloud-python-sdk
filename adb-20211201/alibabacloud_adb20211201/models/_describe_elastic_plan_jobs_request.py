# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeElasticPlanJobsRequest(DaraModel):
    def __init__(
        self,
        dbcluster_id: str = None,
        elastic_plan_name: str = None,
        page_number: int = None,
        page_size: int = None,
        resource_group_name: str = None,
        start_time: str = None,
        status: str = None,
    ):
        # The cluster ID.
        # > You can call the [DescribeDBClusters](https://help.aliyun.com/document_detail/129857.html) operation to view the cluster ID.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The name of the elastic plan.
        # > - If you do not specify the elastic plan name, all elastic plans are queried.
        # - You can call the [DescribeElasticPlans](https://help.aliyun.com/document_detail/601334.html) operation to view the elastic plan names of the cluster.
        self.elastic_plan_name = elastic_plan_name
        # The page number.
        # 
        # This parameter is required.
        self.page_number = page_number
        # The number of entries per page.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The name of the resource group.
        # > - If you do not specify this parameter, elastic plans of all resource groups are queried, including the Interactive resource group type and the storage acceleration service (EIU).
        # - You can call the [DescribeDBResourceGroup](https://help.aliyun.com/document_detail/459446.html) operation to view the resource group names of the cluster.
        self.resource_group_name = resource_group_name
        # The start time. Specify the time in the yyyy-MM-ddTHH:mm:ssZ format.
        self.start_time = start_time
        # The job status. Valid values:
        # - RUNNING: The job is running.
        # - SUCCESSFUL: The job succeeded.
        # - FAILED: The job failed.
        # > If you do not specify this parameter, elastic plans in all statuses are queried.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.elastic_plan_name is not None:
            result['ElasticPlanName'] = self.elastic_plan_name

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_group_name is not None:
            result['ResourceGroupName'] = self.resource_group_name

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('ElasticPlanName') is not None:
            self.elastic_plan_name = m.get('ElasticPlanName')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceGroupName') is not None:
            self.resource_group_name = m.get('ResourceGroupName')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

