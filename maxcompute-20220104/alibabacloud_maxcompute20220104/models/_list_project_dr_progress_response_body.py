# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListProjectDrProgressResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListProjectDrProgressResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The paging query results for the zone-disaster recovery transform progress of projects.
        self.data = data
        # The error code. This field is empty if the query succeeds.
        self.error_code = error_code
        # The error message. This field is empty if the query succeeds.
        self.error_msg = error_msg
        # The HTTP status code in the response body. This field is empty if the query succeeds.
        self.http_code = http_code
        # The unique identifier of the request. You can use this ID for troubleshooting.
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
            temp_model = main_models.ListProjectDrProgressResponseBodyData()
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

class ListProjectDrProgressResponseBodyData(DaraModel):
    def __init__(
        self,
        disaster_recoveries_progress: List[main_models.ListProjectDrProgressResponseBodyDataDisasterRecoveriesProgress] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The list of project progress entries on the current page. If an empty list is returned, the pagination fields are omitted from the response.
        self.disaster_recoveries_progress = disaster_recoveries_progress
        # The current page number.
        self.page_number = page_number
        # The actual page size.
        self.page_size = page_size
        # The total number of disaster recovery registration records that meet the filter conditions.
        self.total_count = total_count

    def validate(self):
        if self.disaster_recoveries_progress:
            for v1 in self.disaster_recoveries_progress:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['disasterRecoveriesProgress'] = []
        if self.disaster_recoveries_progress is not None:
            for k1 in self.disaster_recoveries_progress:
                result['disasterRecoveriesProgress'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.disaster_recoveries_progress = []
        if m.get('disasterRecoveriesProgress') is not None:
            for k1 in m.get('disasterRecoveriesProgress'):
                temp_model = main_models.ListProjectDrProgressResponseBodyDataDisasterRecoveriesProgress()
                self.disaster_recoveries_progress.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListProjectDrProgressResponseBodyDataDisasterRecoveriesProgress(DaraModel):
    def __init__(
        self,
        dr_status: str = None,
        progress: float = None,
        project_name: str = None,
    ):
        # The storage disaster recovery status of the project. A value of preparing indicates that the feature is being enabled. A value of inuse indicates that the feature is enabled. A value of shrinking indicates that the feature is being disabled. A value of normal indicates that the storage is restored to normal. A value of failed indicates that the switchover failed. If progress data is missing for a project in the list, the system returns preparing for the project and sets the progress to 0.0.
        self.dr_status = dr_status
        # The completion percentage of the current enable or disable operation. Valid values: 0.0 to 1.0. For example, a value of 0.75 indicates that the current operation is 75% complete. The system returns 1.0 if the switchover succeeds, and 0.0 if the switchover fails. The system also returns 1.0 if no objects are included in the statistics during the switchover. You must determine the actual status by checking this value together with drStatus.
        self.progress = progress
        # The name of the project that corresponds to the progress record.
        self.project_name = project_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dr_status is not None:
            result['drStatus'] = self.dr_status

        if self.progress is not None:
            result['progress'] = self.progress

        if self.project_name is not None:
            result['projectName'] = self.project_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('drStatus') is not None:
            self.dr_status = m.get('drStatus')

        if m.get('progress') is not None:
            self.progress = m.get('progress')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        return self

