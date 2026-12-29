# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_green20220926 import models as main_models
from darabonba.model import DaraModel

class ListKeywordLibsResponseBody(DaraModel):
    def __init__(
        self,
        code: int = None,
        data: List[main_models.ListKeywordLibsResponseBodyData] = None,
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
        # Indicates whether the request was successful.
        self.success = success

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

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

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListKeywordLibsResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('Msg') is not None:
            self.msg = m.get('Msg')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListKeywordLibsResponseBodyData(DaraModel):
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
        service_codes: str = None,
        uid: str = None,
    ):
        # Specifies whether to enable the distance limit for combined words.
        self.distance_enabled = distance_enabled
        # The distance between combined words, which is the maximum number of characters allowed between keywords in a combined word (&). Valid values: 1 to 20000. If the distance limit is enabled but not explicitly set, the default value is 20. If the distance limit is disabled, the value is null.
        self.distance_value = distance_value
        # The update time.
        self.gmt_modified = gmt_modified
        # The number of keywords.
        self.keyword_count = keyword_count
        # The library ID.
        self.lib_id = lib_id
        # The library name.
        self.lib_name = lib_name
        # The match mode. A value of sentence indicates an exact match, where a hit occurs only when the text exactly matches the keyword. A value of contain indicates a partial match, where a hit occurs when the text contains the keyword. Default value: contain.
        self.match_mode = match_mode
        # The library preprocessing list. If ServiceCode is not specified or not configured, an empty array is returned.
        self.preprocess_list = preprocess_list
        # The associated services.
        self.service_codes = service_codes
        # The Alibaba Cloud account UID.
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

        if self.service_codes is not None:
            result['ServiceCodes'] = self.service_codes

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

        if m.get('ServiceCodes') is not None:
            self.service_codes = m.get('ServiceCodes')

        if m.get('Uid') is not None:
            self.uid = m.get('Uid')

        return self

