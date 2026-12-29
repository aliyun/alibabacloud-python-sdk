# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_thirdswaicall20251127 import models as main_models
from darabonba.model import DaraModel

class ReadOutboundTaskCallListRequest(DaraModel):
    def __init__(
        self,
        call_end_time_begin: int = None,
        call_end_time_end: int = None,
        call_id: str = None,
        call_start_time_begin: int = None,
        call_start_time_end: int = None,
        caller_uac_account_id: str = None,
        current: int = None,
        current_workspace_code: str = None,
        current_workspace_id: str = None,
        customer_name_or_phone: str = None,
        display_status_list: List[str] = None,
        duration_range_list: List[str] = None,
        label_tags: List[str] = None,
        max_results: int = None,
        next_token: str = None,
        size: int = None,
        structured_label_tags: List[main_models.ReadOutboundTaskCallListRequestStructuredLabelTags] = None,
        task_id: str = None,
        unconnected_reason_list: List[str] = None,
        user_id: str = None,
    ):
        self.call_end_time_begin = call_end_time_begin
        self.call_end_time_end = call_end_time_end
        self.call_id = call_id
        self.call_start_time_begin = call_start_time_begin
        self.call_start_time_end = call_start_time_end
        self.caller_uac_account_id = caller_uac_account_id
        self.current = current
        self.current_workspace_code = current_workspace_code
        self.current_workspace_id = current_workspace_id
        self.customer_name_or_phone = customer_name_or_phone
        self.display_status_list = display_status_list
        self.duration_range_list = duration_range_list
        self.label_tags = label_tags
        self.max_results = max_results
        self.next_token = next_token
        self.size = size
        self.structured_label_tags = structured_label_tags
        self.task_id = task_id
        self.unconnected_reason_list = unconnected_reason_list
        self.user_id = user_id

    def validate(self):
        if self.structured_label_tags:
            for v1 in self.structured_label_tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.call_end_time_begin is not None:
            result['CallEndTimeBegin'] = self.call_end_time_begin

        if self.call_end_time_end is not None:
            result['CallEndTimeEnd'] = self.call_end_time_end

        if self.call_id is not None:
            result['CallId'] = self.call_id

        if self.call_start_time_begin is not None:
            result['CallStartTimeBegin'] = self.call_start_time_begin

        if self.call_start_time_end is not None:
            result['CallStartTimeEnd'] = self.call_start_time_end

        if self.caller_uac_account_id is not None:
            result['CallerUacAccountId'] = self.caller_uac_account_id

        if self.current is not None:
            result['Current'] = self.current

        if self.current_workspace_code is not None:
            result['CurrentWorkspaceCode'] = self.current_workspace_code

        if self.current_workspace_id is not None:
            result['CurrentWorkspaceId'] = self.current_workspace_id

        if self.customer_name_or_phone is not None:
            result['CustomerNameOrPhone'] = self.customer_name_or_phone

        if self.display_status_list is not None:
            result['DisplayStatusList'] = self.display_status_list

        if self.duration_range_list is not None:
            result['DurationRangeList'] = self.duration_range_list

        if self.label_tags is not None:
            result['LabelTags'] = self.label_tags

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.size is not None:
            result['Size'] = self.size

        result['StructuredLabelTags'] = []
        if self.structured_label_tags is not None:
            for k1 in self.structured_label_tags:
                result['StructuredLabelTags'].append(k1.to_map() if k1 else None)

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.unconnected_reason_list is not None:
            result['UnconnectedReasonList'] = self.unconnected_reason_list

        if self.user_id is not None:
            result['UserId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CallEndTimeBegin') is not None:
            self.call_end_time_begin = m.get('CallEndTimeBegin')

        if m.get('CallEndTimeEnd') is not None:
            self.call_end_time_end = m.get('CallEndTimeEnd')

        if m.get('CallId') is not None:
            self.call_id = m.get('CallId')

        if m.get('CallStartTimeBegin') is not None:
            self.call_start_time_begin = m.get('CallStartTimeBegin')

        if m.get('CallStartTimeEnd') is not None:
            self.call_start_time_end = m.get('CallStartTimeEnd')

        if m.get('CallerUacAccountId') is not None:
            self.caller_uac_account_id = m.get('CallerUacAccountId')

        if m.get('Current') is not None:
            self.current = m.get('Current')

        if m.get('CurrentWorkspaceCode') is not None:
            self.current_workspace_code = m.get('CurrentWorkspaceCode')

        if m.get('CurrentWorkspaceId') is not None:
            self.current_workspace_id = m.get('CurrentWorkspaceId')

        if m.get('CustomerNameOrPhone') is not None:
            self.customer_name_or_phone = m.get('CustomerNameOrPhone')

        if m.get('DisplayStatusList') is not None:
            self.display_status_list = m.get('DisplayStatusList')

        if m.get('DurationRangeList') is not None:
            self.duration_range_list = m.get('DurationRangeList')

        if m.get('LabelTags') is not None:
            self.label_tags = m.get('LabelTags')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        self.structured_label_tags = []
        if m.get('StructuredLabelTags') is not None:
            for k1 in m.get('StructuredLabelTags'):
                temp_model = main_models.ReadOutboundTaskCallListRequestStructuredLabelTags()
                self.structured_label_tags.append(temp_model.from_map(k1))

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('UnconnectedReasonList') is not None:
            self.unconnected_reason_list = m.get('UnconnectedReasonList')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        return self

class ReadOutboundTaskCallListRequestStructuredLabelTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: List[str] = None,
    ):
        self.key = key
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

