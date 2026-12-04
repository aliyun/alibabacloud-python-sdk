# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dysmsapi20170525 import models as main_models
from darabonba.model import DaraModel

class QueryRCSUpRecordsResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: main_models.QueryRCSUpRecordsResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The system parameter.
        self.access_denied_detail = access_denied_detail
        # The response code.
        self.code = code
        # The response data.
        self.data = data
        # The response message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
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
            temp_model = main_models.QueryRCSUpRecordsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class QueryRCSUpRecordsResponseBodyData(DaraModel):
    def __init__(
        self,
        list: List[main_models.QueryRCSUpRecordsResponseBodyDataList] = None,
        page_no: int = None,
        page_size: int = None,
        total: int = None,
    ):
        # The list of records.
        self.list = list
        # The current page number, starting from 1.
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
                temp_model = main_models.QueryRCSUpRecordsResponseBodyDataList()
                self.list.append(temp_model.from_map(k1))

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class QueryRCSUpRecordsResponseBodyDataList(DaraModel):
    def __init__(
        self,
        content: str = None,
        in_reply_to_rcs_id: str = None,
        phone_number: str = None,
        rcs_id: str = None,
        send_time: str = None,
        sign_name: str = None,
        template_code: str = None,
        up_type: str = None,
    ):
        # The message content.
        self.content = content
        # The ID of the replied 5G message. The value is null for proactively sent messages.
        self.in_reply_to_rcs_id = in_reply_to_rcs_id
        # The phone number.
        self.phone_number = phone_number
        # The globally unique ID of the 5G message.
        self.rcs_id = rcs_id
        # The time when the upstream message is sent from the terminal.
        self.send_time = send_time
        # The signature content.
        self.sign_name = sign_name
        # The template code corresponding to the InReplyToRcsId of the upstream record, if applicable.
        self.template_code = template_code
        # The upstream type. Valid values: INPUT (user-initiated input), REPLY (quick reply by the user), and ACTION (user click interaction).
        self.up_type = up_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.in_reply_to_rcs_id is not None:
            result['InReplyToRcsId'] = self.in_reply_to_rcs_id

        if self.phone_number is not None:
            result['PhoneNumber'] = self.phone_number

        if self.rcs_id is not None:
            result['RcsId'] = self.rcs_id

        if self.send_time is not None:
            result['SendTime'] = self.send_time

        if self.sign_name is not None:
            result['SignName'] = self.sign_name

        if self.template_code is not None:
            result['TemplateCode'] = self.template_code

        if self.up_type is not None:
            result['UpType'] = self.up_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('InReplyToRcsId') is not None:
            self.in_reply_to_rcs_id = m.get('InReplyToRcsId')

        if m.get('PhoneNumber') is not None:
            self.phone_number = m.get('PhoneNumber')

        if m.get('RcsId') is not None:
            self.rcs_id = m.get('RcsId')

        if m.get('SendTime') is not None:
            self.send_time = m.get('SendTime')

        if m.get('SignName') is not None:
            self.sign_name = m.get('SignName')

        if m.get('TemplateCode') is not None:
            self.template_code = m.get('TemplateCode')

        if m.get('UpType') is not None:
            self.up_type = m.get('UpType')

        return self

