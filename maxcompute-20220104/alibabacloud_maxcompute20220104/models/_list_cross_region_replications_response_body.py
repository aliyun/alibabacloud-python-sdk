# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListCrossRegionReplicationsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListCrossRegionReplicationsResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The paging query results, which include the list of replication tasks on the current page and the paging information.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique identifier of the request. You can provide this value for troubleshooting.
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
            temp_model = main_models.ListCrossRegionReplicationsResponseBodyData()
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

class ListCrossRegionReplicationsResponseBodyData(DaraModel):
    def __init__(
        self,
        cross_region_replications: List[main_models.ListCrossRegionReplicationsResponseBodyDataCrossRegionReplications] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The list of cross-region replication tasks on the current page. An empty list is returned if no matching tasks are found on the current page.
        self.cross_region_replications = cross_region_replications
        # The page number used for the current query.
        self.page_number = page_number
        # The actual maximum number of entries per page used for the current query.
        self.page_size = page_size
        # The total number of tasks that meet the filter conditions across all pages.
        self.total_count = total_count

    def validate(self):
        if self.cross_region_replications:
            for v1 in self.cross_region_replications:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['crossRegionReplications'] = []
        if self.cross_region_replications is not None:
            for k1 in self.cross_region_replications:
                result['crossRegionReplications'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.cross_region_replications = []
        if m.get('crossRegionReplications') is not None:
            for k1 in m.get('crossRegionReplications'):
                temp_model = main_models.ListCrossRegionReplicationsResponseBodyDataCrossRegionReplications()
                self.cross_region_replications.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListCrossRegionReplicationsResponseBodyDataCrossRegionReplications(DaraModel):
    def __init__(
        self,
        backup_region: str = None,
        create_time: str = None,
        id: int = None,
        last_backup_time: str = None,
        project_name: str = None,
        region: str = None,
        rep_flow_data_size: int = None,
        replicated_data_size: int = None,
        total_data_size: int = None,
        total_rep_data_size: int = None,
    ):
        # The ID of the backup region for the replication task.
        self.backup_region = backup_region
        # The creation time of the replication task. The time is displayed in UTC+8 in the yyyy-MM-dd HH:mm:ss format.
        self.create_time = create_time
        # The ID of the cross-region replication task.
        self.id = id
        # The time of the most recent backup security snapshot. The time is displayed in UTC+8 in the yyyy-MM-dd HH:mm:ss format.
        self.last_backup_time = last_backup_time
        # The name of the MaxCompute project that serves as the replication source.
        self.project_name = project_name
        # The ID of the region where the source project resides.
        self.region = region
        # The cross-region replication transfer volume of the task on the current day.
        self.rep_flow_data_size = rep_flow_data_size
        # The amount of data replicated in the backup region.
        self.replicated_data_size = replicated_data_size
        # The total amount of data in the source project.
        self.total_data_size = total_data_size
        # The estimated cumulative cross-region replication traffic. Currently, this value is the amount of data replicated in the backup region.
        self.total_rep_data_size = total_rep_data_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backup_region is not None:
            result['backupRegion'] = self.backup_region

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.id is not None:
            result['id'] = self.id

        if self.last_backup_time is not None:
            result['lastBackupTime'] = self.last_backup_time

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.region is not None:
            result['region'] = self.region

        if self.rep_flow_data_size is not None:
            result['repFlowDataSize'] = self.rep_flow_data_size

        if self.replicated_data_size is not None:
            result['replicatedDataSize'] = self.replicated_data_size

        if self.total_data_size is not None:
            result['totalDataSize'] = self.total_data_size

        if self.total_rep_data_size is not None:
            result['totalRepDataSize'] = self.total_rep_data_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('backupRegion') is not None:
            self.backup_region = m.get('backupRegion')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('lastBackupTime') is not None:
            self.last_backup_time = m.get('lastBackupTime')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('repFlowDataSize') is not None:
            self.rep_flow_data_size = m.get('repFlowDataSize')

        if m.get('replicatedDataSize') is not None:
            self.replicated_data_size = m.get('replicatedDataSize')

        if m.get('totalDataSize') is not None:
            self.total_data_size = m.get('totalDataSize')

        if m.get('totalRepDataSize') is not None:
            self.total_rep_data_size = m.get('totalRepDataSize')

        return self

