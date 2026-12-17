# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agency20250227 import models as main_models
from darabonba.model import DaraModel

class OutboundQueryRecordListResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: main_models.OutboundQueryRecordListResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        msg: str = None,
        request_id: str = None,
    ):
        # The detailed information about access denial returned when the RAM user does not have the required permissions in the POP API response.
        self.access_denied_detail = access_denied_detail
        # The return code. A value of 200 indicates success.
        self.code = code
        # The paginated result of outbound call records.
        self.data = data
        # The HTTP status code used in the response of the POP API.
        self.http_status_code = http_status_code
        # The message. This is a compatibility field.
        self.message = message
        # The message.
        self.msg = msg
        # The request ID.
        self.request_id = request_id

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

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.msg is not None:
            result['Msg'] = self.msg

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.OutboundQueryRecordListResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Msg') is not None:
            self.msg = m.get('Msg')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class OutboundQueryRecordListResponseBodyData(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: List[main_models.OutboundQueryRecordListResponseBodyDataData] = None,
        http_status_code: int = None,
        message: str = None,
        msg: str = None,
        page_info: main_models.OutboundQueryRecordListResponseBodyDataPageInfo = None,
        page_no: int = None,
        page_size: int = None,
        request_id: str = None,
        total: int = None,
    ):
        # The detailed information about access denial returned when the RAM user does not have the required permissions in the POP API response.
        self.access_denied_detail = access_denied_detail
        # The return code. A value of 200 indicates success.
        self.code = code
        # The list of outbound call records.
        self.data = data
        # The HTTP status code used in the response of the POP API.
        self.http_status_code = http_status_code
        # The message. This is a compatibility field.
        self.message = message
        # The message.
        self.msg = msg
        # The pagination information compatible with the legacy fenxiao-service API.
        self.page_info = page_info
        # The current page number.
        self.page_no = page_no
        # The number of entries per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total number of records.
        self.total = total

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()
        if self.page_info:
            self.page_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        if self.code is not None:
            result['Code'] = self.code

        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.msg is not None:
            result['Msg'] = self.msg

        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.OutboundQueryRecordListResponseBodyDataData()
                self.data.append(temp_model.from_map(k1))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Msg') is not None:
            self.msg = m.get('Msg')

        if m.get('PageInfo') is not None:
            temp_model = main_models.OutboundQueryRecordListResponseBodyDataPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class OutboundQueryRecordListResponseBodyDataPageInfo(DaraModel):
    def __init__(
        self,
        page: int = None,
        page_size: int = None,
        total: int = None,
    ):
        # The current page number.
        self.page = page
        # The number of entries per page.
        self.page_size = page_size
        # The total number of entries.
        self.total = total

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page is not None:
            result['Page'] = self.page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Page') is not None:
            self.page = m.get('Page')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class OutboundQueryRecordListResponseBodyDataData(DaraModel):
    def __init__(
        self,
        asr_text: str = None,
        asr_text_show: str = None,
        call_duration: int = None,
        call_end_time: str = None,
        call_start_time: str = None,
        call_status: int = None,
        call_status_name: str = None,
        caller_name: str = None,
        contact_name: str = None,
        contact_phone: str = None,
        cti_id: str = None,
        customer_account_name: str = None,
        customer_name: str = None,
        customer_uid: str = None,
        gmt_create: str = None,
        has_asr_text: bool = None,
        has_recording: bool = None,
        lead_name: str = None,
        recording_url: str = None,
        summary: str = None,
    ):
        # The content of the ASR transcript.
        self.asr_text = asr_text
        # The display content of the ASR transcript. It is a JSON array string concatenated sentence by sentence according to the speaker, such as ["Partner: xxx", "Customer: yyy"].
        self.asr_text_show = asr_text_show
        # The duration of the call, in seconds.
        self.call_duration = call_duration
        # The end time of the call. Format: yyyy-MM-dd HH:mm:ss.
        self.call_end_time = call_end_time
        # The start time of the call. Format: yyyy-MM-dd HH:mm:ss.
        self.call_start_time = call_start_time
        # The call status. Valid values:
        # - 1: Waiting for answer.
        # - 2: Connecting.
        # - 3: Call completed.
        # - 4: No answer.
        # - 5: Rejected.
        # - 6: Call failed.
        # - 7: Canceled by agent.
        self.call_status = call_status
        # The Chinese name of the call status.
        self.call_status_name = call_status_name
        # The name of the caller.
        self.caller_name = caller_name
        # The name of the contact. The name is masked by retaining the first character and replacing the remaining characters with asterisks (*).
        self.contact_name = contact_name
        # The contact phone number. The phone number is masked by retaining only the last four digits.
        self.contact_phone = contact_phone
        # The unique identifier of the CTI call.
        self.cti_id = cti_id
        # The name of the customer account. The name is masked by retaining only the last four characters.
        self.customer_account_name = customer_account_name
        # The name of the customer.
        self.customer_name = customer_name
        # The UID of the customer. The UID is masked by retaining only the last four digits.
        self.customer_uid = customer_uid
        # The time when the record was created. Format: yyyy-MM-dd HH:mm:ss.
        self.gmt_create = gmt_create
        # Indicates whether an ASR transcript is available.
        self.has_asr_text = has_asr_text
        # Indicates whether a recording is available.
        self.has_recording = has_recording
        # The name of the lead.
        self.lead_name = lead_name
        # The signed URL for recording playback. The URL is valid for 2 hours.
        self.recording_url = recording_url
        # The summary of the call.
        self.summary = summary

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asr_text is not None:
            result['AsrText'] = self.asr_text

        if self.asr_text_show is not None:
            result['AsrTextShow'] = self.asr_text_show

        if self.call_duration is not None:
            result['CallDuration'] = self.call_duration

        if self.call_end_time is not None:
            result['CallEndTime'] = self.call_end_time

        if self.call_start_time is not None:
            result['CallStartTime'] = self.call_start_time

        if self.call_status is not None:
            result['CallStatus'] = self.call_status

        if self.call_status_name is not None:
            result['CallStatusName'] = self.call_status_name

        if self.caller_name is not None:
            result['CallerName'] = self.caller_name

        if self.contact_name is not None:
            result['ContactName'] = self.contact_name

        if self.contact_phone is not None:
            result['ContactPhone'] = self.contact_phone

        if self.cti_id is not None:
            result['CtiId'] = self.cti_id

        if self.customer_account_name is not None:
            result['CustomerAccountName'] = self.customer_account_name

        if self.customer_name is not None:
            result['CustomerName'] = self.customer_name

        if self.customer_uid is not None:
            result['CustomerUid'] = self.customer_uid

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.has_asr_text is not None:
            result['HasAsrText'] = self.has_asr_text

        if self.has_recording is not None:
            result['HasRecording'] = self.has_recording

        if self.lead_name is not None:
            result['LeadName'] = self.lead_name

        if self.recording_url is not None:
            result['RecordingUrl'] = self.recording_url

        if self.summary is not None:
            result['Summary'] = self.summary

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AsrText') is not None:
            self.asr_text = m.get('AsrText')

        if m.get('AsrTextShow') is not None:
            self.asr_text_show = m.get('AsrTextShow')

        if m.get('CallDuration') is not None:
            self.call_duration = m.get('CallDuration')

        if m.get('CallEndTime') is not None:
            self.call_end_time = m.get('CallEndTime')

        if m.get('CallStartTime') is not None:
            self.call_start_time = m.get('CallStartTime')

        if m.get('CallStatus') is not None:
            self.call_status = m.get('CallStatus')

        if m.get('CallStatusName') is not None:
            self.call_status_name = m.get('CallStatusName')

        if m.get('CallerName') is not None:
            self.caller_name = m.get('CallerName')

        if m.get('ContactName') is not None:
            self.contact_name = m.get('ContactName')

        if m.get('ContactPhone') is not None:
            self.contact_phone = m.get('ContactPhone')

        if m.get('CtiId') is not None:
            self.cti_id = m.get('CtiId')

        if m.get('CustomerAccountName') is not None:
            self.customer_account_name = m.get('CustomerAccountName')

        if m.get('CustomerName') is not None:
            self.customer_name = m.get('CustomerName')

        if m.get('CustomerUid') is not None:
            self.customer_uid = m.get('CustomerUid')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('HasAsrText') is not None:
            self.has_asr_text = m.get('HasAsrText')

        if m.get('HasRecording') is not None:
            self.has_recording = m.get('HasRecording')

        if m.get('LeadName') is not None:
            self.lead_name = m.get('LeadName')

        if m.get('RecordingUrl') is not None:
            self.recording_url = m.get('RecordingUrl')

        if m.get('Summary') is not None:
            self.summary = m.get('Summary')

        return self

