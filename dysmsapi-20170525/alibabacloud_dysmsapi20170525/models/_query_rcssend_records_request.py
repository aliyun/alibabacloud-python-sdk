# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryRCSSendRecordsRequest(DaraModel):
    def __init__(
        self,
        biz_id: int = None,
        current_page: int = None,
        page_size: int = None,
        phone_number: str = None,
        rcs_id: str = None,
        read_status: str = None,
        send_status: str = None,
        send_time_end: str = None,
        send_time_start: str = None,
        send_type: str = None,
        sign_name: str = None,
        template_code: str = None,
        template_format: str = None,
    ):
        # The ID of the sending receipt (business serial number).
        self.biz_id = biz_id
        # The page number. Pages start from 1.
        # 
        # This parameter is required.
        self.current_page = current_page
        # The number of entries per page. Valid values: 1 to 50.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The plaintext mobile phone number of the recipient. Exact match is used.
        self.phone_number = phone_number
        # The unique ID of the 5G message (RcsId). Exact match is used.
        self.rcs_id = rcs_id
        # The read status. Valid values: UNKNOWN (unknown) and READ (read).
        self.read_status = read_status
        # The sending status. Valid values: SENDING, SEND_SUCCESS, and SEND_FAILED.
        self.send_status = send_status
        # The end time of the sending time range (inclusive). The end time cannot be earlier than the start time. A single request can span a maximum of 31 days.
        # 
        # This parameter is required.
        self.send_time_end = send_time_end
        # The start time of the sending time range (inclusive). The format is yyyy-MM-dd HH:mm:ss. You can query data from up to six months ago.
        # 
        # This parameter is required.
        self.send_time_start = send_time_start
        # The type of the sent message. Valid values: INPUT (proactive sending) and REPLY (reply message).
        self.send_type = send_type
        # The name of the signature.
        self.sign_name = sign_name
        # The code of the 5G template.
        self.template_code = template_code
        # The format of the template. Valid values: PLAIN_TEXT (plain text) and RCS (rich media).
        self.template_format = template_format

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.phone_number is not None:
            result['PhoneNumber'] = self.phone_number

        if self.rcs_id is not None:
            result['RcsId'] = self.rcs_id

        if self.read_status is not None:
            result['ReadStatus'] = self.read_status

        if self.send_status is not None:
            result['SendStatus'] = self.send_status

        if self.send_time_end is not None:
            result['SendTimeEnd'] = self.send_time_end

        if self.send_time_start is not None:
            result['SendTimeStart'] = self.send_time_start

        if self.send_type is not None:
            result['SendType'] = self.send_type

        if self.sign_name is not None:
            result['SignName'] = self.sign_name

        if self.template_code is not None:
            result['TemplateCode'] = self.template_code

        if self.template_format is not None:
            result['TemplateFormat'] = self.template_format

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PhoneNumber') is not None:
            self.phone_number = m.get('PhoneNumber')

        if m.get('RcsId') is not None:
            self.rcs_id = m.get('RcsId')

        if m.get('ReadStatus') is not None:
            self.read_status = m.get('ReadStatus')

        if m.get('SendStatus') is not None:
            self.send_status = m.get('SendStatus')

        if m.get('SendTimeEnd') is not None:
            self.send_time_end = m.get('SendTimeEnd')

        if m.get('SendTimeStart') is not None:
            self.send_time_start = m.get('SendTimeStart')

        if m.get('SendType') is not None:
            self.send_type = m.get('SendType')

        if m.get('SignName') is not None:
            self.sign_name = m.get('SignName')

        if m.get('TemplateCode') is not None:
            self.template_code = m.get('TemplateCode')

        if m.get('TemplateFormat') is not None:
            self.template_format = m.get('TemplateFormat')

        return self

