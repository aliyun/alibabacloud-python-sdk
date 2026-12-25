# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DownloadControlMatchExpressionCondition(DaraModel):
    def __init__(
        self,
        ele_id: str = None,
        ele_item_no: str = None,
        ele_name: str = None,
        key: str = None,
        operate: str = None,
        val_str: str = None,
        val_type: str = None,
    ):
        self.ele_id = ele_id
        self.ele_item_no = ele_item_no
        self.ele_name = ele_name
        self.key = key
        self.operate = operate
        self.val_str = val_str
        self.val_type = val_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ele_id is not None:
            result['EleId'] = self.ele_id

        if self.ele_item_no is not None:
            result['EleItemNo'] = self.ele_item_no

        if self.ele_name is not None:
            result['EleName'] = self.ele_name

        if self.key is not None:
            result['Key'] = self.key

        if self.operate is not None:
            result['Operate'] = self.operate

        if self.val_str is not None:
            result['ValStr'] = self.val_str

        if self.val_type is not None:
            result['ValType'] = self.val_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EleId') is not None:
            self.ele_id = m.get('EleId')

        if m.get('EleItemNo') is not None:
            self.ele_item_no = m.get('EleItemNo')

        if m.get('EleName') is not None:
            self.ele_name = m.get('EleName')

        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Operate') is not None:
            self.operate = m.get('Operate')

        if m.get('ValStr') is not None:
            self.val_str = m.get('ValStr')

        if m.get('ValType') is not None:
            self.val_type = m.get('ValType')

        return self

