# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListCallDetailRecordsShrinkRequest(DaraModel):
    def __init__(
        self,
        access_channel_id: str = None,
        access_channel_type: str = None,
        callee: str = None,
        caller: str = None,
        case_id: str = None,
        disposition_codes_shrink: str = None,
        disposition_reasons_shrink: str = None,
        draft_version: bool = None,
        end_time: int = None,
        include_transcripts: bool = None,
        instance_id: str = None,
        label_search_shrink: str = None,
        max_talk_turns: int = None,
        min_talk_turns: int = None,
        page_number: int = None,
        page_size: int = None,
        product_code: str = None,
        script_id: str = None,
        session_ids_shrink: str = None,
        start_time: int = None,
        task_completed: bool = None,
    ):
        # The access channel ID. This parameter is used to filter call records of the specified channel.
        self.access_channel_id = access_channel_id
        # The access channel type. This parameter is used to filter call records. Valid values: PSTN, TEST, and TRIAL.
        self.access_channel_type = access_channel_type
        # The callee number. This parameter is used to filter call records. The sample number is synthetic data.
        self.callee = callee
        # The caller number. This parameter is used to filter call records. The sample number is synthetic data.
        self.caller = caller
        # The case ID. This parameter is used to filter call records associated with the case.
        self.case_id = case_id
        # The list of disposition codes for filtering. The value is a JSON string array. Valid values: Answered, Unanswered, and Forbidden.
        self.disposition_codes_shrink = disposition_codes_shrink
        # The list of disposition reasons for filtering. The value is a JSON string array. Valid values for Answered: Normal, SilenceTimeout, TurnsLimitExceeded, Exception, and Transferred. Valid values for Unanswered: Busy, NotExist, PowerOff, OutOfService, NotConnected, NoAnswer, Restricted, and NoRecognized. Valid values for Forbidden: IVR and IVA.
        self.disposition_reasons_shrink = disposition_reasons_shrink
        # Specifies whether to filter call records of the draft version. Valid values:
        # - true: Draft version.
        # - false: Non-draft version.
        self.draft_version = draft_version
        # The end time of the query. The value is a UNIX timestamp in milliseconds. If this parameter is not specified, the default value is the current time.
        self.end_time = end_time
        # Specifies whether to include dialogue transcripts in the response. Valid values:
        # - true: Include transcripts.
        # - false: Do not include transcripts.
        # Default value: false.
        self.include_transcripts = include_transcripts
        # The outbound robot instance ID. This parameter is used to specify the instance to query.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The label search conditions. The value is a JSON object where the key is the label query field and the value is a string. The key must be 1 to 64 characters in length and can contain only letters, digits, underscores, and Chinese characters. The value can be up to 64 characters in length and cannot be null.
        self.label_search_shrink = label_search_shrink
        # The maximum number of dialogue turns for filtering.
        self.max_talk_turns = max_talk_turns
        # The minimum number of dialogue turns for filtering.
        self.min_talk_turns = min_talk_turns
        # The page number. Pages start from 1. Default value: 1.
        # 
        # This parameter is required.
        self.page_number = page_number
        # The number of entries per page. Default value: 10.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The product code. Default value: OUTBOUND_BOT.
        self.product_code = product_code
        # The script ID. This parameter is used to filter call records that use the script.
        self.script_id = script_id
        # The list of call session IDs. The value is a JSON string array and can contain up to 100 IDs. If this parameter is not empty, the system queries records by session ID, ignores other call filtering conditions, and does not truncate the results based on PageNumber or PageSize.
        self.session_ids_shrink = session_ids_shrink
        # The start time of the query. The value is a UNIX timestamp in milliseconds. If this parameter is not specified, the default value is 00:00:00 on the day specified by EndTime.
        self.start_time = start_time
        # The task completion status for filtering. Valid values:
        # - true: Completed.
        # - false: Not completed.
        self.task_completed = task_completed

    def validate(self):
        pass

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

        if self.disposition_codes_shrink is not None:
            result['DispositionCodes'] = self.disposition_codes_shrink

        if self.disposition_reasons_shrink is not None:
            result['DispositionReasons'] = self.disposition_reasons_shrink

        if self.draft_version is not None:
            result['DraftVersion'] = self.draft_version

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.include_transcripts is not None:
            result['IncludeTranscripts'] = self.include_transcripts

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.label_search_shrink is not None:
            result['LabelSearch'] = self.label_search_shrink

        if self.max_talk_turns is not None:
            result['MaxTalkTurns'] = self.max_talk_turns

        if self.min_talk_turns is not None:
            result['MinTalkTurns'] = self.min_talk_turns

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.product_code is not None:
            result['ProductCode'] = self.product_code

        if self.script_id is not None:
            result['ScriptId'] = self.script_id

        if self.session_ids_shrink is not None:
            result['SessionIds'] = self.session_ids_shrink

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.task_completed is not None:
            result['TaskCompleted'] = self.task_completed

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

        if m.get('DispositionCodes') is not None:
            self.disposition_codes_shrink = m.get('DispositionCodes')

        if m.get('DispositionReasons') is not None:
            self.disposition_reasons_shrink = m.get('DispositionReasons')

        if m.get('DraftVersion') is not None:
            self.draft_version = m.get('DraftVersion')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('IncludeTranscripts') is not None:
            self.include_transcripts = m.get('IncludeTranscripts')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('LabelSearch') is not None:
            self.label_search_shrink = m.get('LabelSearch')

        if m.get('MaxTalkTurns') is not None:
            self.max_talk_turns = m.get('MaxTalkTurns')

        if m.get('MinTalkTurns') is not None:
            self.min_talk_turns = m.get('MinTalkTurns')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProductCode') is not None:
            self.product_code = m.get('ProductCode')

        if m.get('ScriptId') is not None:
            self.script_id = m.get('ScriptId')

        if m.get('SessionIds') is not None:
            self.session_ids_shrink = m.get('SessionIds')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TaskCompleted') is not None:
            self.task_completed = m.get('TaskCompleted')

        return self

