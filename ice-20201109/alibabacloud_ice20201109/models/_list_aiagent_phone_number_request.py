# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAIAgentPhoneNumberRequest(DaraModel):
    def __init__(
        self,
        number: str = None,
        page_number: int = None,
        page_size: int = None,
        status: int = None,
    ):
        # The phone number. Specify this parameter to directly query the corresponding number.
        self.number = number
        # The page number. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Default value: 50. Maximum value: 100.
        self.page_size = page_size
        # The status of the target phone number. Valid values:
        # 
        # - 1: Activation in progress.
        # 
        # - 2: Normal.
        #  
        # - 3: Unregistering.
        # 
        # - 4: Unregistered.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.number is not None:
            result['Number'] = self.number

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Number') is not None:
            self.number = m.get('Number')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

