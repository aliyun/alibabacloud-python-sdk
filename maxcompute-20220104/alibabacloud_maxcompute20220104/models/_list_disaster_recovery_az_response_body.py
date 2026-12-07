# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListDisasterRecoveryAzResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListDisasterRecoveryAzResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The query result of the zone-disaster recovery zones for the project.
        self.data = data
        # The error code. This parameter is empty if the query is successful.
        self.error_code = error_code
        # The error message. This parameter is empty if the query is successful.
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
            temp_model = main_models.ListDisasterRecoveryAzResponseBodyData()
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

class ListDisasterRecoveryAzResponseBodyData(DaraModel):
    def __init__(
        self,
        disaster_recoveries_available_zones: List[main_models.ListDisasterRecoveryAzResponseBodyDataDisasterRecoveriesAvailableZones] = None,
    ):
        # The list of zone-disaster recovery zones configured for the project. Each element corresponds to a zone. This field is omitted in the response if the project has no disaster recovery registration records or if no compute disaster recovery quota is matched.
        self.disaster_recoveries_available_zones = disaster_recoveries_available_zones

    def validate(self):
        if self.disaster_recoveries_available_zones:
            for v1 in self.disaster_recoveries_available_zones:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['disasterRecoveriesAvailableZones'] = []
        if self.disaster_recoveries_available_zones is not None:
            for k1 in self.disaster_recoveries_available_zones:
                result['disasterRecoveriesAvailableZones'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.disaster_recoveries_available_zones = []
        if m.get('disasterRecoveriesAvailableZones') is not None:
            for k1 in m.get('disasterRecoveriesAvailableZones'):
                temp_model = main_models.ListDisasterRecoveryAzResponseBodyDataDisasterRecoveriesAvailableZones()
                self.disaster_recoveries_available_zones.append(temp_model.from_map(k1))

        return self

class ListDisasterRecoveryAzResponseBodyDataDisasterRecoveriesAvailableZones(DaraModel):
    def __init__(
        self,
        available_zone: str = None,
        data_size: int = None,
        id: int = None,
        project_name: str = None,
        quota: int = None,
        quota_name: str = None,
        quota_nickname: str = None,
        region: str = None,
        src_cluster: str = None,
        status: main_models.ListDisasterRecoveryAzResponseBodyDataDisasterRecoveriesAvailableZonesStatus = None,
        status_modified_time: int = None,
        table_cnt: int = None,
    ):
        # The ID of the zone corresponding to this entry.
        self.available_zone = available_zone
        # The amount of data stored in the project. Entries for different zones of the same project return the same project statistics.
        self.data_size = data_size
        # This field is not returned by the current API operation.
        self.id = id
        # The name of the project.
        self.project_name = project_name
        # The minimum number of compute units (CUs) for this compute quota.
        self.quota = quota
        # The name of the parent quota to which the default compute quota of the project belongs.
        self.quota_name = quota_name
        # The alias of the default compute quota for the project.
        self.quota_nickname = quota_nickname
        # The region. This field is not returned by the current API operation.
        self.region = region
        # The name of the source compute cluster.
        self.src_cluster = src_cluster
        # The status of the disaster recovery zone.
        self.status = status
        # The time when the server generated the status entry for this zone. The value is a UNIX timestamp in milliseconds.
        self.status_modified_time = status_modified_time
        # The number of project tables recorded in the disaster recovery metadata. Entries for different zones of the same project return the same project statistics.
        self.table_cnt = table_cnt

    def validate(self):
        if self.status:
            self.status.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.available_zone is not None:
            result['availableZone'] = self.available_zone

        if self.data_size is not None:
            result['dataSize'] = self.data_size

        if self.id is not None:
            result['id'] = self.id

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.quota is not None:
            result['quota'] = self.quota

        if self.quota_name is not None:
            result['quotaName'] = self.quota_name

        if self.quota_nickname is not None:
            result['quotaNickname'] = self.quota_nickname

        if self.region is not None:
            result['region'] = self.region

        if self.src_cluster is not None:
            result['srcCluster'] = self.src_cluster

        if self.status is not None:
            result['status'] = self.status.to_map()

        if self.status_modified_time is not None:
            result['statusModifiedTime'] = self.status_modified_time

        if self.table_cnt is not None:
            result['tableCnt'] = self.table_cnt

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('availableZone') is not None:
            self.available_zone = m.get('availableZone')

        if m.get('dataSize') is not None:
            self.data_size = m.get('dataSize')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('quota') is not None:
            self.quota = m.get('quota')

        if m.get('quotaName') is not None:
            self.quota_name = m.get('quotaName')

        if m.get('quotaNickname') is not None:
            self.quota_nickname = m.get('quotaNickname')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('srcCluster') is not None:
            self.src_cluster = m.get('srcCluster')

        if m.get('status') is not None:
            temp_model = main_models.ListDisasterRecoveryAzResponseBodyDataDisasterRecoveriesAvailableZonesStatus()
            self.status = temp_model.from_map(m.get('status'))

        if m.get('statusModifiedTime') is not None:
            self.status_modified_time = m.get('statusModifiedTime')

        if m.get('tableCnt') is not None:
            self.table_cnt = m.get('tableCnt')

        return self

class ListDisasterRecoveryAzResponseBodyDataDisasterRecoveriesAvailableZonesStatus(DaraModel):
    def __init__(
        self,
        compute_az_status: str = None,
        storage_az_status: str = None,
    ):
        # The compute disaster recovery status. A value of inuse is returned for the zone where the source cluster resides, and a value of reserved is returned for the zone where the disaster recovery cluster resides. This value is not set for other zones.
        self.compute_az_status = compute_az_status
        # The storage disaster recovery status. preparing indicates that preparation is in progress, and ready indicates that the zone is ready.
        self.storage_az_status = storage_az_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.compute_az_status is not None:
            result['computeAzStatus'] = self.compute_az_status

        if self.storage_az_status is not None:
            result['storageAzStatus'] = self.storage_az_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('computeAzStatus') is not None:
            self.compute_az_status = m.get('computeAzStatus')

        if m.get('storageAzStatus') is not None:
            self.storage_az_status = m.get('storageAzStatus')

        return self

