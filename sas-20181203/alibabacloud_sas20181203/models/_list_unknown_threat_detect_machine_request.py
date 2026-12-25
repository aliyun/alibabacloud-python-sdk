# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListUnknownThreatDetectMachineRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        event_status: int = None,
        page_size: int = None,
        remark: str = None,
        resource_directory_account_id: int = None,
        status: str = None,
        study_mode: str = None,
        study_time_end: int = None,
        study_time_start: int = None,
        uuid: str = None,
    ):
        # The page number of the current page in a paging query.
        self.current_page = current_page
        # The status of the alert event. Valid values:
        # - **1**: pending
        # - **2**: ignored
        # - **4**: confirmed
        # - **8**: marked as false positive
        # - **16**: processing
        # - **32**: resolved
        # - **64**: expired
        # - **604**: marked as false positive by the system
        self.event_status = event_status
        # The maximum number of entries to return on each page in a paging query.
        self.page_size = page_size
        # The name or IP address of the server.
        self.remark = remark
        self.resource_directory_account_id = resource_directory_account_id
        # The running status of the server. Valid values:
        # 
        # - **monitoring**: alerting
        # - **blocking**: blocking
        # - **studying**: learning
        # - **study_finish**: learning completed
        self.status = status
        # The whitelist mode. Valid values:
        # 
        # - **hash**: process hash
        # - **path**: process path
        self.study_mode = study_mode
        # The end time of the time range when the model was created. The value is a UNIX timestamp in milliseconds.
        self.study_time_end = study_time_end
        # The start time of the time range when the model was created. The value is a UNIX timestamp in milliseconds.
        self.study_time_start = study_time_start
        # The UUID of the server.
        self.uuid = uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.event_status is not None:
            result['EventStatus'] = self.event_status

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.status is not None:
            result['Status'] = self.status

        if self.study_mode is not None:
            result['StudyMode'] = self.study_mode

        if self.study_time_end is not None:
            result['StudyTimeEnd'] = self.study_time_end

        if self.study_time_start is not None:
            result['StudyTimeStart'] = self.study_time_start

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('EventStatus') is not None:
            self.event_status = m.get('EventStatus')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StudyMode') is not None:
            self.study_mode = m.get('StudyMode')

        if m.get('StudyTimeEnd') is not None:
            self.study_time_end = m.get('StudyTimeEnd')

        if m.get('StudyTimeStart') is not None:
            self.study_time_start = m.get('StudyTimeStart')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

