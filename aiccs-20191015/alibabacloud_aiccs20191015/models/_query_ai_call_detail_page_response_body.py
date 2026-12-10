# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aiccs20191015 import models as main_models
from darabonba.model import DaraModel

class QueryAiCallDetailPageResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: main_models.QueryAiCallDetailPageResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The detailed reasons for access denial.
        self.access_denied_detail = access_denied_detail
        # The status code.
        self.code = code
        # The response data.
        self.data = data
        # The status code description.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the API call is successful. Valid values:
        # - **true**: Successful.
        # - **false**: Failed.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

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
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.QueryAiCallDetailPageResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class QueryAiCallDetailPageResponseBodyData(DaraModel):
    def __init__(
        self,
        list: List[main_models.QueryAiCallDetailPageResponseBodyDataList] = None,
        page_no: int = None,
        page_size: int = None,
        total: int = None,
    ):
        # The list of task detail data.
        self.list = list
        # The current page number.
        self.page_no = page_no
        # The number of entries per page.
        self.page_size = page_size
        # The total number of records.
        self.total = total

    def validate(self):
        if self.list:
            for v1 in self.list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['List'] = []
        if self.list is not None:
            for k1 in self.list:
                result['List'].append(k1.to_map() if k1 else None)

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.list = []
        if m.get('List') is not None:
            for k1 in m.get('List'):
                temp_model = main_models.QueryAiCallDetailPageResponseBodyDataList()
                self.list.append(temp_model.from_map(k1))

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class QueryAiCallDetailPageResponseBodyDataList(DaraModel):
    def __init__(
        self,
        batch_id: str = None,
        branch_id: int = None,
        branch_name: str = None,
        branch_version_id: int = None,
        call_expire_time: int = None,
        call_id: str = None,
        call_result: str = None,
        called_number: str = None,
        calling_time: int = None,
        conversation_duration: int = None,
        conversation_record: str = None,
        conversation_turn_count: int = None,
        detail_id: str = None,
        encryption_type: int = None,
        experiment_group_name: str = None,
        experiment_name: str = None,
        failed_reason: str = None,
        imported_time: int = None,
        major_intent: str = None,
        options: str = None,
        out_id: str = None,
        recording_file_path: str = None,
        status: int = None,
        task_id: str = None,
        version_name: str = None,
        version_no: int = None,
    ):
        # The batch ID.
        self.batch_id = batch_id
        # The branch ID.
        self.branch_id = branch_id
        # The branch name.
        self.branch_name = branch_name
        # The version ID.
        self.branch_version_id = branch_version_id
        # The expiration time of the outbound call detail. The value is a timestamp in milliseconds.
        self.call_expire_time = call_expire_time
        # The call ID.
        self.call_id = call_id
        # The call result.
        self.call_result = call_result
        # The called number.
        self.called_number = called_number
        # The call time. The value is a timestamp in milliseconds.
        self.calling_time = calling_time
        # The call duration. Unit: seconds.
        self.conversation_duration = conversation_duration
        # The chat record information. The structure is a JSON array, and the chat records are sorted in chronological order. Details are as follows:
        # ```json
        # [
        #     {
        #         "content":"Chat content",
        #         "role":"Role",// Valid values: user (user), assistant (bot)
        #     }
        # ]
        # ```
        self.conversation_record = conversation_record
        # The number of conversation turns.
        self.conversation_turn_count = conversation_turn_count
        # The task detail ID.
        self.detail_id = detail_id
        # The encryption method. Valid values:
        # - 0: No encryption.
        # - 1: MD5.
        # - 2: SHA256.
        # - 3: SM3.
        self.encryption_type = encryption_type
        # The experiment group name.
        self.experiment_group_name = experiment_group_name
        # The experiment name.
        self.experiment_name = experiment_name
        # The reason for the call failure. This field is returned only when the call fails.
        self.failed_reason = failed_reason
        # The import time. The value is a timestamp in milliseconds.
        self.imported_time = imported_time
        # The primary intent.
        self.major_intent = major_intent
        # The variable information used at runtime. The information is stored in this field as key-value pairs.
        self.options = options
        # The business transaction ID reserved for external input. You can use a unique ID for business association.
        self.out_id = out_id
        # The download path of the recording file. This field is returned only after the recording file is generated.
        self.recording_file_path = recording_file_path
        # The task detail status. Valid values:
        # - 0: Initialized.
        # - 1: Waiting for call.
        # - 2: Waiting for retry.
        # - 3: Calling.
        # - 4: Call ended.
        # - 5: Call failed.
        # 
        # Only 4 and 5 are final states.
        self.status = status
        # The task ID.
        self.task_id = task_id
        # The version name.
        self.version_name = version_name
        # The version number.
        self.version_no = version_no

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.batch_id is not None:
            result['BatchId'] = self.batch_id

        if self.branch_id is not None:
            result['BranchId'] = self.branch_id

        if self.branch_name is not None:
            result['BranchName'] = self.branch_name

        if self.branch_version_id is not None:
            result['BranchVersionId'] = self.branch_version_id

        if self.call_expire_time is not None:
            result['CallExpireTime'] = self.call_expire_time

        if self.call_id is not None:
            result['CallId'] = self.call_id

        if self.call_result is not None:
            result['CallResult'] = self.call_result

        if self.called_number is not None:
            result['CalledNumber'] = self.called_number

        if self.calling_time is not None:
            result['CallingTime'] = self.calling_time

        if self.conversation_duration is not None:
            result['ConversationDuration'] = self.conversation_duration

        if self.conversation_record is not None:
            result['ConversationRecord'] = self.conversation_record

        if self.conversation_turn_count is not None:
            result['ConversationTurnCount'] = self.conversation_turn_count

        if self.detail_id is not None:
            result['DetailId'] = self.detail_id

        if self.encryption_type is not None:
            result['EncryptionType'] = self.encryption_type

        if self.experiment_group_name is not None:
            result['ExperimentGroupName'] = self.experiment_group_name

        if self.experiment_name is not None:
            result['ExperimentName'] = self.experiment_name

        if self.failed_reason is not None:
            result['FailedReason'] = self.failed_reason

        if self.imported_time is not None:
            result['ImportedTime'] = self.imported_time

        if self.major_intent is not None:
            result['MajorIntent'] = self.major_intent

        if self.options is not None:
            result['Options'] = self.options

        if self.out_id is not None:
            result['OutId'] = self.out_id

        if self.recording_file_path is not None:
            result['RecordingFilePath'] = self.recording_file_path

        if self.status is not None:
            result['Status'] = self.status

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.version_name is not None:
            result['VersionName'] = self.version_name

        if self.version_no is not None:
            result['VersionNo'] = self.version_no

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BatchId') is not None:
            self.batch_id = m.get('BatchId')

        if m.get('BranchId') is not None:
            self.branch_id = m.get('BranchId')

        if m.get('BranchName') is not None:
            self.branch_name = m.get('BranchName')

        if m.get('BranchVersionId') is not None:
            self.branch_version_id = m.get('BranchVersionId')

        if m.get('CallExpireTime') is not None:
            self.call_expire_time = m.get('CallExpireTime')

        if m.get('CallId') is not None:
            self.call_id = m.get('CallId')

        if m.get('CallResult') is not None:
            self.call_result = m.get('CallResult')

        if m.get('CalledNumber') is not None:
            self.called_number = m.get('CalledNumber')

        if m.get('CallingTime') is not None:
            self.calling_time = m.get('CallingTime')

        if m.get('ConversationDuration') is not None:
            self.conversation_duration = m.get('ConversationDuration')

        if m.get('ConversationRecord') is not None:
            self.conversation_record = m.get('ConversationRecord')

        if m.get('ConversationTurnCount') is not None:
            self.conversation_turn_count = m.get('ConversationTurnCount')

        if m.get('DetailId') is not None:
            self.detail_id = m.get('DetailId')

        if m.get('EncryptionType') is not None:
            self.encryption_type = m.get('EncryptionType')

        if m.get('ExperimentGroupName') is not None:
            self.experiment_group_name = m.get('ExperimentGroupName')

        if m.get('ExperimentName') is not None:
            self.experiment_name = m.get('ExperimentName')

        if m.get('FailedReason') is not None:
            self.failed_reason = m.get('FailedReason')

        if m.get('ImportedTime') is not None:
            self.imported_time = m.get('ImportedTime')

        if m.get('MajorIntent') is not None:
            self.major_intent = m.get('MajorIntent')

        if m.get('Options') is not None:
            self.options = m.get('Options')

        if m.get('OutId') is not None:
            self.out_id = m.get('OutId')

        if m.get('RecordingFilePath') is not None:
            self.recording_file_path = m.get('RecordingFilePath')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('VersionName') is not None:
            self.version_name = m.get('VersionName')

        if m.get('VersionNo') is not None:
            self.version_no = m.get('VersionNo')

        return self

