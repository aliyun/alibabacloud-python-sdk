# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SendItsmVerifyCodeRequest(DaraModel):
    def __init__(
        self,
        contact_id: str = None,
        phone: str = None,
        phone_code: str = None,
        session: str = None,
        workspace: str = None,
    ):
        # The ID of the contact who receives the verification code. When the verification code is sent by this ID, it is sent to the mobile phone number registered for the contact.
        self.contact_id = contact_id
        # The mobile phone number used to receive the verification code in the H5 process. The number must match the registered and verified number of the contact. You can specify the country or region code by using `phoneCode`.
        self.phone = phone
        # The country code of the phone number, such as 86, 852, or 65. If this parameter is not specified or is set to 86, the number is considered a number in the Chinese mainland. If the value is not 86, the downstream service concatenates the number in the 00<country code><phone number> format.
        self.phone_code = phone_code
        # The H5 session token for ITSM. When sending a verification code by mobile phone number through an H5 session, pass this parameter together with `phone`.
        self.session = session
        # The name of the CloudMonitor workspace used when sending the verification code by contact ID. The H5 process uses the workspace in the session.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.contact_id is not None:
            result['contactId'] = self.contact_id

        if self.phone is not None:
            result['phone'] = self.phone

        if self.phone_code is not None:
            result['phoneCode'] = self.phone_code

        if self.session is not None:
            result['session'] = self.session

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contactId') is not None:
            self.contact_id = m.get('contactId')

        if m.get('phone') is not None:
            self.phone = m.get('phone')

        if m.get('phoneCode') is not None:
            self.phone_code = m.get('phoneCode')

        if m.get('session') is not None:
            self.session = m.get('session')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

