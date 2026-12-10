# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aiccs20191015 import models as main_models
from darabonba.model import DaraModel

class GetQualityProjectListResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetQualityProjectListResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The status code. A value of 200 indicates that the request is successful.
        self.code = code
        # The quality check task information.
        self.data = data
        # The description of the status code.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the API call is successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.GetQualityProjectListResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetQualityProjectListResponseBodyData(DaraModel):
    def __init__(
        self,
        page_no: int = None,
        page_size: int = None,
        quality_project_list: List[main_models.GetQualityProjectListResponseBodyDataQualityProjectList] = None,
        total: int = None,
    ):
        # The current page number.
        self.page_no = page_no
        # The number of entries per page.
        self.page_size = page_size
        # The list of quality check tasks.
        self.quality_project_list = quality_project_list
        # The total number of records.
        self.total = total

    def validate(self):
        if self.quality_project_list:
            for v1 in self.quality_project_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        result['QualityProjectList'] = []
        if self.quality_project_list is not None:
            for k1 in self.quality_project_list:
                result['QualityProjectList'].append(k1.to_map() if k1 else None)

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        self.quality_project_list = []
        if m.get('QualityProjectList') is not None:
            for k1 in m.get('QualityProjectList'):
                temp_model = main_models.GetQualityProjectListResponseBodyDataQualityProjectList()
                self.quality_project_list.append(temp_model.from_map(k1))

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class GetQualityProjectListResponseBodyDataQualityProjectList(DaraModel):
    def __init__(
        self,
        check_freq_type: int = None,
        create_time: str = None,
        dep_list: List[int] = None,
        group_list: List[int] = None,
        id: int = None,
        modify_time: str = None,
        project_name: str = None,
        quality_rule_ids: List[int] = None,
        quality_type: int = None,
        servicer_list: List[int] = None,
        status: int = None,
        version: int = None,
    ):
        # The frequency of the quality check task.
        self.check_freq_type = check_freq_type
        # The creation time.
        self.create_time = create_time
        # The sampling scope of the quality check.
        self.dep_list = dep_list
        # The sampling scope of the quality check.
        self.group_list = group_list
        # The ID of the quality check task.
        self.id = id
        # The update time.
        self.modify_time = modify_time
        # The name of the quality check task.
        self.project_name = project_name
        # The IDs of the quality check rules.
        self.quality_rule_ids = quality_rule_ids
        # The quality check type. Fixed value: **1** (Consulting).
        self.quality_type = quality_type
        # The sampling scope of the quality check.
        self.servicer_list = servicer_list
        # The status of the quality check task.
        self.status = status
        # The version number of the quality check task.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_freq_type is not None:
            result['CheckFreqType'] = self.check_freq_type

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.dep_list is not None:
            result['DepList'] = self.dep_list

        if self.group_list is not None:
            result['GroupList'] = self.group_list

        if self.id is not None:
            result['Id'] = self.id

        if self.modify_time is not None:
            result['ModifyTime'] = self.modify_time

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.quality_rule_ids is not None:
            result['QualityRuleIds'] = self.quality_rule_ids

        if self.quality_type is not None:
            result['QualityType'] = self.quality_type

        if self.servicer_list is not None:
            result['ServicerList'] = self.servicer_list

        if self.status is not None:
            result['Status'] = self.status

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckFreqType') is not None:
            self.check_freq_type = m.get('CheckFreqType')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('DepList') is not None:
            self.dep_list = m.get('DepList')

        if m.get('GroupList') is not None:
            self.group_list = m.get('GroupList')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ModifyTime') is not None:
            self.modify_time = m.get('ModifyTime')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('QualityRuleIds') is not None:
            self.quality_rule_ids = m.get('QualityRuleIds')

        if m.get('QualityType') is not None:
            self.quality_type = m.get('QualityType')

        if m.get('ServicerList') is not None:
            self.servicer_list = m.get('ServicerList')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

