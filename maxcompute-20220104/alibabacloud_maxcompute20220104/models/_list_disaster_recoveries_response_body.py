# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListDisasterRecoveriesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListDisasterRecoveriesResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The paged query results of zone-disaster recovery projects returned by paging.
        self.data = data
        # The error code. This parameter is empty if the request is successful.
        self.error_code = error_code
        # The error message. This parameter is empty if the request is successful.
        self.error_msg = error_msg
        # The HTTP status code in the response body. This parameter is empty if the query is successful.
        self.http_code = http_code
        # The unique identifier of the request, which can be used for troubleshooting.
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
            temp_model = main_models.ListDisasterRecoveriesResponseBodyData()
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

class ListDisasterRecoveriesResponseBodyData(DaraModel):
    def __init__(
        self,
        disaster_recoveries: List[main_models.ListDisasterRecoveriesResponseBodyDataDisasterRecoveries] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The list of projects on the current page, sorted by disaster recovery registration time in descending order. An empty list is returned if no matching registration records exist.
        self.disaster_recoveries = disaster_recoveries
        # The current page number.
        self.page_number = page_number
        # The actual number of entries per page.
        self.page_size = page_size
        # The total number of disaster recovery registration records that meet the filtering conditions.
        self.total_count = total_count

    def validate(self):
        if self.disaster_recoveries:
            for v1 in self.disaster_recoveries:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['disasterRecoveries'] = []
        if self.disaster_recoveries is not None:
            for k1 in self.disaster_recoveries:
                result['disasterRecoveries'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.disaster_recoveries = []
        if m.get('disasterRecoveries') is not None:
            for k1 in m.get('disasterRecoveries'):
                temp_model = main_models.ListDisasterRecoveriesResponseBodyDataDisasterRecoveries()
                self.disaster_recoveries.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListDisasterRecoveriesResponseBodyDataDisasterRecoveries(DaraModel):
    def __init__(
        self,
        az_status_detail: Dict[str, main_models.DataDisasterRecoveriesAzStatusDetailValue] = None,
        create_time: str = None,
        data_size: int = None,
        dr_create_time: int = None,
        dr_status: str = None,
        id: int = None,
        is_compute_dr: bool = None,
        is_resource_dr: bool = None,
        last_switch_time: int = None,
        project_name: str = None,
        quota_nickname: str = None,
        region: str = None,
        status: str = None,
        table_cnt: int = None,
    ):
        # The disaster recovery status of each zone. The key is the zone ID, and the value is the corresponding storage and compute disaster recovery status.
        self.az_status_detail = az_status_detail
        # This field is not returned by the current list API operation.
        self.create_time = create_time
        # The amount of data stored in the project.
        self.data_size = data_size
        # The creation time of the project disaster recovery registration, represented as a UNIX timestamp in milliseconds.
        self.dr_create_time = dr_create_time
        # The storage disaster recovery status. Valid values:
        # - preparing: The feature is being enabled.
        # - inuse: The feature is enabled.
        # - shrinking: The feature is being disabled.
        # - normal: Normal storage is restored.
        # - failed: The conversion failed.
        self.dr_status = dr_status
        # This field is not returned by the current list API operation.
        self.id = id
        # This field is not returned by the current list API operation.
        self.is_compute_dr = is_compute_dr
        # This field is not returned by the current list API operation.
        self.is_resource_dr = is_resource_dr
        # The time when the default compute quota of the project was last switched to another active zone, represented as a UNIX timestamp in milliseconds. This parameter is empty if there is no available time.
        self.last_switch_time = last_switch_time
        # The project name.
        self.project_name = project_name
        # This field is not returned by the current list API operation.
        self.quota_nickname = quota_nickname
        # This field is not returned by the current list API operation.
        self.region = region
        # This field is not returned by the current list API operation.
        self.status = status
        # The number of project tables recorded in the disaster recovery metadata.
        self.table_cnt = table_cnt

    def validate(self):
        if self.az_status_detail:
            for v1 in self.az_status_detail.values():
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['azStatusDetail'] = {}
        if self.az_status_detail is not None:
            for k1, v1 in self.az_status_detail.items():
                result['azStatusDetail'][k1] = v1.to_map() if v1 else None

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.data_size is not None:
            result['dataSize'] = self.data_size

        if self.dr_create_time is not None:
            result['drCreateTime'] = self.dr_create_time

        if self.dr_status is not None:
            result['drStatus'] = self.dr_status

        if self.id is not None:
            result['id'] = self.id

        if self.is_compute_dr is not None:
            result['isComputeDr'] = self.is_compute_dr

        if self.is_resource_dr is not None:
            result['isResourceDr'] = self.is_resource_dr

        if self.last_switch_time is not None:
            result['lastSwitchTime'] = self.last_switch_time

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.quota_nickname is not None:
            result['quotaNickname'] = self.quota_nickname

        if self.region is not None:
            result['region'] = self.region

        if self.status is not None:
            result['status'] = self.status

        if self.table_cnt is not None:
            result['tableCnt'] = self.table_cnt

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.az_status_detail = {}
        if m.get('azStatusDetail') is not None:
            for k1, v1 in m.get('azStatusDetail').items():
                temp_model = main_models.DataDisasterRecoveriesAzStatusDetailValue()
                self.az_status_detail[k1] = temp_model.from_map(v1)

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('dataSize') is not None:
            self.data_size = m.get('dataSize')

        if m.get('drCreateTime') is not None:
            self.dr_create_time = m.get('drCreateTime')

        if m.get('drStatus') is not None:
            self.dr_status = m.get('drStatus')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('isComputeDr') is not None:
            self.is_compute_dr = m.get('isComputeDr')

        if m.get('isResourceDr') is not None:
            self.is_resource_dr = m.get('isResourceDr')

        if m.get('lastSwitchTime') is not None:
            self.last_switch_time = m.get('lastSwitchTime')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('quotaNickname') is not None:
            self.quota_nickname = m.get('quotaNickname')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('tableCnt') is not None:
            self.table_cnt = m.get('tableCnt')

        return self

