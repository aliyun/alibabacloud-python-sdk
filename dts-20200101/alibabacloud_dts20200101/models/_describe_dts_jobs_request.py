# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeDtsJobsRequest(DaraModel):
    def __init__(
        self,
        dedicated_cluster_id: str = None,
        dest_product_type: str = None,
        dts_bis_label: str = None,
        dts_instance_id: str = None,
        dts_job_id: str = None,
        group_id: str = None,
        instance_id: str = None,
        instance_type: str = None,
        job_type: str = None,
        order_column: str = None,
        order_direction: str = None,
        owner_id: str = None,
        page_number: int = None,
        page_size: int = None,
        params: str = None,
        region: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        src_product_type: str = None,
        status: str = None,
        tags: str = None,
        type: str = None,
        without_db_list: bool = None,
        zero_etl_job: bool = None,
    ):
        # The ID of the DTS dedicated cluster.
        self.dedicated_cluster_id = dedicated_cluster_id
        # The type of the destination database instance.
        self.dest_product_type = dest_product_type
        # The environment tag of the DTS instance. Valid values:
        # - **normal**: Normal.
        # - **online**: Online.
        self.dts_bis_label = dts_bis_label
        # The ID of the data migration, data synchronization, or change tracking instance.
        # > Separate multiple instance IDs with commas (,). Make sure that the **JobType** parameter is set as expected.
        self.dts_instance_id = dts_instance_id
        # The ID of the data migration, data synchronization, or change tracking task.
        # 
        # >  - Separate multiple task IDs with commas (,). Make sure that the **JobType** parameter is set as expected.
        # - This parameter does not fully support exact filtering by DtsJobId. To query the details of a single task by DtsJobId, call the [DescribeDtsJobDetail](https://help.aliyun.com/document_detail/208925.html) operation.
        self.dts_job_id = dts_job_id
        # The ID of the DTS task.
        # > Generally, you do not need to specify this parameter.
        self.group_id = group_id
        # The ID of the source or destination database instance corresponding to the **InstanceType** request parameter.
        self.instance_id = instance_id
        # The type of the source or destination database instance.
        self.instance_type = instance_type
        # The task type of the DTS instance. Valid values:
        # - **MIGRATION**: Data migration (default).
        # - **SYNC**: Data synchronization.
        # - **SUBSCRIBE**: Change tracking.
        self.job_type = job_type
        # Specifies the sorting basis for the instances when the response contains multiple DTS instances. Valid values:
        # 
        # - **CreateTime**: Sorts by the creation time of the tasks.
        # - **FinishTime**: Sorts by the completion time of the tasks.
        # - **duLimit** (dedicated cluster tasks): Sorts by the upper limit of DUs used by the DTS tasks. This value is supported only for dedicated clusters.
        # 
        # > You can also specify the **OrderDirection** parameter to set the sort order to ascending or descending.
        self.order_column = order_column
        # Specifies the sort order of the instances. Valid values:
        # 
        # - **ASC**: Ascending order.
        # - **DESC**: Descending order (default).
        self.order_direction = order_direction
        self.owner_id = owner_id
        # The page number. The value must be greater than **0** and cannot exceed the maximum value of the Integer data type. Default value: **1**.
        self.page_number = page_number
        # The number of entries per page. Valid values: **10**, **20**, and **30**. Default value: **20**. Maximum value: **30**.
        self.page_size = page_size
        # The specific content of the query condition.
        # > You must specify the **Type** parameter in advance to define the query condition.
        self.params = params
        # The region where the DTS instance resides. For more information, see [Supported regions](https://help.aliyun.com/document_detail/141033.html).
        self.region = region
        # **[Deprecated]** This parameter is deprecated.
        self.region_id = region_id
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The type of the source database instance.
        self.src_product_type = src_product_type
        # The status of the DTS instance. Valid values:
        # 
        # Status of a data migration task:
        # - **NotStarted**: Not started.
        # - **Prechecking**: Prechecking.
        # - **PrecheckFailed**: Precheck failed.
        # - **PreCheckPass**: Precheck passed.
        # - **NotConfigured**: Not configured.
        # - **Migrating**: Migrating.
        # - **Suspending**: Suspending.
        # - **MigrationFailed**: Migration failed.
        # - **Finished**: Completed.
        # - **Retrying**: Retrying.
        # - **Upgrade**: Upgrading.
        # - **Locked**: Locked.
        # - **Downgrade**: Downgrading.
        # 
        # Status of a data synchronization task:
        # - **NotStarted**: Not started.
        # - **Prechecking**: Prechecking.
        # - **PrecheckFailed**: Precheck failed.
        # - **PreCheckPass**: Precheck passed.
        # - **NotConfigured**: Not configured.
        # - **Initializing**: Initial synchronization in progress.
        # - **InitializeFailed**: Initial synchronization failed.
        # - **Synchronizing**: Synchronizing.
        # - **Failed**: Synchronization failed.
        # - **Suspending**: Suspending.
        # - **Modifying**: Modifying synchronization objects.
        # - **Finished**: Completed.
        # - **Retrying**: Retrying.
        # - **Upgrade**: Upgrading.
        # - **Locked**: Locked.
        # - **Downgrade**: Downgrading.
        # 
        # Status of a change tracking task:
        # - **NotConfigured**: Not configured.
        # - **NotStarted**: Not started.
        # - **Prechecking**: Prechecking.
        # - **PrecheckFailed**: Precheck failed.
        # - **PreCheckPass**: Precheck passed.
        # - **Starting**: Starting.
        # - **Normal**: Normal.
        # - **Retrying**: Retrying.
        # - **Abnormal**: Abnormal.
        # - **Upgrade**: Upgrading.
        # - **Locked**: Locked.
        # - **Downgrade**: Downgrading.
        self.status = status
        # The tag search condition in JSON format.
        # > You can call the **ListTagResources** operation to query the keys and values of tags.
        self.tags = tags
        # Specifies the query condition. Valid values:
        # 
        # - **instance**: queries by DTS instance ID.
        # - **name**: queries by DTS instance name. Fuzzy match is supported.
        # - **srcRds**: queries by the ID of the source RDS instance.
        # - **rds**: queries by the ID of the destination RDS instance.
        # 
        # > You must specify the **Params** parameter to define the specific content of the query condition.
        self.type = type
        # Specifies whether to exclude task objects from the response parameters (the **DbObject** parameter is not returned). Valid values:
        # 
        # - **true**: Yes. The **DbObject** parameter is not included in the response.
        # - **false**: No. The **DbObject** parameter is included in the response, which can improve the response speed of the operation.
        self.without_db_list = without_db_list
        # Specifies whether the task is a seamless integration (Zero-ETL) task. Valid values:
        # 
        # - **false**: No.
        # - **true**: Yes.
        self.zero_etl_job = zero_etl_job

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dedicated_cluster_id is not None:
            result['DedicatedClusterId'] = self.dedicated_cluster_id

        if self.dest_product_type is not None:
            result['DestProductType'] = self.dest_product_type

        if self.dts_bis_label is not None:
            result['DtsBisLabel'] = self.dts_bis_label

        if self.dts_instance_id is not None:
            result['DtsInstanceId'] = self.dts_instance_id

        if self.dts_job_id is not None:
            result['DtsJobId'] = self.dts_job_id

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_type is not None:
            result['InstanceType'] = self.instance_type

        if self.job_type is not None:
            result['JobType'] = self.job_type

        if self.order_column is not None:
            result['OrderColumn'] = self.order_column

        if self.order_direction is not None:
            result['OrderDirection'] = self.order_direction

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.params is not None:
            result['Params'] = self.params

        if self.region is not None:
            result['Region'] = self.region

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.src_product_type is not None:
            result['SrcProductType'] = self.src_product_type

        if self.status is not None:
            result['Status'] = self.status

        if self.tags is not None:
            result['Tags'] = self.tags

        if self.type is not None:
            result['Type'] = self.type

        if self.without_db_list is not None:
            result['WithoutDbList'] = self.without_db_list

        if self.zero_etl_job is not None:
            result['ZeroEtlJob'] = self.zero_etl_job

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DedicatedClusterId') is not None:
            self.dedicated_cluster_id = m.get('DedicatedClusterId')

        if m.get('DestProductType') is not None:
            self.dest_product_type = m.get('DestProductType')

        if m.get('DtsBisLabel') is not None:
            self.dts_bis_label = m.get('DtsBisLabel')

        if m.get('DtsInstanceId') is not None:
            self.dts_instance_id = m.get('DtsInstanceId')

        if m.get('DtsJobId') is not None:
            self.dts_job_id = m.get('DtsJobId')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceType') is not None:
            self.instance_type = m.get('InstanceType')

        if m.get('JobType') is not None:
            self.job_type = m.get('JobType')

        if m.get('OrderColumn') is not None:
            self.order_column = m.get('OrderColumn')

        if m.get('OrderDirection') is not None:
            self.order_direction = m.get('OrderDirection')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Params') is not None:
            self.params = m.get('Params')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SrcProductType') is not None:
            self.src_product_type = m.get('SrcProductType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('WithoutDbList') is not None:
            self.without_db_list = m.get('WithoutDbList')

        if m.get('ZeroEtlJob') is not None:
            self.zero_etl_job = m.get('ZeroEtlJob')

        return self

