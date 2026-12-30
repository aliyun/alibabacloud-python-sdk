# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_promotion20161220 import models as main_models
from darabonba.model import DaraModel

class FindLatestUserCodeResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.FindLatestUserCodeResponseBodyData = None,
        msg: str = None,
    ):
        self.code = code
        self.data = data
        self.msg = msg

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.msg is not None:
            result['msg'] = self.msg

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.FindLatestUserCodeResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('msg') is not None:
            self.msg = m.get('msg')

        return self

class FindLatestUserCodeResponseBodyData(DaraModel):
    def __init__(
        self,
        promotion_code: List[main_models.FindLatestUserCodeResponseBodyDataPromotionCode] = None,
    ):
        self.promotion_code = promotion_code

    def validate(self):
        if self.promotion_code:
            for v1 in self.promotion_code:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['PromotionCode'] = []
        if self.promotion_code is not None:
            for k1 in self.promotion_code:
                result['PromotionCode'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.promotion_code = []
        if m.get('PromotionCode') is not None:
            for k1 in m.get('PromotionCode'):
                temp_model = main_models.FindLatestUserCodeResponseBodyDataPromotionCode()
                self.promotion_code.append(temp_model.from_map(k1))

        return self



class FindLatestUserCodeResponseBodyDataPromotionCode(DaraModel):
    def __init__(
        self,
        activity_code: str = None,
        effective_time: str = None,
        expire_time: str = None,
        id: int = None,
        niche: int = None,
        owner_hid: int = None,
        owner_id: int = None,
        promotion_code: str = None,
        restrict_all_user: int = None,
        restrict_single_user: int = None,
        suitable_crow: int = None,
    ):
        self.activity_code = activity_code
        self.effective_time = effective_time
        self.expire_time = expire_time
        self.id = id
        self.niche = niche
        self.owner_hid = owner_hid
        self.owner_id = owner_id
        self.promotion_code = promotion_code
        self.restrict_all_user = restrict_all_user
        self.restrict_single_user = restrict_single_user
        self.suitable_crow = suitable_crow

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.activity_code is not None:
            result['activityCode'] = self.activity_code

        if self.effective_time is not None:
            result['effectiveTime'] = self.effective_time

        if self.expire_time is not None:
            result['expireTime'] = self.expire_time

        if self.id is not None:
            result['id'] = self.id

        if self.niche is not None:
            result['niche'] = self.niche

        if self.owner_hid is not None:
            result['ownerHid'] = self.owner_hid

        if self.owner_id is not None:
            result['ownerId'] = self.owner_id

        if self.promotion_code is not None:
            result['promotionCode'] = self.promotion_code

        if self.restrict_all_user is not None:
            result['restrictAllUser'] = self.restrict_all_user

        if self.restrict_single_user is not None:
            result['restrictSingleUser'] = self.restrict_single_user

        if self.suitable_crow is not None:
            result['suitableCrow'] = self.suitable_crow

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('activityCode') is not None:
            self.activity_code = m.get('activityCode')

        if m.get('effectiveTime') is not None:
            self.effective_time = m.get('effectiveTime')

        if m.get('expireTime') is not None:
            self.expire_time = m.get('expireTime')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('niche') is not None:
            self.niche = m.get('niche')

        if m.get('ownerHid') is not None:
            self.owner_hid = m.get('ownerHid')

        if m.get('ownerId') is not None:
            self.owner_id = m.get('ownerId')

        if m.get('promotionCode') is not None:
            self.promotion_code = m.get('promotionCode')

        if m.get('restrictAllUser') is not None:
            self.restrict_all_user = m.get('restrictAllUser')

        if m.get('restrictSingleUser') is not None:
            self.restrict_single_user = m.get('restrictSingleUser')

        if m.get('suitableCrow') is not None:
            self.suitable_crow = m.get('suitableCrow')

        return self

