# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_outboundbot20251111 import models as main_models
from darabonba.model import DaraModel

class ListCallDetailRecordsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ListCallDetailRecordsResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        params: List[str] = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code. It is used to troubleshoot errors when a call fails. An empty string indicates success.
        self.code = code
        # The paginated call details, including the total number of entries, page number, page size, and call list.
        self.data = data
        # The HTTP status code. 200 indicates success.
        self.http_status_code = http_status_code
        # The error message. It describes the cause of the error when a call fails. An empty string indicates success.
        self.message = message
        # The list of response pass-through parameters. In error scenarios, this list may contain relevant parameter names. In normal success scenarios, this list is an empty array.
        self.params = params
        # The unique ID of the request. It is used to locate and trace the call.
        self.request_id = request_id
        # Indicates whether the call is successful. Valid values: true: Successful. false: Failed.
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

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.params is not None:
            result['Params'] = self.params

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
            temp_model = main_models.ListCallDetailRecordsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Params') is not None:
            self.params = m.get('Params')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListCallDetailRecordsResponseBodyData(DaraModel):
    def __init__(
        self,
        list: List[main_models.ListCallDetailRecordsResponseBodyDataList] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The list of call details on the current page.
        self.list = list
        # The current page number. Pages start from 1.
        self.page_number = page_number
        # The maximum number of records returned per page.
        self.page_size = page_size
        # The total number of records that meet the query conditions.
        self.total_count = total_count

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

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.list = []
        if m.get('List') is not None:
            for k1 in m.get('List'):
                temp_model = main_models.ListCallDetailRecordsResponseBodyDataList()
                self.list.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListCallDetailRecordsResponseBodyDataList(DaraModel):
    def __init__(
        self,
        access_channel_id: str = None,
        access_channel_type: str = None,
        callee: str = None,
        caller: str = None,
        case_id: str = None,
        disposition_code: str = None,
        disposition_reason: str = None,
        draft_version: bool = None,
        duration: int = None,
        end_time: int = None,
        labels: List[main_models.ListCallDetailRecordsResponseBodyDataListLabels] = None,
        release_initiator: str = None,
        session_id: str = None,
        start_time: int = None,
        system_call_variables: main_models.ListCallDetailRecordsResponseBodyDataListSystemCallVariables = None,
        talk_time: int = None,
        talk_turns: int = None,
        task_completed: bool = None,
        transcripts: List[main_models.ListCallDetailRecordsResponseBodyDataListTranscripts] = None,
        transfer_target: str = None,
        transfer_type: str = None,
    ):
        # The ID of the access channel used for the call.
        self.access_channel_id = access_channel_id
        # The access channel type. Valid values: PSTN (public switched telephone network), TEST (test channel), and TRIAL (trial channel).
        self.access_channel_type = access_channel_type
        # The callee number. The example value is synthetic data.
        self.callee = callee
        # The caller number. The example value is synthetic data.
        self.caller = caller
        # The ID of the case associated with the call.
        self.case_id = case_id
        # The call disposition code. Valid values: Answered, Unanswered, and Forbidden.
        self.disposition_code = disposition_code
        # The reason for the call disposition, grouped by disposition code. For Answered: Normal (normal end), SilenceTimeout (silence timeout), TurnsLimitExceeded (turn limit exceeded), Exception (exception), and Transferred (transferred). For Unanswered: Busy (busy), NotExist (nonexistent number), PowerOff (powered off), OutOfService (out of service), NotConnected (not connected), NoAnswer (no answer), Restricted (restricted), and NoRecognized (unrecognized). For Forbidden: IVR (IVR interception) and IVA (IVA interception).
        self.disposition_reason = disposition_reason
        # Indicates whether the draft version is used. Valid values:
        # - true: The draft version is used.
        # - false: The draft version is not used.
        self.draft_version = draft_version
        # The total duration of the call, in milliseconds.
        self.duration = duration
        # The end time of the call. It is a UNIX timestamp in milliseconds.
        self.end_time = end_time
        # The list of labels for the current call, including label definitions and matching results.
        self.labels = labels
        # The party that initiates the hang-up. Valid values: Customer (the customer hangs up) and Assistant (the robot hangs up).
        self.release_initiator = release_initiator
        # The ID of the call session. It is used to associate the call with its transcript records.
        self.session_id = session_id
        # The start time of the call. It is a UNIX timestamp in milliseconds.
        self.start_time = start_time
        # The system call variables.
        self.system_call_variables = system_call_variables
        # The talk time of the call, in milliseconds.
        self.talk_time = talk_time
        # The number of dialogue turns in the call.
        self.talk_turns = talk_turns
        # Indicates whether the task is completed. Valid values:
        # - true: The task is completed.
        # - false: The task is not completed.
        self.task_completed = task_completed
        # The list of transcript records. This parameter is returned only when IncludeTranscripts is set to true.
        self.transcripts = transcripts
        # The transfer target. This parameter must be interpreted in combination with TransferType, corresponding to the agent, skill group, external number, or IVR flow.
        self.transfer_target = transfer_target
        # The transfer type. Valid values: Agent (human agent), SkillGroup (skill group), External (external number), and Flow (IVR flow).
        self.transfer_type = transfer_type

    def validate(self):
        if self.labels:
            for v1 in self.labels:
                 if v1:
                    v1.validate()
        if self.system_call_variables:
            self.system_call_variables.validate()
        if self.transcripts:
            for v1 in self.transcripts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_channel_id is not None:
            result['AccessChannelId'] = self.access_channel_id

        if self.access_channel_type is not None:
            result['AccessChannelType'] = self.access_channel_type

        if self.callee is not None:
            result['Callee'] = self.callee

        if self.caller is not None:
            result['Caller'] = self.caller

        if self.case_id is not None:
            result['CaseId'] = self.case_id

        if self.disposition_code is not None:
            result['DispositionCode'] = self.disposition_code

        if self.disposition_reason is not None:
            result['DispositionReason'] = self.disposition_reason

        if self.draft_version is not None:
            result['DraftVersion'] = self.draft_version

        if self.duration is not None:
            result['Duration'] = self.duration

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        result['Labels'] = []
        if self.labels is not None:
            for k1 in self.labels:
                result['Labels'].append(k1.to_map() if k1 else None)

        if self.release_initiator is not None:
            result['ReleaseInitiator'] = self.release_initiator

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.system_call_variables is not None:
            result['SystemCallVariables'] = self.system_call_variables.to_map()

        if self.talk_time is not None:
            result['TalkTime'] = self.talk_time

        if self.talk_turns is not None:
            result['TalkTurns'] = self.talk_turns

        if self.task_completed is not None:
            result['TaskCompleted'] = self.task_completed

        result['Transcripts'] = []
        if self.transcripts is not None:
            for k1 in self.transcripts:
                result['Transcripts'].append(k1.to_map() if k1 else None)

        if self.transfer_target is not None:
            result['TransferTarget'] = self.transfer_target

        if self.transfer_type is not None:
            result['TransferType'] = self.transfer_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessChannelId') is not None:
            self.access_channel_id = m.get('AccessChannelId')

        if m.get('AccessChannelType') is not None:
            self.access_channel_type = m.get('AccessChannelType')

        if m.get('Callee') is not None:
            self.callee = m.get('Callee')

        if m.get('Caller') is not None:
            self.caller = m.get('Caller')

        if m.get('CaseId') is not None:
            self.case_id = m.get('CaseId')

        if m.get('DispositionCode') is not None:
            self.disposition_code = m.get('DispositionCode')

        if m.get('DispositionReason') is not None:
            self.disposition_reason = m.get('DispositionReason')

        if m.get('DraftVersion') is not None:
            self.draft_version = m.get('DraftVersion')

        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        self.labels = []
        if m.get('Labels') is not None:
            for k1 in m.get('Labels'):
                temp_model = main_models.ListCallDetailRecordsResponseBodyDataListLabels()
                self.labels.append(temp_model.from_map(k1))

        if m.get('ReleaseInitiator') is not None:
            self.release_initiator = m.get('ReleaseInitiator')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('SystemCallVariables') is not None:
            temp_model = main_models.ListCallDetailRecordsResponseBodyDataListSystemCallVariables()
            self.system_call_variables = temp_model.from_map(m.get('SystemCallVariables'))

        if m.get('TalkTime') is not None:
            self.talk_time = m.get('TalkTime')

        if m.get('TalkTurns') is not None:
            self.talk_turns = m.get('TalkTurns')

        if m.get('TaskCompleted') is not None:
            self.task_completed = m.get('TaskCompleted')

        self.transcripts = []
        if m.get('Transcripts') is not None:
            for k1 in m.get('Transcripts'):
                temp_model = main_models.ListCallDetailRecordsResponseBodyDataListTranscripts()
                self.transcripts.append(temp_model.from_map(k1))

        if m.get('TransferTarget') is not None:
            self.transfer_target = m.get('TransferTarget')

        if m.get('TransferType') is not None:
            self.transfer_type = m.get('TransferType')

        return self

class ListCallDetailRecordsResponseBodyDataListTranscripts(DaraModel):
    def __init__(
        self,
        answer: str = None,
        begin_time: int = None,
        end_time: int = None,
        event_time: int = None,
        interrupted: bool = None,
        role: str = None,
        session_id: str = None,
        stream_id: str = None,
        utterance: str = None,
    ):
        # The bot response text. This field is valid only when Role is ASSISTANT.
        self.answer = answer
        # The start time of the sentence. It is a UNIX timestamp in milliseconds, not a relative offset from the recording. The value may be 0.
        self.begin_time = begin_time
        # The end time of the sentence. It is a UNIX timestamp in milliseconds, not a relative offset from the recording. The value may be 0.
        self.end_time = end_time
        # The event time of the transcript record. It is a UNIX timestamp in milliseconds. The value may be 0.
        self.event_time = event_time
        # Indicates whether the dialogue was interrupted. Valid values:
        # - true: Interrupted.
        # - false: Not interrupted.
        self.interrupted = interrupted
        # The dialogue role. Valid values: USER (user) and ASSISTANT (robot).
        self.role = role
        # The ID of the call session. It is used to associate the call with its transcript records.
        self.session_id = session_id
        # The stream ID of the dialogue turn. It is used to identify the corresponding dialogue text stream.
        self.stream_id = stream_id
        # The text spoken by the user. This parameter is valid only when Role is set to USER.
        self.utterance = utterance

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.answer is not None:
            result['Answer'] = self.answer

        if self.begin_time is not None:
            result['BeginTime'] = self.begin_time

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.event_time is not None:
            result['EventTime'] = self.event_time

        if self.interrupted is not None:
            result['Interrupted'] = self.interrupted

        if self.role is not None:
            result['Role'] = self.role

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.stream_id is not None:
            result['StreamId'] = self.stream_id

        if self.utterance is not None:
            result['Utterance'] = self.utterance

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Answer') is not None:
            self.answer = m.get('Answer')

        if m.get('BeginTime') is not None:
            self.begin_time = m.get('BeginTime')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('EventTime') is not None:
            self.event_time = m.get('EventTime')

        if m.get('Interrupted') is not None:
            self.interrupted = m.get('Interrupted')

        if m.get('Role') is not None:
            self.role = m.get('Role')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('StreamId') is not None:
            self.stream_id = m.get('StreamId')

        if m.get('Utterance') is not None:
            self.utterance = m.get('Utterance')

        return self

class ListCallDetailRecordsResponseBodyDataListSystemCallVariables(DaraModel):
    def __init__(
        self,
        call_type: str = None,
    ):
        # The call type. Valid values:
        # - OUTBOUND: Outbound call.
        # - INBOUND: Inbound call.
        self.call_type = call_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.call_type is not None:
            result['CallType'] = self.call_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CallType') is not None:
            self.call_type = m.get('CallType')

        return self

class ListCallDetailRecordsResponseBodyDataListLabels(DaraModel):
    def __init__(
        self,
        candidate_values: List[str] = None,
        collected: bool = None,
        description: str = None,
        matched_value: str = None,
        name: str = None,
        system: bool = None,
    ):
        # The set of predefined candidate values for the label.
        self.candidate_values = candidate_values
        # Indicates whether the label was collected. Valid values:
        # - true: Collected.
        # - false: Not collected.
        self.collected = collected
        # The description of the label, which explains the meaning of the label.
        self.description = description
        # The label value matched in the dialogue.
        self.matched_value = matched_value
        # The name of the label.
        self.name = name
        # Indicates whether the label is a system label. Valid values:
        # - true: System label.
        # - false: Non-system label.
        self.system = system

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.candidate_values is not None:
            result['CandidateValues'] = self.candidate_values

        if self.collected is not None:
            result['Collected'] = self.collected

        if self.description is not None:
            result['Description'] = self.description

        if self.matched_value is not None:
            result['MatchedValue'] = self.matched_value

        if self.name is not None:
            result['Name'] = self.name

        if self.system is not None:
            result['System'] = self.system

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CandidateValues') is not None:
            self.candidate_values = m.get('CandidateValues')

        if m.get('Collected') is not None:
            self.collected = m.get('Collected')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('MatchedValue') is not None:
            self.matched_value = m.get('MatchedValue')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('System') is not None:
            self.system = m.get('System')

        return self

