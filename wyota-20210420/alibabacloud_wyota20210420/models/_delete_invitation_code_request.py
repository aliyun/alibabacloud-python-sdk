# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteInvitationCodeRequest(DaraModel):
    def __init__(
        self,
        invitation_code: str = None,
    ):
        # The desktop client management invitation code to delete.
        self.invitation_code = invitation_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.invitation_code is not None:
            result['InvitationCode'] = self.invitation_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InvitationCode') is not None:
            self.invitation_code = m.get('InvitationCode')

        return self

