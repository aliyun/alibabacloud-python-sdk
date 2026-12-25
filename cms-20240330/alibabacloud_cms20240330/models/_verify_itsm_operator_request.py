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
        self.contact_id = contact_id
        self.phone = phone
        self.phone_code = phone_code
        self.session = session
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

