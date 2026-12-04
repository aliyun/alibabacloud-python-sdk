# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryRCSUpRecordsRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        in_reply_to_rcs_id: str = None,
        page_size: int = None,
        phone_number: str = None,
        send_time_end: str = None,
        send_time_start: str = None,
        sign_name: str = None,
        template_code: str = None,
        up_type: str = None,
    ):
        # The page number, starting from 1.
        # 
        # This parameter is required.
        self.current_page = current_page
        # The unique ID of the replied 5G message. This field may not be present for upstream messages.
        self.in_reply_to_rcs_id = in_reply_to_rcs_id
        # The number of entries per page. Valid values: 1 to 50.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The phone number. Exact match is supported.
        self.phone_number = phone_number
        # The end time of the time range during which upstream messages are sent. The time range is a closed interval. The end time cannot be earlier than the start time. The maximum time span for a single request is 31 days.
        # 
        # This parameter is required.
        self.send_time_end = send_time_end
        # The start time of the time range during which upstream messages are sent. The time range is a closed interval. Specify the time in the yyyy-MM-dd HH:mm:ss format. You can query records from up to six months ago.
        # 
        # This parameter is required.
        self.send_time_start = send_time_start
        # The chatbot signature.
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
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.in_reply_to_rcs_id is not None:
            result['InReplyToRcsId'] = self.in_reply_to_rcs_id

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.phone_number is not None:
            result['PhoneNumber'] = self.phone_number

        if self.send_time_end is not None:
            result['SendTimeEnd'] = self.send_time_end

        if self.send_time_start is not None:
            result['SendTimeStart'] = self.send_time_start

        if self.sign_name is not None:
            result['SignName'] = self.sign_name

        if self.template_code is not None:
            result['TemplateCode'] = self.template_code

        if self.up_type is not None:
            result['UpType'] = self.up_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('InReplyToRcsId') is not None:
            self.in_reply_to_rcs_id = m.get('InReplyToRcsId')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PhoneNumber') is not None:
            self.phone_number = m.get('PhoneNumber')

        if m.get('SendTimeEnd') is not None:
            self.send_time_end = m.get('SendTimeEnd')

        if m.get('SendTimeStart') is not None:
            self.send_time_start = m.get('SendTimeStart')

        if m.get('SignName') is not None:
            self.sign_name = m.get('SignName')

        if m.get('TemplateCode') is not None:
            self.template_code = m.get('TemplateCode')

        if m.get('UpType') is not None:
            self.up_type = m.get('UpType')

        return self

