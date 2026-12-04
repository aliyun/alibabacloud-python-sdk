# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetAutoClusterSuggestionResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetAutoClusterSuggestionResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The result of querying automatic clustering recommendations for the table.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique identifier of the API request. You can provide this identifier when troubleshooting call issues.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetAutoClusterSuggestionResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetAutoClusterSuggestionResponseBodyData(DaraModel):
    def __init__(
        self,
        alter_table_sql: str = None,
        applied: bool = None,
        benefit_job_count: int = None,
        bucket_num: int = None,
        cluster_key: List[str] = None,
        cluster_type: str = None,
        increased_write_cu: float = None,
        increased_write_shuffle: float = None,
        partition: str = None,
        partition_scan_list: List[str] = None,
        project: str = None,
        read_instance_list: List[str] = None,
        saved_cu: float = None,
        saved_read_cu: float = None,
        saved_read_shuffle: float = None,
        saved_shuffle: float = None,
        saved_time: float = None,
        schema: str = None,
        sort_key: List[str] = None,
        suggest_bucket_num: int = None,
        suggest_cluster_key: List[str] = None,
        suggest_cluster_type: str = None,
        suggest_sort_key: List[str] = None,
        table: str = None,
        write_instance_list: List[str] = None,
    ):
        # The table modification SQL statement used to apply the recommendation.
        self.alter_table_sql = alter_table_sql
        # Specifies whether the current table configuration is consistent with the recommendation. The clustering type, number of buckets, cluster key, and sort key are compared.
        self.applied = applied
        # **[Deprecated]** This field is deprecated and is no longer returned. Do not rely on it. The example is only used to illustrate the data type.
        self.benefit_job_count = benefit_job_count
        # The number of buckets in the cluster.
        self.bucket_num = bucket_num
        # The list of cluster key column names.
        self.cluster_key = cluster_key
        # The clustering type. For example, hash indicates hash clustering.
        self.cluster_type = cluster_type
        # **[Deprecated]** This field is deprecated and is no longer returned. Do not rely on it. The example is only used to illustrate the data type.
        self.increased_write_cu = increased_write_cu
        # The estimated amount of write shuffle data increased after the recommendation is applied, in GB.
        self.increased_write_shuffle = increased_write_shuffle
        # The names of the partition columns of the table. Multiple column names are separated by commas.
        self.partition = partition
        # The list of table partitions involved in the recommendation analysis.
        self.partition_scan_list = partition_scan_list
        # The name of the MaxCompute project.
        self.project = project
        # The list of read job instance IDs associated with the evaluation of this recommendation.
        self.read_instance_list = read_instance_list
        # **[Deprecated]** This field is deprecated and is no longer returned. Do not rely on it. The example is only used to illustrate the data type.
        self.saved_cu = saved_cu
        # **[Deprecated]** This field is deprecated and is no longer returned. Do not rely on it. The example is only used to illustrate the data type.
        self.saved_read_cu = saved_read_cu
        # The estimated amount of read shuffle data saved after the recommendation is applied, in GB.
        self.saved_read_shuffle = saved_read_shuffle
        # The estimated net amount of shuffle data saved, in GB. This is calculated by subtracting the increased write shuffle data from the saved read shuffle data.
        self.saved_shuffle = saved_shuffle
        # **[Deprecated]** This field is deprecated and is no longer returned. Do not rely on it. The example is only used to illustrate the data type.
        self.saved_time = saved_time
        # The name of the schema to which the table belongs.
        self.schema = schema
        # The list of sort column names within the cluster.
        self.sort_key = sort_key
        # The recommended number of buckets in the cluster.
        self.suggest_bucket_num = suggest_bucket_num
        # The list of recommended cluster key column names.
        self.suggest_cluster_key = suggest_cluster_key
        # The recommended clustering type. hash indicates hash clustering.
        self.suggest_cluster_type = suggest_cluster_type
        # The list of recommended sort column names within the cluster.
        self.suggest_sort_key = suggest_sort_key
        # The name of the MaxCompute table.
        self.table = table
        # The list of write job instance IDs associated with the evaluation of this recommendation.
        self.write_instance_list = write_instance_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alter_table_sql is not None:
            result['alterTableSql'] = self.alter_table_sql

        if self.applied is not None:
            result['applied'] = self.applied

        if self.benefit_job_count is not None:
            result['benefitJobCount'] = self.benefit_job_count

        if self.bucket_num is not None:
            result['bucketNum'] = self.bucket_num

        if self.cluster_key is not None:
            result['clusterKey'] = self.cluster_key

        if self.cluster_type is not None:
            result['clusterType'] = self.cluster_type

        if self.increased_write_cu is not None:
            result['increasedWriteCu'] = self.increased_write_cu

        if self.increased_write_shuffle is not None:
            result['increasedWriteShuffle'] = self.increased_write_shuffle

        if self.partition is not None:
            result['partition'] = self.partition

        if self.partition_scan_list is not None:
            result['partitionScanList'] = self.partition_scan_list

        if self.project is not None:
            result['project'] = self.project

        if self.read_instance_list is not None:
            result['readInstanceList'] = self.read_instance_list

        if self.saved_cu is not None:
            result['savedCu'] = self.saved_cu

        if self.saved_read_cu is not None:
            result['savedReadCu'] = self.saved_read_cu

        if self.saved_read_shuffle is not None:
            result['savedReadShuffle'] = self.saved_read_shuffle

        if self.saved_shuffle is not None:
            result['savedShuffle'] = self.saved_shuffle

        if self.saved_time is not None:
            result['savedTime'] = self.saved_time

        if self.schema is not None:
            result['schema'] = self.schema

        if self.sort_key is not None:
            result['sortKey'] = self.sort_key

        if self.suggest_bucket_num is not None:
            result['suggestBucketNum'] = self.suggest_bucket_num

        if self.suggest_cluster_key is not None:
            result['suggestClusterKey'] = self.suggest_cluster_key

        if self.suggest_cluster_type is not None:
            result['suggestClusterType'] = self.suggest_cluster_type

        if self.suggest_sort_key is not None:
            result['suggestSortKey'] = self.suggest_sort_key

        if self.table is not None:
            result['table'] = self.table

        if self.write_instance_list is not None:
            result['writeInstanceList'] = self.write_instance_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alterTableSql') is not None:
            self.alter_table_sql = m.get('alterTableSql')

        if m.get('applied') is not None:
            self.applied = m.get('applied')

        if m.get('benefitJobCount') is not None:
            self.benefit_job_count = m.get('benefitJobCount')

        if m.get('bucketNum') is not None:
            self.bucket_num = m.get('bucketNum')

        if m.get('clusterKey') is not None:
            self.cluster_key = m.get('clusterKey')

        if m.get('clusterType') is not None:
            self.cluster_type = m.get('clusterType')

        if m.get('increasedWriteCu') is not None:
            self.increased_write_cu = m.get('increasedWriteCu')

        if m.get('increasedWriteShuffle') is not None:
            self.increased_write_shuffle = m.get('increasedWriteShuffle')

        if m.get('partition') is not None:
            self.partition = m.get('partition')

        if m.get('partitionScanList') is not None:
            self.partition_scan_list = m.get('partitionScanList')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('readInstanceList') is not None:
            self.read_instance_list = m.get('readInstanceList')

        if m.get('savedCu') is not None:
            self.saved_cu = m.get('savedCu')

        if m.get('savedReadCu') is not None:
            self.saved_read_cu = m.get('savedReadCu')

        if m.get('savedReadShuffle') is not None:
            self.saved_read_shuffle = m.get('savedReadShuffle')

        if m.get('savedShuffle') is not None:
            self.saved_shuffle = m.get('savedShuffle')

        if m.get('savedTime') is not None:
            self.saved_time = m.get('savedTime')

        if m.get('schema') is not None:
            self.schema = m.get('schema')

        if m.get('sortKey') is not None:
            self.sort_key = m.get('sortKey')

        if m.get('suggestBucketNum') is not None:
            self.suggest_bucket_num = m.get('suggestBucketNum')

        if m.get('suggestClusterKey') is not None:
            self.suggest_cluster_key = m.get('suggestClusterKey')

        if m.get('suggestClusterType') is not None:
            self.suggest_cluster_type = m.get('suggestClusterType')

        if m.get('suggestSortKey') is not None:
            self.suggest_sort_key = m.get('suggestSortKey')

        if m.get('table') is not None:
            self.table = m.get('table')

        if m.get('writeInstanceList') is not None:
            self.write_instance_list = m.get('writeInstanceList')

        return self

