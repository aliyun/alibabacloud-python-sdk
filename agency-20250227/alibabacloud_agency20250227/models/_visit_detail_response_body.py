# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agency20250227 import models as main_models
from darabonba.model import DaraModel

class VisitDetailResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: main_models.VisitDetailResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        msg: str = None,
        request_id: str = None,
    ):
        # The details of the access denial. This parameter is returned by the POP API when the RAM user does not have the required permissions.
        self.access_denied_detail = access_denied_detail
        # The status code.
        self.code = code
        # The returned data.
        self.data = data
        # The HTTP status code returned by the POP API.
        self.http_status_code = http_status_code
        # The prompt message.
        self.message = message
        # The prompt message. This parameter is the same as Message.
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
            temp_model = main_models.VisitDetailResponseBodyData()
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

class VisitDetailResponseBodyData(DaraModel):
    def __init__(
        self,
        check_in_time: str = None,
        creator_id: int = None,
        creator_name: str = None,
        customer_account: str = None,
        customer_name: str = None,
        customer_uid: int = None,
        note_list: List[main_models.VisitDetailResponseBodyDataNoteList] = None,
        partner_uid: int = None,
        status: int = None,
        visit_address: str = None,
        visit_date: str = None,
        visit_id: int = None,
        visit_title: str = None,
    ):
        # The check-in time.
        self.check_in_time = check_in_time
        # The RAM UID of the visitor.
        self.creator_id = creator_id
        # The name of the visitor.
        self.creator_name = creator_name
        # The account of the customer.
        self.customer_account = customer_account
        # The name of the customer.
        self.customer_name = customer_name
        # The UID of the customer.
        self.customer_uid = customer_uid
        # The list of visit notes. This list is retrieved from the Devata visit basic service and is empty if the query fails.
        self.note_list = note_list
        # The UID of the primary account of the partner to which the customer belongs.
        self.partner_uid = partner_uid
        # The status of the visit note. Valid values:
        # - 2: Pending recording.
        # - 3: Recorded.
        self.status = status
        # The address of the visit.
        self.visit_address = visit_address
        # The date of the visit.
        self.visit_date = visit_date
        # The visit ID.
        self.visit_id = visit_id
        # The title of the visit.
        self.visit_title = visit_title

    def validate(self):
        if self.note_list:
            for v1 in self.note_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_in_time is not None:
            result['CheckInTime'] = self.check_in_time

        if self.creator_id is not None:
            result['CreatorId'] = self.creator_id

        if self.creator_name is not None:
            result['CreatorName'] = self.creator_name

        if self.customer_account is not None:
            result['CustomerAccount'] = self.customer_account

        if self.customer_name is not None:
            result['CustomerName'] = self.customer_name

        if self.customer_uid is not None:
            result['CustomerUid'] = self.customer_uid

        result['NoteList'] = []
        if self.note_list is not None:
            for k1 in self.note_list:
                result['NoteList'].append(k1.to_map() if k1 else None)

        if self.partner_uid is not None:
            result['PartnerUid'] = self.partner_uid

        if self.status is not None:
            result['Status'] = self.status

        if self.visit_address is not None:
            result['VisitAddress'] = self.visit_address

        if self.visit_date is not None:
            result['VisitDate'] = self.visit_date

        if self.visit_id is not None:
            result['VisitId'] = self.visit_id

        if self.visit_title is not None:
            result['VisitTitle'] = self.visit_title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckInTime') is not None:
            self.check_in_time = m.get('CheckInTime')

        if m.get('CreatorId') is not None:
            self.creator_id = m.get('CreatorId')

        if m.get('CreatorName') is not None:
            self.creator_name = m.get('CreatorName')

        if m.get('CustomerAccount') is not None:
            self.customer_account = m.get('CustomerAccount')

        if m.get('CustomerName') is not None:
            self.customer_name = m.get('CustomerName')

        if m.get('CustomerUid') is not None:
            self.customer_uid = m.get('CustomerUid')

        self.note_list = []
        if m.get('NoteList') is not None:
            for k1 in m.get('NoteList'):
                temp_model = main_models.VisitDetailResponseBodyDataNoteList()
                self.note_list.append(temp_model.from_map(k1))

        if m.get('PartnerUid') is not None:
            self.partner_uid = m.get('PartnerUid')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('VisitAddress') is not None:
            self.visit_address = m.get('VisitAddress')

        if m.get('VisitDate') is not None:
            self.visit_date = m.get('VisitDate')

        if m.get('VisitId') is not None:
            self.visit_id = m.get('VisitId')

        if m.get('VisitTitle') is not None:
            self.visit_title = m.get('VisitTitle')

        return self

class VisitDetailResponseBodyDataNoteList(DaraModel):
    def __init__(
        self,
        biz_progress: str = None,
        contacts: str = None,
        note_id: str = None,
        note_time: str = None,
        phone_number: str = None,
        push_plan: str = None,
    ):
        # The business progress.
        self.biz_progress = biz_progress
        # The contact.
        self.contacts = contacts
        # The ID of the note.
        self.note_id = note_id
        # The time when the note was created.
        self.note_time = note_time
        # The phone number.
        self.phone_number = phone_number
        # The plan for the next step.
        self.push_plan = push_plan

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_progress is not None:
            result['BizProgress'] = self.biz_progress

        if self.contacts is not None:
            result['Contacts'] = self.contacts

        if self.note_id is not None:
            result['NoteId'] = self.note_id

        if self.note_time is not None:
            result['NoteTime'] = self.note_time

        if self.phone_number is not None:
            result['PhoneNumber'] = self.phone_number

        if self.push_plan is not None:
            result['PushPlan'] = self.push_plan

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizProgress') is not None:
            self.biz_progress = m.get('BizProgress')

        if m.get('Contacts') is not None:
            self.contacts = m.get('Contacts')

        if m.get('NoteId') is not None:
            self.note_id = m.get('NoteId')

        if m.get('NoteTime') is not None:
            self.note_time = m.get('NoteTime')

        if m.get('PhoneNumber') is not None:
            self.phone_number = m.get('PhoneNumber')

        if m.get('PushPlan') is not None:
            self.push_plan = m.get('PushPlan')

        return self

