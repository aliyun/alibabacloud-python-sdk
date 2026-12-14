# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_domain20180129 import models as main_models
from darabonba.model import DaraModel

class SaveBatchTaskForCreatingOrderRedeemRequest(DaraModel):
    def __init__(
        self,
        coupon_no: str = None,
        lang: str = None,
        order_redeem_param: List[main_models.SaveBatchTaskForCreatingOrderRedeemRequestOrderRedeemParam] = None,
        promotion_no: str = None,
        use_coupon: bool = None,
        use_promotion: bool = None,
        user_client_ip: str = None,
    ):
        # The voucher number.
        self.coupon_no = coupon_no
        # The language of the error message returned by the API operation. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        # 
        # Default value: **en**.
        self.lang = lang
        # The list of task details.
        # 
        # This parameter is required.
        self.order_redeem_param = order_redeem_param
        # The coupon number.
        self.promotion_no = promotion_no
        # Specifies whether to use a voucher. Valid values:
        # 
        # - **false**: No.
        # - **true**: Yes.
        self.use_coupon = use_coupon
        # Specifies whether to use a coupon. Valid values:
        # 
        # - **false**: No.
        # - **true**: Yes.
        self.use_promotion = use_promotion
        # The IP address of the user. You can set this parameter to **127.0.0.1**.
        self.user_client_ip = user_client_ip

    def validate(self):
        if self.order_redeem_param:
            for v1 in self.order_redeem_param:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.coupon_no is not None:
            result['CouponNo'] = self.coupon_no

        if self.lang is not None:
            result['Lang'] = self.lang

        result['OrderRedeemParam'] = []
        if self.order_redeem_param is not None:
            for k1 in self.order_redeem_param:
                result['OrderRedeemParam'].append(k1.to_map() if k1 else None)

        if self.promotion_no is not None:
            result['PromotionNo'] = self.promotion_no

        if self.use_coupon is not None:
            result['UseCoupon'] = self.use_coupon

        if self.use_promotion is not None:
            result['UsePromotion'] = self.use_promotion

        if self.user_client_ip is not None:
            result['UserClientIp'] = self.user_client_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CouponNo') is not None:
            self.coupon_no = m.get('CouponNo')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        self.order_redeem_param = []
        if m.get('OrderRedeemParam') is not None:
            for k1 in m.get('OrderRedeemParam'):
                temp_model = main_models.SaveBatchTaskForCreatingOrderRedeemRequestOrderRedeemParam()
                self.order_redeem_param.append(temp_model.from_map(k1))

        if m.get('PromotionNo') is not None:
            self.promotion_no = m.get('PromotionNo')

        if m.get('UseCoupon') is not None:
            self.use_coupon = m.get('UseCoupon')

        if m.get('UsePromotion') is not None:
            self.use_promotion = m.get('UsePromotion')

        if m.get('UserClientIp') is not None:
            self.user_client_ip = m.get('UserClientIp')

        return self

class SaveBatchTaskForCreatingOrderRedeemRequestOrderRedeemParam(DaraModel):
    def __init__(
        self,
        current_expiration_date: int = None,
        domain_name: str = None,
    ):
        # The current expiration date of the domain name. The value is calculated as the number of milliseconds between 00:00:00 UTC on January 1, 1970 and the current expiration date of the domain name.
        self.current_expiration_date = current_expiration_date
        # The domain name. If multiple domain names are involved, pass a list of domain names. You can obtain the domain name list by calling the [QueryDomainList](https://help.aliyun.com/document_detail/67712.html) operation.
        self.domain_name = domain_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_expiration_date is not None:
            result['CurrentExpirationDate'] = self.current_expiration_date

        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentExpirationDate') is not None:
            self.current_expiration_date = m.get('CurrentExpirationDate')

        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        return self

