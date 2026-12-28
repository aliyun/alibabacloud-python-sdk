# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class VerifyItsmOperatorRequest(DaraModel):
    def __init__(
        self,
        contact_id: str = None,
        phone: str = None,
        phone_code: str = None,
        session: str = None,
        workspace: str = None,
    ):
        # The ID of the contact in the CloudMonitor Event Center, which is used to look up the mobile phone number that receives the verification code based on the contact.
        self.contact_id = contact_id
        # The mobile phone number used for H5 verification. The number must be the same as the registered and verified mobile phone number of the contact. The country or region code is specified by `phoneCode`.
        self.phone = phone
        # The country code of the phone number, such as 86, 852, or 65. If this parameter is not specified or is set to 86, the number is considered a phone number in the Chinese mainland. If the value is not 86, the downstream service concatenates the number in the 00<country code><phone number> format.
        self.phone_code = phone_code
        # The H5 session credential in the event notification. This parameter must be passed together with `phone` when verification is performed by using a mobile phone number.
        self.session = session
        # The workspace identifier of the CloudMonitor Event Center.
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

