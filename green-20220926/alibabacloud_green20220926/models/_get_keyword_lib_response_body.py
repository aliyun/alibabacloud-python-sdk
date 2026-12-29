# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_green20220926 import models as main_models
from darabonba.model import DaraModel

class GetKeywordLibResponseBody(DaraModel):
    def __init__(
        self,
        code: int = None,
        data: main_models.GetKeywordLibResponseBodyData = None,
        msg: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code.
        self.code = code
        # The returned data.
        self.data = data
        # The detailed description of the error code.
        self.msg = msg
        # The ID assigned by the backend to uniquely identify the request. You can use this ID to troubleshoot issues.
        self.request_id = request_id
        # The success indicator.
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

        if self.msg is not None:
            result['Msg'] = self.msg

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
            temp_model = main_models.GetKeywordLibResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Msg') is not None:
            self.msg = m.get('Msg')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetKeywordLibResponseBodyData(DaraModel):
    def __init__(
        self,
        distance_enabled: bool = None,
        distance_value: int = None,
        gmt_modified: str = None,
        keyword_count: str = None,
        lib_id: str = None,
        lib_name: str = None,
        match_mode: str = None,
        preprocess_list: List[str] = None,
        uid: str = None,
    ):
        # Indicates whether the word distance limit for combined words is enabled.
        self.distance_enabled = distance_enabled
        # The word distance for combined words, which is the maximum number of characters allowed between keywords in a combined word (&). Valid values: 1 to 20000. The default value is 20 when the word distance feature is enabled but not explicitly configured. The value is null when the feature is disabled.
        self.distance_value = distance_value
        # The last modification time.
        self.gmt_modified = gmt_modified
        # The number of keywords.
        self.keyword_count = keyword_count
        # The ID of the keyword library.
        self.lib_id = lib_id
        # The name of the library.
        self.lib_name = lib_name
        # The match mode. sentence indicates exact match, where a hit occurs when the text is exactly identical to the keyword. contain indicates partial match, where a hit occurs when the text contains the keyword. The default value is contain.
        self.match_mode = match_mode
        # The preprocessing list of the library. An empty array is returned if ServiceCode is not provided or no preprocessing is configured.
        self.preprocess_list = preprocess_list
        # The ID of the primary account.
        self.uid = uid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.distance_enabled is not None:
            result['DistanceEnabled'] = self.distance_enabled

        if self.distance_value is not None:
            result['DistanceValue'] = self.distance_value

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.keyword_count is not None:
            result['KeywordCount'] = self.keyword_count

        if self.lib_id is not None:
            result['LibId'] = self.lib_id

        if self.lib_name is not None:
            result['LibName'] = self.lib_name

        if self.match_mode is not None:
            result['MatchMode'] = self.match_mode

        if self.preprocess_list is not None:
            result['PreprocessList'] = self.preprocess_list

        if self.uid is not None:
            result['Uid'] = self.uid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DistanceEnabled') is not None:
            self.distance_enabled = m.get('DistanceEnabled')

        if m.get('DistanceValue') is not None:
            self.distance_value = m.get('DistanceValue')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('KeywordCount') is not None:
            self.keyword_count = m.get('KeywordCount')

        if m.get('LibId') is not None:
            self.lib_id = m.get('LibId')

        if m.get('LibName') is not None:
            self.lib_name = m.get('LibName')

        if m.get('MatchMode') is not None:
            self.match_mode = m.get('MatchMode')

        if m.get('PreprocessList') is not None:
            self.preprocess_list = m.get('PreprocessList')

        if m.get('Uid') is not None:
            self.uid = m.get('Uid')

        return self

