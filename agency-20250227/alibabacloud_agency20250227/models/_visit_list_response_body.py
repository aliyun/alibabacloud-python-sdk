# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agency20250227 import models as main_models
from darabonba.model import DaraModel

class VisitListResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: List[main_models.VisitListResponseBodyData] = None,
        http_status_code: int = None,
        message: str = None,
        msg: str = None,
        page_no: int = None,
        page_size: int = None,
        request_id: str = None,
        total: int = None,
    ):
        # The details of the access denial. This parameter is returned when the RAM user does not have the required permissions.
        self.access_denied_detail = access_denied_detail
        # The status code of the response. A value of 200 indicates success.
        self.code = code
        # The returned data.
        self.data = data
        # The HTTP status code returned by the API.
        self.http_status_code = http_status_code
        # The result message.
        self.message = message
        # The prompt message. This parameter is the same as Message.
        self.msg = msg
        # The page number.
        self.page_no = page_no
        # The page size.
        self.page_size = page_size
        # RequestId
        self.request_id = request_id
        # The total number of entries.
        self.total = total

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
                temp_model = main_models.VisitListResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Msg') is not None:
            self.msg = m.get('Msg')

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class VisitListResponseBodyData(DaraModel):
    def __init__(
        self,
        check_in_time: str = None,
        creator_id: int = None,
        creator_name: str = None,
        customer_account: str = None,
        customer_name: str = None,
        customer_uid: int = None,
        evolve_id: int = None,
        evolve_time: str = None,
        partner_uid: int = None,
        status: int = None,
        visit_address: str = None,
        visit_date: str = None,
        visit_id: int = None,
        visit_title: str = None,
        visit_type: int = None,
    ):
        # The check-in time.
        self.check_in_time = check_in_time
        # The RAM UID of the visitor.
        self.creator_id = creator_id
        # The name of the visitor.
        self.creator_name = creator_name
        # The customer account.
        self.customer_account = customer_account
        # The customer name.
        self.customer_name = customer_name
        # The customer UID.
        self.customer_uid = customer_uid
        # The ID of the note associated with this visit.
        self.evolve_id = evolve_id
        # The time when the note is recorded.
        self.evolve_time = evolve_time
        # The partner UID.
        self.partner_uid = partner_uid
        # The status of the visit note.
        # - 2: No note recorded.
        # - 3: Note recorded.
        self.status = status
        # The visit address.
        self.visit_address = visit_address
        # The visit date.
        self.visit_date = visit_date
        # The visit ID.
        self.visit_id = visit_id
        # The visit title.
        self.visit_title = visit_title
        # The visit scenario.
        self.visit_type = visit_type

    def validate(self):
        pass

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

        if self.evolve_id is not None:
            result['EvolveId'] = self.evolve_id

        if self.evolve_time is not None:
            result['EvolveTime'] = self.evolve_time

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

        if self.visit_type is not None:
            result['VisitType'] = self.visit_type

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

        if m.get('EvolveId') is not None:
            self.evolve_id = m.get('EvolveId')

        if m.get('EvolveTime') is not None:
            self.evolve_time = m.get('EvolveTime')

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

        if m.get('VisitType') is not None:
            self.visit_type = m.get('VisitType')

        return self

