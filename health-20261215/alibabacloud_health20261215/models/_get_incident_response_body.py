# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_health20261215 import models as main_models
from darabonba.model import DaraModel

class GetIncidentResponseBody(DaraModel):
    def __init__(
        self,
        code: int = None,
        data: main_models.GetIncidentResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        self.code = code
        # 事件基础信息
        self.data = data
        self.message = message
        self.request_id = request_id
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
            temp_model = main_models.GetIncidentResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetIncidentResponseBodyData(DaraModel):
    def __init__(
        self,
        end_time_stamp: int = None,
        last_update_time_stamp: int = None,
        phd_type: str = None,
        start_time_stamp: int = None,
        status: int = None,
        title: main_models.GetIncidentResponseBodyDataTitle = None,
        vid: str = None,
    ):
        self.end_time_stamp = end_time_stamp
        self.last_update_time_stamp = last_update_time_stamp
        # 事件类型，service_failure为服务异常
        self.phd_type = phd_type
        self.start_time_stamp = start_time_stamp
        # 状态，1处理中，2已完成
        self.status = status
        self.title = title
        # 事件单号
        self.vid = vid

    def validate(self):
        if self.title:
            self.title.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time_stamp is not None:
            result['EndTimeStamp'] = self.end_time_stamp

        if self.last_update_time_stamp is not None:
            result['LastUpdateTimeStamp'] = self.last_update_time_stamp

        if self.phd_type is not None:
            result['PhdType'] = self.phd_type

        if self.start_time_stamp is not None:
            result['StartTimeStamp'] = self.start_time_stamp

        if self.status is not None:
            result['Status'] = self.status

        if self.title is not None:
            result['Title'] = self.title.to_map()

        if self.vid is not None:
            result['Vid'] = self.vid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTimeStamp') is not None:
            self.end_time_stamp = m.get('EndTimeStamp')

        if m.get('LastUpdateTimeStamp') is not None:
            self.last_update_time_stamp = m.get('LastUpdateTimeStamp')

        if m.get('PhdType') is not None:
            self.phd_type = m.get('PhdType')

        if m.get('StartTimeStamp') is not None:
            self.start_time_stamp = m.get('StartTimeStamp')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Title') is not None:
            temp_model = main_models.GetIncidentResponseBodyDataTitle()
            self.title = temp_model.from_map(m.get('Title'))

        if m.get('Vid') is not None:
            self.vid = m.get('Vid')

        return self



class GetIncidentResponseBodyDataTitle(DaraModel):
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

