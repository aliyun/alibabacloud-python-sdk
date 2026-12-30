# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class WebofficeUser(DaraModel):
    def __init__(
        self,
        avatar: str = None,
        id: str = None,
        name: str = None,
    ):
        # The URL of the profile picture. This field is customizable. You can specify a business-related profile picture URL. The user information is displayed on the WebOffice page.
        self.avatar = avatar
        # The user ID. This field is customizable. You can specify a business-related user ID. The user information is displayed on the WebOffice page. The value consists of letters and digits and cannot exceed 15 characters in length.
        self.id = id
        # The username. This field is customizable. You can specify a business-related username. The user information is displayed on the WebOffice page. The naming rules are as follows:
        # 
        # - The value can contain only digits, uppercase and lowercase letters, hyphens (-), underscores (_), plus signs (+), forward slashes (/), equal signs (=), and at signs (@).
        # 
        # - The value cannot exceed 32 characters in length.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.avatar is not None:
            result['Avatar'] = self.avatar

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Avatar') is not None:
            self.avatar = m.get('Avatar')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

