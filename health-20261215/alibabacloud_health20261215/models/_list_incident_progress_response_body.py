# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_health20261215 import models as main_models
from darabonba.model import DaraModel

class ListIncidentProgressResponseBody(DaraModel):
    def __init__(
        self,
        code: int = None,
        data: List[main_models.ListIncidentProgressResponseBodyData] = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        self.code = code
        # 处理进展列表
        self.data = data
        self.message = message
        self.request_id = request_id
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

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListIncidentProgressResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListIncidentProgressResponseBodyData(DaraModel):
    def __init__(
        self,
        gmt_create_time_stamp: int = None,
        phd_vid: str = None,
        progress_desc: main_models.ListIncidentProgressResponseBodyDataProgressDesc = None,
    ):
        self.gmt_create_time_stamp = gmt_create_time_stamp
        # 事件单号
        self.phd_vid = phd_vid
        self.progress_desc = progress_desc

    def validate(self):
        if self.progress_desc:
            self.progress_desc.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gmt_create_time_stamp is not None:
            result['GmtCreateTimeStamp'] = self.gmt_create_time_stamp

        if self.phd_vid is not None:
            result['PhdVid'] = self.phd_vid

        if self.progress_desc is not None:
            result['ProgressDesc'] = self.progress_desc.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GmtCreateTimeStamp') is not None:
            self.gmt_create_time_stamp = m.get('GmtCreateTimeStamp')

        if m.get('PhdVid') is not None:
            self.phd_vid = m.get('PhdVid')

        if m.get('ProgressDesc') is not None:
            temp_model = main_models.ListIncidentProgressResponseBodyDataProgressDesc()
            self.progress_desc = temp_model.from_map(m.get('ProgressDesc'))

        return self

class ListIncidentProgressResponseBodyDataProgressDesc(DaraModel):
    def __init__(
        self,
        en: str = None,
        zh: str = None,
    ):
        self.en = en
        self.zh = zh

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.en is not None:
            result['En'] = self.en

        if self.zh is not None:
            result['Zh'] = self.zh

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('En') is not None:
            self.en = m.get('En')

        if m.get('Zh') is not None:
            self.zh = m.get('Zh')

        return self

