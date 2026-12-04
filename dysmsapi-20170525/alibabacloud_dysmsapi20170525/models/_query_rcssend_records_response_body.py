# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dysmsapi20170525 import models as main_models
from darabonba.model import DaraModel

class QueryRCSSendRecordsResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: main_models.QueryRCSSendRecordsResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The details of the access denial. This field is returned only when RAM authentication fails.
        self.access_denied_detail = access_denied_detail
        # The response code.
        self.code = code
        # The returned data.
        self.data = data
        # The response message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request was successful.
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
            temp_model = main_models.QueryRCSSendRecordsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class QueryRCSSendRecordsResponseBodyData(DaraModel):
    def __init__(
        self,
        list: List[main_models.QueryRCSSendRecordsResponseBodyDataList] = None,
        page_no: int = None,
        page_size: int = None,
        total: int = None,
    ):
        # The list of records.
        self.list = list
        # The current page number. Pages start from 1.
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
                temp_model = main_models.QueryRCSSendRecordsResponseBodyDataList()
                self.list.append(temp_model.from_map(k1))

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class QueryRCSSendRecordsResponseBodyDataList(DaraModel):
    def __init__(
        self,
        biz_id: int = None,
        content: str = None,
        err_code: str = None,
        fallback_biz_id: str = None,
        fallback_status: str = None,
        fallback_type: str = None,
        in_reply_to_rcs_id: str = None,
        out_id: str = None,
        phone_number: str = None,
        rcs_id: str = None,
        rcs_size: int = None,
        rcs_template_code: str = None,
        rcs_template_format: str = None,
        read_status: str = None,
        read_time: str = None,
        report_time: str = None,
        send_status: str = None,
        send_time: str = None,
        send_type: str = None,
        sign_name: str = None,
    ):
        # The ID of the send receipt, which is the send serial number.
        self.biz_id = biz_id
        # The content of the message.
        self.content = content
        # The error code for send exceptions.
        self.err_code = err_code
        # The serial number of the fallback SMS product.
        self.fallback_biz_id = fallback_biz_id
        # The fallback status. Valid values: NOT_SET, NOT_ENTERED, NO_NEED, SPECIFIC_EXCEPTION, TIMEOUT, SUCCESS, FAILED, and IN_PROGRESS.
        self.fallback_status = fallback_status
        # The type of the fallback SMS product. Valid values: CARD, DIGITAL_SMS, and SMS.
        self.fallback_type = fallback_type
        # The ID of the 5G message being replied to. This value is NULL for proactively sent messages.
        self.in_reply_to_rcs_id = in_reply_to_rcs_id
        # The custom serial number passed during sending.
        self.out_id = out_id
        # The mobile phone number.
        self.phone_number = phone_number
        # The globally unique ID of the 5G message.
        self.rcs_id = rcs_id
        # The number of messages. For text messages, every 210 bytes are counted as one message. For rich media messages, each request is counted as one message regardless of the content size.
        self.rcs_size = rcs_size
        # The code of the template used for the message.
        self.rcs_template_code = rcs_template_code
        # The format of the template used for the message. Valid values: PLAIN_TEXT and MULTIMEDIA.
        self.rcs_template_format = rcs_template_format
        # The read status. Valid values: UNKNOWN and READ.
        self.read_status = read_status
        # The time when the message was read.
        self.read_time = read_time
        # The time when the delivery report was received.
        self.report_time = report_time
        # The send status. Valid values: SENDING, SEND_SUCCESS, and SEND_FAILED.
        self.send_status = send_status
        # The time when the message was sent.
        self.send_time = send_time
        # The type of the sent message. Valid values: INPUT and REPLY.
        self.send_type = send_type
        # The message signature.
        self.sign_name = sign_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.content is not None:
            result['Content'] = self.content

        if self.err_code is not None:
            result['ErrCode'] = self.err_code

        if self.fallback_biz_id is not None:
            result['FallbackBizId'] = self.fallback_biz_id

        if self.fallback_status is not None:
            result['FallbackStatus'] = self.fallback_status

        if self.fallback_type is not None:
            result['FallbackType'] = self.fallback_type

        if self.in_reply_to_rcs_id is not None:
            result['InReplyToRcsId'] = self.in_reply_to_rcs_id

        if self.out_id is not None:
            result['OutId'] = self.out_id

        if self.phone_number is not None:
            result['PhoneNumber'] = self.phone_number

        if self.rcs_id is not None:
            result['RcsId'] = self.rcs_id

        if self.rcs_size is not None:
            result['RcsSize'] = self.rcs_size

        if self.rcs_template_code is not None:
            result['RcsTemplateCode'] = self.rcs_template_code

        if self.rcs_template_format is not None:
            result['RcsTemplateFormat'] = self.rcs_template_format

        if self.read_status is not None:
            result['ReadStatus'] = self.read_status

        if self.read_time is not None:
            result['ReadTime'] = self.read_time

        if self.report_time is not None:
            result['ReportTime'] = self.report_time

        if self.send_status is not None:
            result['SendStatus'] = self.send_status

        if self.send_time is not None:
            result['SendTime'] = self.send_time

        if self.send_type is not None:
            result['SendType'] = self.send_type

        if self.sign_name is not None:
            result['SignName'] = self.sign_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('ErrCode') is not None:
            self.err_code = m.get('ErrCode')

        if m.get('FallbackBizId') is not None:
            self.fallback_biz_id = m.get('FallbackBizId')

        if m.get('FallbackStatus') is not None:
            self.fallback_status = m.get('FallbackStatus')

        if m.get('FallbackType') is not None:
            self.fallback_type = m.get('FallbackType')

        if m.get('InReplyToRcsId') is not None:
            self.in_reply_to_rcs_id = m.get('InReplyToRcsId')

        if m.get('OutId') is not None:
            self.out_id = m.get('OutId')

        if m.get('PhoneNumber') is not None:
            self.phone_number = m.get('PhoneNumber')

        if m.get('RcsId') is not None:
            self.rcs_id = m.get('RcsId')

        if m.get('RcsSize') is not None:
            self.rcs_size = m.get('RcsSize')

        if m.get('RcsTemplateCode') is not None:
            self.rcs_template_code = m.get('RcsTemplateCode')

        if m.get('RcsTemplateFormat') is not None:
            self.rcs_template_format = m.get('RcsTemplateFormat')

        if m.get('ReadStatus') is not None:
            self.read_status = m.get('ReadStatus')

        if m.get('ReadTime') is not None:
            self.read_time = m.get('ReadTime')

        if m.get('ReportTime') is not None:
            self.report_time = m.get('ReportTime')

        if m.get('SendStatus') is not None:
            self.send_status = m.get('SendStatus')

        if m.get('SendTime') is not None:
            self.send_time = m.get('SendTime')

        if m.get('SendType') is not None:
            self.send_type = m.get('SendType')

        if m.get('SignName') is not None:
            self.sign_name = m.get('SignName')

        return self

