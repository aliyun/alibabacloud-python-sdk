# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_airticketopen20230117 import models as main_models
from darabonba.model import DaraModel

class TicketQueryProductResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.TicketQueryProductResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The data.
        self.data = data
        # The error code.
        self.error_code = error_code
        # The error message.
        self.error_msg = error_msg
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_msg is not None:
            result['ErrorMsg'] = self.error_msg

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMsg') is not None:
            self.error_msg = m.get('ErrorMsg')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class TicketQueryProductResponseBodyData(DaraModel):
    def __init__(
        self,
        product: main_models.TicketQueryProductResponseBodyDataProduct = None,
    ):
        # The product.
        self.product = product

    def validate(self):
        if self.product:
            self.product.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.product is not None:
            result['Product'] = self.product.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Product') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProduct()
            self.product = temp_model.from_map(m.get('Product'))

        return self

class TicketQueryProductResponseBodyDataProduct(DaraModel):
    def __init__(
        self,
        booking_type: int = None,
        buy_rule: main_models.TicketQueryProductResponseBodyDataProductBuyRule = None,
        cost_include_remark: str = None,
        deliver_guarantee_minutes: int = None,
        description: str = None,
        images: List[str] = None,
        invoice_issuer_type: int = None,
        payment_limit_minutes: int = None,
        product_id: str = None,
        product_name: str = None,
        refund_rule: main_models.TicketQueryProductResponseBodyDataProductRefundRule = None,
        region: main_models.TicketQueryProductResponseBodyDataProductRegion = None,
        scenic_id: int = None,
        seller_agent: main_models.TicketQueryProductResponseBodyDataProductSellerAgent = None,
        session: main_models.TicketQueryProductResponseBodyDataProductSession = None,
        settle_price_calculate_type: int = None,
        spu: main_models.TicketQueryProductResponseBodyDataProductSpu = None,
        ticket_kind: main_models.TicketQueryProductResponseBodyDataProductTicketKind = None,
        use_rule: main_models.TicketQueryProductResponseBodyDataProductUseRule = None,
    ):
        # The booking type. Valid values: 1: Validity period type. 2: Reservation type.
        self.booking_type = booking_type
        # The product purchase rules.
        self.buy_rule = buy_rule
        # The supplementary description of cost inclusions.
        self.cost_include_remark = cost_include_remark
        # The ticket issuance guarantee period in minutes.
        self.deliver_guarantee_minutes = deliver_guarantee_minutes
        self.description = description
        # The product images.
        self.images = images
        # The invoice issuer type. Valid values: 1: Ali Travel. 2: Merchant.
        self.invoice_issuer_type = invoice_issuer_type
        # The payment time limit in minutes.
        self.payment_limit_minutes = payment_limit_minutes
        # The product ID.
        self.product_id = product_id
        # The product name.
        self.product_name = product_name
        # The product refund rules.
        self.refund_rule = refund_rule
        # The area.
        self.region = region
        # The scenic spot ID.
        self.scenic_id = scenic_id
        # The store information.
        self.seller_agent = seller_agent
        # The session.
        self.session = session
        # The settlement price calculation method. Valid values: 1: Suggested retail price. 2: Distribution price.
        self.settle_price_calculate_type = settle_price_calculate_type
        # The charge item.
        self.spu = spu
        # The ticket type.
        self.ticket_kind = ticket_kind
        # The product usage rules.
        self.use_rule = use_rule

    def validate(self):
        if self.buy_rule:
            self.buy_rule.validate()
        if self.refund_rule:
            self.refund_rule.validate()
        if self.region:
            self.region.validate()
        if self.seller_agent:
            self.seller_agent.validate()
        if self.session:
            self.session.validate()
        if self.spu:
            self.spu.validate()
        if self.ticket_kind:
            self.ticket_kind.validate()
        if self.use_rule:
            self.use_rule.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.booking_type is not None:
            result['BookingType'] = self.booking_type

        if self.buy_rule is not None:
            result['BuyRule'] = self.buy_rule.to_map()

        if self.cost_include_remark is not None:
            result['CostIncludeRemark'] = self.cost_include_remark

        if self.deliver_guarantee_minutes is not None:
            result['DeliverGuaranteeMinutes'] = self.deliver_guarantee_minutes

        if self.description is not None:
            result['Description'] = self.description

        if self.images is not None:
            result['Images'] = self.images

        if self.invoice_issuer_type is not None:
            result['InvoiceIssuerType'] = self.invoice_issuer_type

        if self.payment_limit_minutes is not None:
            result['PaymentLimitMinutes'] = self.payment_limit_minutes

        if self.product_id is not None:
            result['ProductId'] = self.product_id

        if self.product_name is not None:
            result['ProductName'] = self.product_name

        if self.refund_rule is not None:
            result['RefundRule'] = self.refund_rule.to_map()

        if self.region is not None:
            result['Region'] = self.region.to_map()

        if self.scenic_id is not None:
            result['ScenicId'] = self.scenic_id

        if self.seller_agent is not None:
            result['SellerAgent'] = self.seller_agent.to_map()

        if self.session is not None:
            result['Session'] = self.session.to_map()

        if self.settle_price_calculate_type is not None:
            result['SettlePriceCalculateType'] = self.settle_price_calculate_type

        if self.spu is not None:
            result['Spu'] = self.spu.to_map()

        if self.ticket_kind is not None:
            result['TicketKind'] = self.ticket_kind.to_map()

        if self.use_rule is not None:
            result['UseRule'] = self.use_rule.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BookingType') is not None:
            self.booking_type = m.get('BookingType')

        if m.get('BuyRule') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductBuyRule()
            self.buy_rule = temp_model.from_map(m.get('BuyRule'))

        if m.get('CostIncludeRemark') is not None:
            self.cost_include_remark = m.get('CostIncludeRemark')

        if m.get('DeliverGuaranteeMinutes') is not None:
            self.deliver_guarantee_minutes = m.get('DeliverGuaranteeMinutes')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Images') is not None:
            self.images = m.get('Images')

        if m.get('InvoiceIssuerType') is not None:
            self.invoice_issuer_type = m.get('InvoiceIssuerType')

        if m.get('PaymentLimitMinutes') is not None:
            self.payment_limit_minutes = m.get('PaymentLimitMinutes')

        if m.get('ProductId') is not None:
            self.product_id = m.get('ProductId')

        if m.get('ProductName') is not None:
            self.product_name = m.get('ProductName')

        if m.get('RefundRule') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductRefundRule()
            self.refund_rule = temp_model.from_map(m.get('RefundRule'))

        if m.get('Region') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductRegion()
            self.region = temp_model.from_map(m.get('Region'))

        if m.get('ScenicId') is not None:
            self.scenic_id = m.get('ScenicId')

        if m.get('SellerAgent') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductSellerAgent()
            self.seller_agent = temp_model.from_map(m.get('SellerAgent'))

        if m.get('Session') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductSession()
            self.session = temp_model.from_map(m.get('Session'))

        if m.get('SettlePriceCalculateType') is not None:
            self.settle_price_calculate_type = m.get('SettlePriceCalculateType')

        if m.get('Spu') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductSpu()
            self.spu = temp_model.from_map(m.get('Spu'))

        if m.get('TicketKind') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductTicketKind()
            self.ticket_kind = temp_model.from_map(m.get('TicketKind'))

        if m.get('UseRule') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductUseRule()
            self.use_rule = temp_model.from_map(m.get('UseRule'))

        return self

class TicketQueryProductResponseBodyDataProductUseRule(DaraModel):
    def __init__(
        self,
        effect_time_point_rule: main_models.TicketQueryProductResponseBodyDataProductUseRuleEffectTimePointRule = None,
        entry_address: str = None,
        entry_remark: str = None,
        entry_time_periods: List[main_models.TicketQueryProductResponseBodyDataProductUseRuleEntryTimePeriods] = None,
        entry_type: int = None,
        entry_with_voucher_rule: main_models.TicketQueryProductResponseBodyDataProductUseRuleEntryWithVoucherRule = None,
        need_assemble: bool = None,
        need_prebook: bool = None,
        other_note: str = None,
        pickups_rule: main_models.TicketQueryProductResponseBodyDataProductUseRulePickupsRule = None,
        validity_period_rule: main_models.TicketQueryProductResponseBodyDataProductUseRuleValidityPeriodRule = None,
    ):
        # The effective period point rule.
        self.effect_time_point_rule = effect_time_point_rule
        # The entry address.
        self.entry_address = entry_address
        # The entry instructions.
        self.entry_remark = entry_remark
        # The entry time periods.
        self.entry_time_periods = entry_time_periods
        # The entry method. Valid values: 1: Ticket pickup. 2: Voucher.
        self.entry_type = entry_type
        # The entry rules for using a voucher.
        self.entry_with_voucher_rule = entry_with_voucher_rule
        # Specifies whether group assembly is required for entry.
        self.need_assemble = need_assemble
        # Specifies whether advance booking is required for entry.
        self.need_prebook = need_prebook
        # The other precautions.
        self.other_note = other_note
        # The ticket pickup rules.
        self.pickups_rule = pickups_rule
        # The validity period rules.
        self.validity_period_rule = validity_period_rule

    def validate(self):
        if self.effect_time_point_rule:
            self.effect_time_point_rule.validate()
        if self.entry_time_periods:
            for v1 in self.entry_time_periods:
                 if v1:
                    v1.validate()
        if self.entry_with_voucher_rule:
            self.entry_with_voucher_rule.validate()
        if self.pickups_rule:
            self.pickups_rule.validate()
        if self.validity_period_rule:
            self.validity_period_rule.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.effect_time_point_rule is not None:
            result['EffectTimePointRule'] = self.effect_time_point_rule.to_map()

        if self.entry_address is not None:
            result['EntryAddress'] = self.entry_address

        if self.entry_remark is not None:
            result['EntryRemark'] = self.entry_remark

        result['EntryTimePeriods'] = []
        if self.entry_time_periods is not None:
            for k1 in self.entry_time_periods:
                result['EntryTimePeriods'].append(k1.to_map() if k1 else None)

        if self.entry_type is not None:
            result['EntryType'] = self.entry_type

        if self.entry_with_voucher_rule is not None:
            result['EntryWithVoucherRule'] = self.entry_with_voucher_rule.to_map()

        if self.need_assemble is not None:
            result['NeedAssemble'] = self.need_assemble

        if self.need_prebook is not None:
            result['NeedPrebook'] = self.need_prebook

        if self.other_note is not None:
            result['OtherNote'] = self.other_note

        if self.pickups_rule is not None:
            result['PickupsRule'] = self.pickups_rule.to_map()

        if self.validity_period_rule is not None:
            result['ValidityPeriodRule'] = self.validity_period_rule.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EffectTimePointRule') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductUseRuleEffectTimePointRule()
            self.effect_time_point_rule = temp_model.from_map(m.get('EffectTimePointRule'))

        if m.get('EntryAddress') is not None:
            self.entry_address = m.get('EntryAddress')

        if m.get('EntryRemark') is not None:
            self.entry_remark = m.get('EntryRemark')

        self.entry_time_periods = []
        if m.get('EntryTimePeriods') is not None:
            for k1 in m.get('EntryTimePeriods'):
                temp_model = main_models.TicketQueryProductResponseBodyDataProductUseRuleEntryTimePeriods()
                self.entry_time_periods.append(temp_model.from_map(k1))

        if m.get('EntryType') is not None:
            self.entry_type = m.get('EntryType')

        if m.get('EntryWithVoucherRule') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductUseRuleEntryWithVoucherRule()
            self.entry_with_voucher_rule = temp_model.from_map(m.get('EntryWithVoucherRule'))

        if m.get('NeedAssemble') is not None:
            self.need_assemble = m.get('NeedAssemble')

        if m.get('NeedPrebook') is not None:
            self.need_prebook = m.get('NeedPrebook')

        if m.get('OtherNote') is not None:
            self.other_note = m.get('OtherNote')

        if m.get('PickupsRule') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductUseRulePickupsRule()
            self.pickups_rule = temp_model.from_map(m.get('PickupsRule'))

        if m.get('ValidityPeriodRule') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductUseRuleValidityPeriodRule()
            self.validity_period_rule = temp_model.from_map(m.get('ValidityPeriodRule'))

        return self

class TicketQueryProductResponseBodyDataProductUseRuleValidityPeriodRule(DaraModel):
    def __init__(
        self,
        available_weeks: List[int] = None,
        from_: main_models.TicketQueryProductResponseBodyDataProductUseRuleValidityPeriodRuleFrom_ = None,
        to: main_models.TicketQueryProductResponseBodyDataProductUseRuleValidityPeriodRuleTo = None,
        unavailable_dates: List[str] = None,
    ):
        # The available days of the week. Valid values: 1 to 7, where 1 represents Monday and 7 represents Sunday.
        self.available_weeks = available_weeks
        # The start of the validity period. An empty value indicates negative infinity.
        self.from_ = from_
        # The end of the validity period. An empty value indicates positive infinity.
        self.to = to
        # The unavailable dates in the yyyy-MM-dd format.
        self.unavailable_dates = unavailable_dates

    def validate(self):
        if self.from_:
            self.from_.validate()
        if self.to:
            self.to.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.available_weeks is not None:
            result['AvailableWeeks'] = self.available_weeks

        if self.from_ is not None:
            result['From'] = self.from_.to_map()

        if self.to is not None:
            result['To'] = self.to.to_map()

        if self.unavailable_dates is not None:
            result['UnavailableDates'] = self.unavailable_dates

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AvailableWeeks') is not None:
            self.available_weeks = m.get('AvailableWeeks')

        if m.get('From') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductUseRuleValidityPeriodRuleFrom_()
            self.from_ = temp_model.from_map(m.get('From'))

        if m.get('To') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductUseRuleValidityPeriodRuleTo()
            self.to = temp_model.from_map(m.get('To'))

        if m.get('UnavailableDates') is not None:
            self.unavailable_dates = m.get('UnavailableDates')

        return self

class TicketQueryProductResponseBodyDataProductUseRuleValidityPeriodRuleTo(DaraModel):
    def __init__(
        self,
        anchor: int = None,
        fixed_time: str = None,
        offset_day_of_time: str = None,
        offset_unit: int = None,
        offset_value: int = None,
    ):
        # The anchor type. Valid values: 1: fixed time, 2: selected travel date, 3: ticketing time, 4: validity expiration date.
        self.anchor = anchor
        # The fixed time. This parameter is required when Anchor is set to 1. Format: yyyy-MM-dd.
        self.fixed_time = fixed_time
        # The time of day for the offset. Format: HH:MM.
        self.offset_day_of_time = offset_day_of_time
        # The offset unit. An empty value indicates no offset. Valid values: 1: days, 2: hours, 3: minutes.
        self.offset_unit = offset_unit
        # The offset value.
        self.offset_value = offset_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.anchor is not None:
            result['Anchor'] = self.anchor

        if self.fixed_time is not None:
            result['FixedTime'] = self.fixed_time

        if self.offset_day_of_time is not None:
            result['OffsetDayOfTime'] = self.offset_day_of_time

        if self.offset_unit is not None:
            result['OffsetUnit'] = self.offset_unit

        if self.offset_value is not None:
            result['OffsetValue'] = self.offset_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Anchor') is not None:
            self.anchor = m.get('Anchor')

        if m.get('FixedTime') is not None:
            self.fixed_time = m.get('FixedTime')

        if m.get('OffsetDayOfTime') is not None:
            self.offset_day_of_time = m.get('OffsetDayOfTime')

        if m.get('OffsetUnit') is not None:
            self.offset_unit = m.get('OffsetUnit')

        if m.get('OffsetValue') is not None:
            self.offset_value = m.get('OffsetValue')

        return self

class TicketQueryProductResponseBodyDataProductUseRuleValidityPeriodRuleFrom(DaraModel):
    def __init__(
        self,
        anchor: int = None,
        fixed_time: str = None,
        offset_day_of_time: str = None,
        offset_unit: int = None,
        offset_value: int = None,
    ):
        # The anchor type. Valid values: 1: fixed time, 2: selected travel date, 3: ticketing time, 4: validity expiration date.
        self.anchor = anchor
        # The fixed time. This parameter is required when Anchor is set to 1. Format: yyyy-MM-dd.
        self.fixed_time = fixed_time
        # The time of day for the offset. Format: HH:MM.
        self.offset_day_of_time = offset_day_of_time
        # The offset unit. An empty value indicates no offset. Valid values: 1: days, 2: hours, 3: minutes.
        self.offset_unit = offset_unit
        # The offset value.
        self.offset_value = offset_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.anchor is not None:
            result['Anchor'] = self.anchor

        if self.fixed_time is not None:
            result['FixedTime'] = self.fixed_time

        if self.offset_day_of_time is not None:
            result['OffsetDayOfTime'] = self.offset_day_of_time

        if self.offset_unit is not None:
            result['OffsetUnit'] = self.offset_unit

        if self.offset_value is not None:
            result['OffsetValue'] = self.offset_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Anchor') is not None:
            self.anchor = m.get('Anchor')

        if m.get('FixedTime') is not None:
            self.fixed_time = m.get('FixedTime')

        if m.get('OffsetDayOfTime') is not None:
            self.offset_day_of_time = m.get('OffsetDayOfTime')

        if m.get('OffsetUnit') is not None:
            self.offset_unit = m.get('OffsetUnit')

        if m.get('OffsetValue') is not None:
            self.offset_value = m.get('OffsetValue')

        return self

class TicketQueryProductResponseBodyDataProductUseRulePickupsRule(DaraModel):
    def __init__(
        self,
        pickups_address: str = None,
        voucher_remark: str = None,
        voucher_types: List[int] = None,
    ):
        # The list of ticket pickup addresses.
        self.pickups_address = pickups_address
        # The supplementary information for the voucher.
        self.voucher_remark = voucher_remark
        # The voucher types.
        self.voucher_types = voucher_types

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.pickups_address is not None:
            result['PickupsAddress'] = self.pickups_address

        if self.voucher_remark is not None:
            result['VoucherRemark'] = self.voucher_remark

        if self.voucher_types is not None:
            result['VoucherTypes'] = self.voucher_types

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PickupsAddress') is not None:
            self.pickups_address = m.get('PickupsAddress')

        if m.get('VoucherRemark') is not None:
            self.voucher_remark = m.get('VoucherRemark')

        if m.get('VoucherTypes') is not None:
            self.voucher_types = m.get('VoucherTypes')

        return self

class TicketQueryProductResponseBodyDataProductUseRuleEntryWithVoucherRule(DaraModel):
    def __init__(
        self,
        voucher_remark: str = None,
        voucher_types: List[int] = None,
    ):
        # The supplementary information for the voucher.
        self.voucher_remark = voucher_remark
        # The voucher types.
        self.voucher_types = voucher_types

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.voucher_remark is not None:
            result['VoucherRemark'] = self.voucher_remark

        if self.voucher_types is not None:
            result['VoucherTypes'] = self.voucher_types

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('VoucherRemark') is not None:
            self.voucher_remark = m.get('VoucherRemark')

        if m.get('VoucherTypes') is not None:
            self.voucher_types = m.get('VoucherTypes')

        return self

class TicketQueryProductResponseBodyDataProductUseRuleEntryTimePeriods(DaraModel):
    def __init__(
        self,
        begin_time: str = None,
        end_time: str = None,
    ):
        # The start time.
        self.begin_time = begin_time
        # The end time.
        self.end_time = end_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.begin_time is not None:
            result['BeginTime'] = self.begin_time

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BeginTime') is not None:
            self.begin_time = m.get('BeginTime')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        return self

class TicketQueryProductResponseBodyDataProductUseRuleEffectTimePointRule(DaraModel):
    def __init__(
        self,
        anchor: int = None,
        fixed_time: str = None,
        offset_day_of_time: str = None,
        offset_unit: int = None,
        offset_value: int = None,
    ):
        # The anchor type. Valid values: 1: fixed time, 2: selected travel date, 3: ticketing time, 4: validity expiration date.
        self.anchor = anchor
        # The fixed time. This parameter is required when Anchor is set to 1. Format: yyyy-MM-dd.
        self.fixed_time = fixed_time
        # The time of day for the offset. Format: HH:MM.
        self.offset_day_of_time = offset_day_of_time
        # The offset unit. An empty value indicates no offset. Valid values: 1: days, 2: hours, 3: minutes.
        self.offset_unit = offset_unit
        # The offset value.
        self.offset_value = offset_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.anchor is not None:
            result['Anchor'] = self.anchor

        if self.fixed_time is not None:
            result['FixedTime'] = self.fixed_time

        if self.offset_day_of_time is not None:
            result['OffsetDayOfTime'] = self.offset_day_of_time

        if self.offset_unit is not None:
            result['OffsetUnit'] = self.offset_unit

        if self.offset_value is not None:
            result['OffsetValue'] = self.offset_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Anchor') is not None:
            self.anchor = m.get('Anchor')

        if m.get('FixedTime') is not None:
            self.fixed_time = m.get('FixedTime')

        if m.get('OffsetDayOfTime') is not None:
            self.offset_day_of_time = m.get('OffsetDayOfTime')

        if m.get('OffsetUnit') is not None:
            self.offset_unit = m.get('OffsetUnit')

        if m.get('OffsetValue') is not None:
            self.offset_value = m.get('OffsetValue')

        return self

class TicketQueryProductResponseBodyDataProductTicketKind(DaraModel):
    def __init__(
        self,
        description: str = None,
        id: int = None,
        name: str = None,
    ):
        # The description.
        self.description = description
        # The ticket type ID.
        self.id = id
        # The ticket type name.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class TicketQueryProductResponseBodyDataProductSpu(DaraModel):
    def __init__(
        self,
        primary_type_name: str = None,
        reserve_detail: str = None,
        reserve_title: str = None,
        secondary_type_name: str = None,
        spu_id: int = None,
        spu_name: str = None,
    ):
        # The primary type name.
        self.primary_type_name = primary_type_name
        # The reservation details.
        self.reserve_detail = reserve_detail
        # The reservation title.
        self.reserve_title = reserve_title
        # The secondary type name.
        self.secondary_type_name = secondary_type_name
        # The charge item ID.
        self.spu_id = spu_id
        # The charge item name.
        self.spu_name = spu_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.primary_type_name is not None:
            result['PrimaryTypeName'] = self.primary_type_name

        if self.reserve_detail is not None:
            result['ReserveDetail'] = self.reserve_detail

        if self.reserve_title is not None:
            result['ReserveTitle'] = self.reserve_title

        if self.secondary_type_name is not None:
            result['SecondaryTypeName'] = self.secondary_type_name

        if self.spu_id is not None:
            result['SpuId'] = self.spu_id

        if self.spu_name is not None:
            result['SpuName'] = self.spu_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PrimaryTypeName') is not None:
            self.primary_type_name = m.get('PrimaryTypeName')

        if m.get('ReserveDetail') is not None:
            self.reserve_detail = m.get('ReserveDetail')

        if m.get('ReserveTitle') is not None:
            self.reserve_title = m.get('ReserveTitle')

        if m.get('SecondaryTypeName') is not None:
            self.secondary_type_name = m.get('SecondaryTypeName')

        if m.get('SpuId') is not None:
            self.spu_id = m.get('SpuId')

        if m.get('SpuName') is not None:
            self.spu_name = m.get('SpuName')

        return self

class TicketQueryProductResponseBodyDataProductSession(DaraModel):
    def __init__(
        self,
        session_end_time: str = None,
        session_name: str = None,
        session_start_time: str = None,
    ):
        # The session end time.
        self.session_end_time = session_end_time
        # The session name.
        self.session_name = session_name
        # The session start time.
        self.session_start_time = session_start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.session_end_time is not None:
            result['SessionEndTime'] = self.session_end_time

        if self.session_name is not None:
            result['SessionName'] = self.session_name

        if self.session_start_time is not None:
            result['SessionStartTime'] = self.session_start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SessionEndTime') is not None:
            self.session_end_time = m.get('SessionEndTime')

        if m.get('SessionName') is not None:
            self.session_name = m.get('SessionName')

        if m.get('SessionStartTime') is not None:
            self.session_start_time = m.get('SessionStartTime')

        return self

class TicketQueryProductResponseBodyDataProductSellerAgent(DaraModel):
    def __init__(
        self,
        agent_name: str = None,
        agent_type: int = None,
    ):
        # The store name.
        self.agent_name = agent_name
        # The store type. Valid values: 1: Self-operated. 2: Official flagship. 3: Third-party. A value of null indicates empty.
        self.agent_type = agent_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_name is not None:
            result['AgentName'] = self.agent_name

        if self.agent_type is not None:
            result['AgentType'] = self.agent_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentName') is not None:
            self.agent_name = m.get('AgentName')

        if m.get('AgentType') is not None:
            self.agent_type = m.get('AgentType')

        return self

class TicketQueryProductResponseBodyDataProductRegion(DaraModel):
    def __init__(
        self,
        name: str = None,
    ):
        # The area name.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class TicketQueryProductResponseBodyDataProductRefundRule(DaraModel):
    def __init__(
        self,
        refund_stage_rules: List[main_models.TicketQueryProductResponseBodyDataProductRefundRuleRefundStageRules] = None,
        refund_type: int = None,
    ):
        # The refund rules.
        self.refund_stage_rules = refund_stage_rules
        # The refund type. Valid values: 1: Refundable at any time. 2: Conditionally refundable. 3: Non-refundable.
        self.refund_type = refund_type

    def validate(self):
        if self.refund_stage_rules:
            for v1 in self.refund_stage_rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['RefundStageRules'] = []
        if self.refund_stage_rules is not None:
            for k1 in self.refund_stage_rules:
                result['RefundStageRules'].append(k1.to_map() if k1 else None)

        if self.refund_type is not None:
            result['RefundType'] = self.refund_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.refund_stage_rules = []
        if m.get('RefundStageRules') is not None:
            for k1 in m.get('RefundStageRules'):
                temp_model = main_models.TicketQueryProductResponseBodyDataProductRefundRuleRefundStageRules()
                self.refund_stage_rules.append(temp_model.from_map(k1))

        if m.get('RefundType') is not None:
            self.refund_type = m.get('RefundType')

        return self

class TicketQueryProductResponseBodyDataProductRefundRuleRefundStageRules(DaraModel):
    def __init__(
        self,
        fee: float = None,
        fee_base: int = None,
        fee_type: int = None,
        from_: main_models.TicketQueryProductResponseBodyDataProductRefundRuleRefundStageRulesFrom_ = None,
        to: main_models.TicketQueryProductResponseBodyDataProductRefundRuleRefundStageRulesTo = None,
    ):
        # The fee value. The semantics are determined by FeeType.
        self.fee = fee
        # The fee base. Valid values: 1: Single ticket. 2: Order.
        self.fee_base = fee_base
        # The refund fee type. Valid values: 1: Percentage. 2: Fixed amount.
        self.fee_type = fee_type
        # The start time of the stage. A value of null indicates no limit.
        self.from_ = from_
        # The end time of the stage. A value of null indicates no limit.
        self.to = to

    def validate(self):
        if self.from_:
            self.from_.validate()
        if self.to:
            self.to.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.fee is not None:
            result['Fee'] = self.fee

        if self.fee_base is not None:
            result['FeeBase'] = self.fee_base

        if self.fee_type is not None:
            result['FeeType'] = self.fee_type

        if self.from_ is not None:
            result['From'] = self.from_.to_map()

        if self.to is not None:
            result['To'] = self.to.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Fee') is not None:
            self.fee = m.get('Fee')

        if m.get('FeeBase') is not None:
            self.fee_base = m.get('FeeBase')

        if m.get('FeeType') is not None:
            self.fee_type = m.get('FeeType')

        if m.get('From') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductRefundRuleRefundStageRulesFrom_()
            self.from_ = temp_model.from_map(m.get('From'))

        if m.get('To') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductRefundRuleRefundStageRulesTo()
            self.to = temp_model.from_map(m.get('To'))

        return self

class TicketQueryProductResponseBodyDataProductRefundRuleRefundStageRulesTo(DaraModel):
    def __init__(
        self,
        anchor: int = None,
        fixed_time: str = None,
        offset_day_of_time: str = None,
        offset_unit: int = None,
        offset_value: int = None,
    ):
        # The anchor type. Valid values: 1: fixed time, 2: selected travel date, 3: ticketing time, 4: validity expiration date.
        self.anchor = anchor
        # The fixed time. This parameter is required when Anchor is set to 1. Format: yyyy-MM-dd.
        self.fixed_time = fixed_time
        # The time of day for the offset. Format: HH:MM.
        self.offset_day_of_time = offset_day_of_time
        # The offset unit. An empty value indicates no offset. Valid values: 1: days, 2: hours, 3: minutes.
        self.offset_unit = offset_unit
        # The offset value.
        self.offset_value = offset_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.anchor is not None:
            result['Anchor'] = self.anchor

        if self.fixed_time is not None:
            result['FixedTime'] = self.fixed_time

        if self.offset_day_of_time is not None:
            result['OffsetDayOfTime'] = self.offset_day_of_time

        if self.offset_unit is not None:
            result['OffsetUnit'] = self.offset_unit

        if self.offset_value is not None:
            result['OffsetValue'] = self.offset_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Anchor') is not None:
            self.anchor = m.get('Anchor')

        if m.get('FixedTime') is not None:
            self.fixed_time = m.get('FixedTime')

        if m.get('OffsetDayOfTime') is not None:
            self.offset_day_of_time = m.get('OffsetDayOfTime')

        if m.get('OffsetUnit') is not None:
            self.offset_unit = m.get('OffsetUnit')

        if m.get('OffsetValue') is not None:
            self.offset_value = m.get('OffsetValue')

        return self

class TicketQueryProductResponseBodyDataProductRefundRuleRefundStageRulesFrom(DaraModel):
    def __init__(
        self,
        anchor: int = None,
        fixed_time: str = None,
        offset_day_of_time: str = None,
        offset_unit: int = None,
        offset_value: int = None,
    ):
        # The anchor type. Valid values: 1: fixed time, 2: selected travel date, 3: ticketing time, 4: validity expiration date.
        self.anchor = anchor
        # The fixed time. This parameter is required when Anchor is set to 1. Format: yyyy-MM-dd.
        self.fixed_time = fixed_time
        # The time of day for the offset. Format: HH:MM.
        self.offset_day_of_time = offset_day_of_time
        # The offset unit. An empty value indicates no offset. Valid values: 1: days, 2: hours, 3: minutes.
        self.offset_unit = offset_unit
        # The offset value.
        self.offset_value = offset_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.anchor is not None:
            result['Anchor'] = self.anchor

        if self.fixed_time is not None:
            result['FixedTime'] = self.fixed_time

        if self.offset_day_of_time is not None:
            result['OffsetDayOfTime'] = self.offset_day_of_time

        if self.offset_unit is not None:
            result['OffsetUnit'] = self.offset_unit

        if self.offset_value is not None:
            result['OffsetValue'] = self.offset_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Anchor') is not None:
            self.anchor = m.get('Anchor')

        if m.get('FixedTime') is not None:
            self.fixed_time = m.get('FixedTime')

        if m.get('OffsetDayOfTime') is not None:
            self.offset_day_of_time = m.get('OffsetDayOfTime')

        if m.get('OffsetUnit') is not None:
            self.offset_unit = m.get('OffsetUnit')

        if m.get('OffsetValue') is not None:
            self.offset_value = m.get('OffsetValue')

        return self

class TicketQueryProductResponseBodyDataProductBuyRule(DaraModel):
    def __init__(
        self,
        ahead_buy_time_point_rule: main_models.TicketQueryProductResponseBodyDataProductBuyRuleAheadBuyTimePointRule = None,
        contact_rule: main_models.TicketQueryProductResponseBodyDataProductBuyRuleContactRule = None,
        cross_order_buy_quantity_limit_rules: List[main_models.TicketQueryProductResponseBodyDataProductBuyRuleCrossOrderBuyQuantityLimitRules] = None,
        per_order_buy_quantity_limit_rule: main_models.TicketQueryProductResponseBodyDataProductBuyRulePerOrderBuyQuantityLimitRule = None,
        traveler_rule: main_models.TicketQueryProductResponseBodyDataProductBuyRuleTravelerRule = None,
    ):
        # The advance purchase time rule.
        self.ahead_buy_time_point_rule = ahead_buy_time_point_rule
        # The contact rule.
        self.contact_rule = contact_rule
        # The cross-order purchase quantity limit rules.
        self.cross_order_buy_quantity_limit_rules = cross_order_buy_quantity_limit_rules
        # The per-order purchase quantity limit rule.
        self.per_order_buy_quantity_limit_rule = per_order_buy_quantity_limit_rule
        # The traveler rule.
        self.traveler_rule = traveler_rule

    def validate(self):
        if self.ahead_buy_time_point_rule:
            self.ahead_buy_time_point_rule.validate()
        if self.contact_rule:
            self.contact_rule.validate()
        if self.cross_order_buy_quantity_limit_rules:
            for v1 in self.cross_order_buy_quantity_limit_rules:
                 if v1:
                    v1.validate()
        if self.per_order_buy_quantity_limit_rule:
            self.per_order_buy_quantity_limit_rule.validate()
        if self.traveler_rule:
            self.traveler_rule.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ahead_buy_time_point_rule is not None:
            result['AheadBuyTimePointRule'] = self.ahead_buy_time_point_rule.to_map()

        if self.contact_rule is not None:
            result['ContactRule'] = self.contact_rule.to_map()

        result['CrossOrderBuyQuantityLimitRules'] = []
        if self.cross_order_buy_quantity_limit_rules is not None:
            for k1 in self.cross_order_buy_quantity_limit_rules:
                result['CrossOrderBuyQuantityLimitRules'].append(k1.to_map() if k1 else None)

        if self.per_order_buy_quantity_limit_rule is not None:
            result['PerOrderBuyQuantityLimitRule'] = self.per_order_buy_quantity_limit_rule.to_map()

        if self.traveler_rule is not None:
            result['TravelerRule'] = self.traveler_rule.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AheadBuyTimePointRule') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductBuyRuleAheadBuyTimePointRule()
            self.ahead_buy_time_point_rule = temp_model.from_map(m.get('AheadBuyTimePointRule'))

        if m.get('ContactRule') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductBuyRuleContactRule()
            self.contact_rule = temp_model.from_map(m.get('ContactRule'))

        self.cross_order_buy_quantity_limit_rules = []
        if m.get('CrossOrderBuyQuantityLimitRules') is not None:
            for k1 in m.get('CrossOrderBuyQuantityLimitRules'):
                temp_model = main_models.TicketQueryProductResponseBodyDataProductBuyRuleCrossOrderBuyQuantityLimitRules()
                self.cross_order_buy_quantity_limit_rules.append(temp_model.from_map(k1))

        if m.get('PerOrderBuyQuantityLimitRule') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductBuyRulePerOrderBuyQuantityLimitRule()
            self.per_order_buy_quantity_limit_rule = temp_model.from_map(m.get('PerOrderBuyQuantityLimitRule'))

        if m.get('TravelerRule') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductBuyRuleTravelerRule()
            self.traveler_rule = temp_model.from_map(m.get('TravelerRule'))

        return self

class TicketQueryProductResponseBodyDataProductBuyRuleTravelerRule(DaraModel):
    def __init__(
        self,
        crowd_limit_rules: List[main_models.TicketQueryProductResponseBodyDataProductBuyRuleTravelerRuleCrowdLimitRules] = None,
        crowd_quantity_limits: List[main_models.TicketQueryProductResponseBodyDataProductBuyRuleTravelerRuleCrowdQuantityLimits] = None,
        need_fill_traveler: bool = None,
        traveler_field_rule: main_models.TicketQueryProductResponseBodyDataProductBuyRuleTravelerRuleTravelerFieldRule = None,
        traveler_fill_dimension: int = None,
        traveler_quantity: int = None,
    ):
        # The crowd limit rules.
        self.crowd_limit_rules = crowd_limit_rules
        # The quantity limits for crowds.
        self.crowd_quantity_limits = crowd_quantity_limits
        # Specifies whether traveler information is required.
        self.need_fill_traveler = need_fill_traveler
        # The traveler field rule.
        self.traveler_field_rule = traveler_field_rule
        # The dimension for filling in traveler information. Valid values: 1: order dimension, 2: copy dimension.
        self.traveler_fill_dimension = traveler_fill_dimension
        # The number of travelers.
        self.traveler_quantity = traveler_quantity

    def validate(self):
        if self.crowd_limit_rules:
            for v1 in self.crowd_limit_rules:
                 if v1:
                    v1.validate()
        if self.crowd_quantity_limits:
            for v1 in self.crowd_quantity_limits:
                 if v1:
                    v1.validate()
        if self.traveler_field_rule:
            self.traveler_field_rule.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CrowdLimitRules'] = []
        if self.crowd_limit_rules is not None:
            for k1 in self.crowd_limit_rules:
                result['CrowdLimitRules'].append(k1.to_map() if k1 else None)

        result['CrowdQuantityLimits'] = []
        if self.crowd_quantity_limits is not None:
            for k1 in self.crowd_quantity_limits:
                result['CrowdQuantityLimits'].append(k1.to_map() if k1 else None)

        if self.need_fill_traveler is not None:
            result['NeedFillTraveler'] = self.need_fill_traveler

        if self.traveler_field_rule is not None:
            result['TravelerFieldRule'] = self.traveler_field_rule.to_map()

        if self.traveler_fill_dimension is not None:
            result['TravelerFillDimension'] = self.traveler_fill_dimension

        if self.traveler_quantity is not None:
            result['TravelerQuantity'] = self.traveler_quantity

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.crowd_limit_rules = []
        if m.get('CrowdLimitRules') is not None:
            for k1 in m.get('CrowdLimitRules'):
                temp_model = main_models.TicketQueryProductResponseBodyDataProductBuyRuleTravelerRuleCrowdLimitRules()
                self.crowd_limit_rules.append(temp_model.from_map(k1))

        self.crowd_quantity_limits = []
        if m.get('CrowdQuantityLimits') is not None:
            for k1 in m.get('CrowdQuantityLimits'):
                temp_model = main_models.TicketQueryProductResponseBodyDataProductBuyRuleTravelerRuleCrowdQuantityLimits()
                self.crowd_quantity_limits.append(temp_model.from_map(k1))

        if m.get('NeedFillTraveler') is not None:
            self.need_fill_traveler = m.get('NeedFillTraveler')

        if m.get('TravelerFieldRule') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductBuyRuleTravelerRuleTravelerFieldRule()
            self.traveler_field_rule = temp_model.from_map(m.get('TravelerFieldRule'))

        if m.get('TravelerFillDimension') is not None:
            self.traveler_fill_dimension = m.get('TravelerFillDimension')

        if m.get('TravelerQuantity') is not None:
            self.traveler_quantity = m.get('TravelerQuantity')

        return self

class TicketQueryProductResponseBodyDataProductBuyRuleTravelerRuleTravelerFieldRule(DaraModel):
    def __init__(
        self,
        birthday: bool = None,
        certificate: bool = None,
        certificate_types: List[int] = None,
        dialing_code: bool = None,
        email: bool = None,
        first_name: bool = None,
        gender: bool = None,
        last_name: bool = None,
        mobile: bool = None,
        name: bool = None,
        nationality: bool = None,
    ):
        # Specifies whether the traveler date of birth is required.
        self.birthday = birthday
        # Specifies whether the ID document is required.
        self.certificate = certificate
        # The supported ID document types. Valid values: 1: ID card, 2: passport, 3: student ID, 4: military ID, 5: Home Return Permit, 6: Mainland Travel Permit for Taiwan Residents, 7: Exit-Entry Permit for Travelling to and from Hong Kong and Macao, 8: International Seafarer Certificate, 9: Foreign Permanent Resident ID Card, 10: police officer ID, 11: soldier ID, 12: Exit-Entry Permit for Travelling to Taiwan, 13: Exit-Entry Permit for Taiwan, 14: household register, 15: birth certificate, 16: driver\"s license, 17: Residence Permit for Hong Kong and Macao Residents, 18: Residence Permit for Taiwan Residents, 1000: other.
        self.certificate_types = certificate_types
        # Specifies whether the international dialing code is required.
        self.dialing_code = dialing_code
        # Specifies whether the traveler email address is required.
        self.email = email
        # Specifies whether the traveler first name in English is required.
        self.first_name = first_name
        # Specifies whether gender is required.
        self.gender = gender
        # Specifies whether the traveler last name in English is required.
        self.last_name = last_name
        # Specifies whether the traveler mobile number is required.
        self.mobile = mobile
        # Specifies whether the traveler name is required.
        self.name = name
        # Specifies whether nationality is required.
        self.nationality = nationality

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.birthday is not None:
            result['Birthday'] = self.birthday

        if self.certificate is not None:
            result['Certificate'] = self.certificate

        if self.certificate_types is not None:
            result['CertificateTypes'] = self.certificate_types

        if self.dialing_code is not None:
            result['DialingCode'] = self.dialing_code

        if self.email is not None:
            result['Email'] = self.email

        if self.first_name is not None:
            result['FirstName'] = self.first_name

        if self.gender is not None:
            result['Gender'] = self.gender

        if self.last_name is not None:
            result['LastName'] = self.last_name

        if self.mobile is not None:
            result['Mobile'] = self.mobile

        if self.name is not None:
            result['Name'] = self.name

        if self.nationality is not None:
            result['Nationality'] = self.nationality

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Birthday') is not None:
            self.birthday = m.get('Birthday')

        if m.get('Certificate') is not None:
            self.certificate = m.get('Certificate')

        if m.get('CertificateTypes') is not None:
            self.certificate_types = m.get('CertificateTypes')

        if m.get('DialingCode') is not None:
            self.dialing_code = m.get('DialingCode')

        if m.get('Email') is not None:
            self.email = m.get('Email')

        if m.get('FirstName') is not None:
            self.first_name = m.get('FirstName')

        if m.get('Gender') is not None:
            self.gender = m.get('Gender')

        if m.get('LastName') is not None:
            self.last_name = m.get('LastName')

        if m.get('Mobile') is not None:
            self.mobile = m.get('Mobile')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Nationality') is not None:
            self.nationality = m.get('Nationality')

        return self

class TicketQueryProductResponseBodyDataProductBuyRuleTravelerRuleCrowdQuantityLimits(DaraModel):
    def __init__(
        self,
        name: str = None,
        quantity: int = None,
    ):
        # The crowd name.
        self.name = name
        # The quantity limits for crowds.
        self.quantity = quantity

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.quantity is not None:
            result['Quantity'] = self.quantity

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Quantity') is not None:
            self.quantity = m.get('Quantity')

        return self

class TicketQueryProductResponseBodyDataProductBuyRuleTravelerRuleCrowdLimitRules(DaraModel):
    def __init__(
        self,
        age_base_time_type: int = None,
        age_calculate_type: int = None,
        age_max: int = None,
        age_min: int = None,
        name: str = None,
    ):
        # The base time type for age calculation. Valid values: 1: order date, 2: travel date.
        self.age_base_time_type = age_base_time_type
        # The age calculation method. Valid values: 1: by birthday, 2: by year.
        self.age_calculate_type = age_calculate_type
        # The maximum age for the limit range. A value of null indicates no limit.
        self.age_max = age_max
        # The minimum age for the limit range. A value of null indicates no limit.
        self.age_min = age_min
        # The crowd name.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.age_base_time_type is not None:
            result['AgeBaseTimeType'] = self.age_base_time_type

        if self.age_calculate_type is not None:
            result['AgeCalculateType'] = self.age_calculate_type

        if self.age_max is not None:
            result['AgeMax'] = self.age_max

        if self.age_min is not None:
            result['AgeMin'] = self.age_min

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgeBaseTimeType') is not None:
            self.age_base_time_type = m.get('AgeBaseTimeType')

        if m.get('AgeCalculateType') is not None:
            self.age_calculate_type = m.get('AgeCalculateType')

        if m.get('AgeMax') is not None:
            self.age_max = m.get('AgeMax')

        if m.get('AgeMin') is not None:
            self.age_min = m.get('AgeMin')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class TicketQueryProductResponseBodyDataProductBuyRulePerOrderBuyQuantityLimitRule(DaraModel):
    def __init__(
        self,
        max_buy_quantity: int = None,
        min_buy_quantity: int = None,
    ):
        # The maximum purchase quantity.
        self.max_buy_quantity = max_buy_quantity
        # The minimum purchase quantity.
        self.min_buy_quantity = min_buy_quantity

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_buy_quantity is not None:
            result['MaxBuyQuantity'] = self.max_buy_quantity

        if self.min_buy_quantity is not None:
            result['MinBuyQuantity'] = self.min_buy_quantity

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxBuyQuantity') is not None:
            self.max_buy_quantity = m.get('MaxBuyQuantity')

        if m.get('MinBuyQuantity') is not None:
            self.min_buy_quantity = m.get('MinBuyQuantity')

        return self

class TicketQueryProductResponseBodyDataProductBuyRuleCrossOrderBuyQuantityLimitRules(DaraModel):
    def __init__(
        self,
        limit_day_type: int = None,
        limit_days: int = None,
        limit_period: int = None,
        limit_quantity_type: int = None,
        limit_type: int = None,
        max_buy_quantity: int = None,
    ):
        # The limit day type. Valid values: 1: Order date. 2: Travel date.
        self.limit_day_type = limit_day_type
        # The number of limit days. This parameter is specified when the limit period is set to custom days.
        self.limit_days = limit_days
        # The limit period. Valid values: 1: Current day. 2: Current week. 3: Current month. 4: Current quarter. 5: Current year. 6: Custom days.
        self.limit_period = limit_period
        # The limit quantity type. Valid values: 1: Number of orders. 2: Number of copies.
        self.limit_quantity_type = limit_quantity_type
        # The limit type. Valid values: 1: ID card. 2: Mobile phone number.
        self.limit_type = limit_type
        # The maximum purchase quantity.
        self.max_buy_quantity = max_buy_quantity

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.limit_day_type is not None:
            result['LimitDayType'] = self.limit_day_type

        if self.limit_days is not None:
            result['LimitDays'] = self.limit_days

        if self.limit_period is not None:
            result['LimitPeriod'] = self.limit_period

        if self.limit_quantity_type is not None:
            result['LimitQuantityType'] = self.limit_quantity_type

        if self.limit_type is not None:
            result['LimitType'] = self.limit_type

        if self.max_buy_quantity is not None:
            result['MaxBuyQuantity'] = self.max_buy_quantity

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LimitDayType') is not None:
            self.limit_day_type = m.get('LimitDayType')

        if m.get('LimitDays') is not None:
            self.limit_days = m.get('LimitDays')

        if m.get('LimitPeriod') is not None:
            self.limit_period = m.get('LimitPeriod')

        if m.get('LimitQuantityType') is not None:
            self.limit_quantity_type = m.get('LimitQuantityType')

        if m.get('LimitType') is not None:
            self.limit_type = m.get('LimitType')

        if m.get('MaxBuyQuantity') is not None:
            self.max_buy_quantity = m.get('MaxBuyQuantity')

        return self

class TicketQueryProductResponseBodyDataProductBuyRuleContactRule(DaraModel):
    def __init__(
        self,
        contact_field_rule: main_models.TicketQueryProductResponseBodyDataProductBuyRuleContactRuleContactFieldRule = None,
    ):
        # The contact field rule.
        self.contact_field_rule = contact_field_rule

    def validate(self):
        if self.contact_field_rule:
            self.contact_field_rule.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.contact_field_rule is not None:
            result['ContactFieldRule'] = self.contact_field_rule.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ContactFieldRule') is not None:
            temp_model = main_models.TicketQueryProductResponseBodyDataProductBuyRuleContactRuleContactFieldRule()
            self.contact_field_rule = temp_model.from_map(m.get('ContactFieldRule'))

        return self

class TicketQueryProductResponseBodyDataProductBuyRuleContactRuleContactFieldRule(DaraModel):
    def __init__(
        self,
        certificate: bool = None,
        certificate_types: List[int] = None,
        dialing_code: bool = None,
        email: bool = None,
        first_name: bool = None,
        last_name: bool = None,
        mobile: bool = None,
        name: bool = None,
    ):
        # Specifies whether the ID document is required.
        self.certificate = certificate
        # The supported ID document types. Valid values: 1: ID card, 2: passport, 3: student ID, 4: military ID, 5: Home Return Permit, 6: Mainland Travel Permit for Taiwan Residents, 7: Exit-Entry Permit for Travelling to and from Hong Kong and Macao, 8: International Seafarer Certificate, 9: Foreign Permanent Resident ID Card, 10: police officer ID, 11: soldier ID, 12: Exit-Entry Permit for Travelling to Taiwan, 13: Exit-Entry Permit for Taiwan, 14: household register, 15: birth certificate, 16: driver\"s license, 17: Residence Permit for Hong Kong and Macao Residents, 18: Residence Permit for Taiwan Residents, 1000: other.
        self.certificate_types = certificate_types
        # Specifies whether the international dialing code is required.
        self.dialing_code = dialing_code
        # Specifies whether the email address is required.
        self.email = email
        # Specifies whether the first name in English is required.
        self.first_name = first_name
        # Specifies whether the last name in English is required.
        self.last_name = last_name
        # Specifies whether the mobile number is required.
        self.mobile = mobile
        # Specifies whether the name is required.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.certificate is not None:
            result['Certificate'] = self.certificate

        if self.certificate_types is not None:
            result['CertificateTypes'] = self.certificate_types

        if self.dialing_code is not None:
            result['DialingCode'] = self.dialing_code

        if self.email is not None:
            result['Email'] = self.email

        if self.first_name is not None:
            result['FirstName'] = self.first_name

        if self.last_name is not None:
            result['LastName'] = self.last_name

        if self.mobile is not None:
            result['Mobile'] = self.mobile

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Certificate') is not None:
            self.certificate = m.get('Certificate')

        if m.get('CertificateTypes') is not None:
            self.certificate_types = m.get('CertificateTypes')

        if m.get('DialingCode') is not None:
            self.dialing_code = m.get('DialingCode')

        if m.get('Email') is not None:
            self.email = m.get('Email')

        if m.get('FirstName') is not None:
            self.first_name = m.get('FirstName')

        if m.get('LastName') is not None:
            self.last_name = m.get('LastName')

        if m.get('Mobile') is not None:
            self.mobile = m.get('Mobile')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class TicketQueryProductResponseBodyDataProductBuyRuleAheadBuyTimePointRule(DaraModel):
    def __init__(
        self,
        anchor: int = None,
        fixed_time: str = None,
        offset_day_of_time: str = None,
        offset_unit: int = None,
        offset_value: int = None,
    ):
        # The anchor type. Valid values: 1: fixed time, 2: selected travel date, 3: ticketing time, 4: validity expiration date.
        self.anchor = anchor
        # The fixed time. This parameter is required when Anchor is set to 1. Format: yyyy-MM-dd.
        self.fixed_time = fixed_time
        # The time of day for the offset. Format: HH:MM.
        self.offset_day_of_time = offset_day_of_time
        # The offset unit. An empty value indicates no offset. Valid values: 1: days, 2: hours, 3: minutes.
        self.offset_unit = offset_unit
        # The offset value.
        self.offset_value = offset_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.anchor is not None:
            result['Anchor'] = self.anchor

        if self.fixed_time is not None:
            result['FixedTime'] = self.fixed_time

        if self.offset_day_of_time is not None:
            result['OffsetDayOfTime'] = self.offset_day_of_time

        if self.offset_unit is not None:
            result['OffsetUnit'] = self.offset_unit

        if self.offset_value is not None:
            result['OffsetValue'] = self.offset_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Anchor') is not None:
            self.anchor = m.get('Anchor')

        if m.get('FixedTime') is not None:
            self.fixed_time = m.get('FixedTime')

        if m.get('OffsetDayOfTime') is not None:
            self.offset_day_of_time = m.get('OffsetDayOfTime')

        if m.get('OffsetUnit') is not None:
            self.offset_unit = m.get('OffsetUnit')

        if m.get('OffsetValue') is not None:
            self.offset_value = m.get('OffsetValue')

        return self

