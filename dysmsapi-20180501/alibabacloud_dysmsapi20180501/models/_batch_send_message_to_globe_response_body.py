# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BatchSendMessageToGlobeResponseBody(DaraModel):
    def __init__(
        self,
        failed_list: str = None,
        from_: str = None,
        message_id_list: str = None,
        request_id: str = None,
        response_code: str = None,
        response_description: str = None,
        success_count: str = None,
    ):
        # The list of numbers to which the text messages failed to be sent.
        self.failed_list = failed_list
        # The sender ID. The value is the sender ID that you specified in the request.
        self.from_ = from_
        # The IDs of the messages that were successfully sent.
        self.message_id_list = message_id_list
        # The request ID.
        self.request_id = request_id
        # The response code. A value of OK indicates that the request is successful. For other error codes, see [Error codes](https://www.alibabacloud.com/help/zh/short-message-service/latest/error-codes).
        self.response_code = response_code
        # The description of the response code.
        self.response_description = response_description
        # The number of text messages that were successfully sent.
        self.success_count = success_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.failed_list is not None:
            result['FailedList'] = self.failed_list

        if self.from_ is not None:
            result['From'] = self.from_

        if self.message_id_list is not None:
            result['MessageIdList'] = self.message_id_list

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.response_code is not None:
            result['ResponseCode'] = self.response_code

        if self.response_description is not None:
            result['ResponseDescription'] = self.response_description

        if self.success_count is not None:
            result['SuccessCount'] = self.success_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FailedList') is not None:
            self.failed_list = m.get('FailedList')

        if m.get('From') is not None:
            self.from_ = m.get('From')

        if m.get('MessageIdList') is not None:
            self.message_id_list = m.get('MessageIdList')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ResponseCode') is not None:
            self.response_code = m.get('ResponseCode')

        if m.get('ResponseDescription') is not None:
            self.response_description = m.get('ResponseDescription')

        if m.get('SuccessCount') is not None:
            self.success_count = m.get('SuccessCount')

        return self

