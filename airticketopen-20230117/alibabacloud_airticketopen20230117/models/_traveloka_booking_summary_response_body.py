# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_airticketopen20230117 import models as main_models
from darabonba.model import DaraModel

class TravelokaBookingSummaryResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.TravelokaBookingSummaryResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        request_id: str = None,
        success: bool = None,
        tracer_id: str = None,
    ):
        self.data = data
        self.error_code = error_code
        self.error_msg = error_msg
        self.request_id = request_id
        self.success = success
        self.tracer_id = tracer_id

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

        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.TravelokaBookingSummaryResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMsg') is not None:
            self.error_msg = m.get('ErrorMsg')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        return self

class TravelokaBookingSummaryResponseBodyData(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        booking_token: str = None,
        guests: List[main_models.TravelokaBookingSummaryResponseBodyDataGuests] = None,
        issuance_id: str = None,
        provider_hotel_id: str = None,
        provider_room_booking_summary_list: List[main_models.TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryList] = None,
        status: str = None,
        total_rate: main_models.TravelokaBookingSummaryResponseBodyDataTotalRate = None,
        unique_id: str = None,
    ):
        self.tracer_id = tracer_id
        self.booking_token = booking_token
        self.guests = guests
        self.issuance_id = issuance_id
        self.provider_hotel_id = provider_hotel_id
        self.provider_room_booking_summary_list = provider_room_booking_summary_list
        self.status = status
        self.total_rate = total_rate
        self.unique_id = unique_id

    def validate(self):
        if self.guests:
            for v1 in self.guests:
                 if v1:
                    v1.validate()
        if self.provider_room_booking_summary_list:
            for v1 in self.provider_room_booking_summary_list:
                 if v1:
                    v1.validate()
        if self.total_rate:
            self.total_rate.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        if self.booking_token is not None:
            result['bookingToken'] = self.booking_token

        result['guests'] = []
        if self.guests is not None:
            for k1 in self.guests:
                result['guests'].append(k1.to_map() if k1 else None)

        if self.issuance_id is not None:
            result['issuanceId'] = self.issuance_id

        if self.provider_hotel_id is not None:
            result['providerHotelId'] = self.provider_hotel_id

        result['providerRoomBookingSummaryList'] = []
        if self.provider_room_booking_summary_list is not None:
            for k1 in self.provider_room_booking_summary_list:
                result['providerRoomBookingSummaryList'].append(k1.to_map() if k1 else None)

        if self.status is not None:
            result['status'] = self.status

        if self.total_rate is not None:
            result['totalRate'] = self.total_rate.to_map()

        if self.unique_id is not None:
            result['uniqueId'] = self.unique_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('bookingToken') is not None:
            self.booking_token = m.get('bookingToken')

        self.guests = []
        if m.get('guests') is not None:
            for k1 in m.get('guests'):
                temp_model = main_models.TravelokaBookingSummaryResponseBodyDataGuests()
                self.guests.append(temp_model.from_map(k1))

        if m.get('issuanceId') is not None:
            self.issuance_id = m.get('issuanceId')

        if m.get('providerHotelId') is not None:
            self.provider_hotel_id = m.get('providerHotelId')

        self.provider_room_booking_summary_list = []
        if m.get('providerRoomBookingSummaryList') is not None:
            for k1 in m.get('providerRoomBookingSummaryList'):
                temp_model = main_models.TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryList()
                self.provider_room_booking_summary_list.append(temp_model.from_map(k1))

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('totalRate') is not None:
            temp_model = main_models.TravelokaBookingSummaryResponseBodyDataTotalRate()
            self.total_rate = temp_model.from_map(m.get('totalRate'))

        if m.get('uniqueId') is not None:
            self.unique_id = m.get('uniqueId')

        return self

class TravelokaBookingSummaryResponseBodyDataTotalRate(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        currency: str = None,
        fees: float = None,
        taxes: float = None,
        total_fare: float = None,
    ):
        self.tracer_id = tracer_id
        self.currency = currency
        self.fees = fees
        self.taxes = taxes
        self.total_fare = total_fare

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        if self.currency is not None:
            result['currency'] = self.currency

        if self.fees is not None:
            result['fees'] = self.fees

        if self.taxes is not None:
            result['taxes'] = self.taxes

        if self.total_fare is not None:
            result['totalFare'] = self.total_fare

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('currency') is not None:
            self.currency = m.get('currency')

        if m.get('fees') is not None:
            self.fees = m.get('fees')

        if m.get('taxes') is not None:
            self.taxes = m.get('taxes')

        if m.get('totalFare') is not None:
            self.total_fare = m.get('totalFare')

        return self

class TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryList(DaraModel):
    def __init__(
        self,
        availability_token: str = None,
        cancellation_policy: main_models.TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryListCancellationPolicy = None,
        meal_plan: main_models.TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryListMealPlan = None,
        num_adults: int = None,
        num_children: int = None,
        provider_hotel_room_id: str = None,
        refundable: bool = None,
        room_booking_id: str = None,
        selling_rate: main_models.TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryListSellingRate = None,
        status: str = None,
    ):
        self.availability_token = availability_token
        self.cancellation_policy = cancellation_policy
        self.meal_plan = meal_plan
        self.num_adults = num_adults
        self.num_children = num_children
        self.provider_hotel_room_id = provider_hotel_room_id
        self.refundable = refundable
        self.room_booking_id = room_booking_id
        self.selling_rate = selling_rate
        self.status = status

    def validate(self):
        if self.cancellation_policy:
            self.cancellation_policy.validate()
        if self.meal_plan:
            self.meal_plan.validate()
        if self.selling_rate:
            self.selling_rate.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.availability_token is not None:
            result['availabilityToken'] = self.availability_token

        if self.cancellation_policy is not None:
            result['cancellationPolicy'] = self.cancellation_policy.to_map()

        if self.meal_plan is not None:
            result['mealPlan'] = self.meal_plan.to_map()

        if self.num_adults is not None:
            result['numAdults'] = self.num_adults

        if self.num_children is not None:
            result['numChildren'] = self.num_children

        if self.provider_hotel_room_id is not None:
            result['providerHotelRoomId'] = self.provider_hotel_room_id

        if self.refundable is not None:
            result['refundable'] = self.refundable

        if self.room_booking_id is not None:
            result['roomBookingId'] = self.room_booking_id

        if self.selling_rate is not None:
            result['sellingRate'] = self.selling_rate.to_map()

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('availabilityToken') is not None:
            self.availability_token = m.get('availabilityToken')

        if m.get('cancellationPolicy') is not None:
            temp_model = main_models.TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryListCancellationPolicy()
            self.cancellation_policy = temp_model.from_map(m.get('cancellationPolicy'))

        if m.get('mealPlan') is not None:
            temp_model = main_models.TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryListMealPlan()
            self.meal_plan = temp_model.from_map(m.get('mealPlan'))

        if m.get('numAdults') is not None:
            self.num_adults = m.get('numAdults')

        if m.get('numChildren') is not None:
            self.num_children = m.get('numChildren')

        if m.get('providerHotelRoomId') is not None:
            self.provider_hotel_room_id = m.get('providerHotelRoomId')

        if m.get('refundable') is not None:
            self.refundable = m.get('refundable')

        if m.get('roomBookingId') is not None:
            self.room_booking_id = m.get('roomBookingId')

        if m.get('sellingRate') is not None:
            temp_model = main_models.TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryListSellingRate()
            self.selling_rate = temp_model.from_map(m.get('sellingRate'))

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryListSellingRate(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        currency: str = None,
        fees: float = None,
        taxes: float = None,
        total_fare: float = None,
    ):
        self.tracer_id = tracer_id
        self.currency = currency
        self.fees = fees
        self.taxes = taxes
        self.total_fare = total_fare

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        if self.currency is not None:
            result['currency'] = self.currency

        if self.fees is not None:
            result['fees'] = self.fees

        if self.taxes is not None:
            result['taxes'] = self.taxes

        if self.total_fare is not None:
            result['totalFare'] = self.total_fare

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('currency') is not None:
            self.currency = m.get('currency')

        if m.get('fees') is not None:
            self.fees = m.get('fees')

        if m.get('taxes') is not None:
            self.taxes = m.get('taxes')

        if m.get('totalFare') is not None:
            self.total_fare = m.get('totalFare')

        return self

class TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryListMealPlan(DaraModel):
    def __init__(
        self,
        code: str = None,
        pax: main_models.TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryListMealPlanPax = None,
    ):
        self.code = code
        self.pax = pax

    def validate(self):
        if self.pax:
            self.pax.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.pax is not None:
            result['pax'] = self.pax.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('pax') is not None:
            temp_model = main_models.TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryListMealPlanPax()
            self.pax = temp_model.from_map(m.get('pax'))

        return self

class TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryListMealPlanPax(DaraModel):
    def __init__(
        self,
        adults: int = None,
    ):
        self.adults = adults

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.adults is not None:
            result['adults'] = self.adults

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('adults') is not None:
            self.adults = m.get('adults')

        return self

class TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryListCancellationPolicy(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        provider_cancellation_policy_info_list: List[main_models.TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryListCancellationPolicyProviderCancellationPolicyInfoList] = None,
    ):
        self.tracer_id = tracer_id
        self.provider_cancellation_policy_info_list = provider_cancellation_policy_info_list

    def validate(self):
        if self.provider_cancellation_policy_info_list:
            for v1 in self.provider_cancellation_policy_info_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        result['providerCancellationPolicyInfoList'] = []
        if self.provider_cancellation_policy_info_list is not None:
            for k1 in self.provider_cancellation_policy_info_list:
                result['providerCancellationPolicyInfoList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        self.provider_cancellation_policy_info_list = []
        if m.get('providerCancellationPolicyInfoList') is not None:
            for k1 in m.get('providerCancellationPolicyInfoList'):
                temp_model = main_models.TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryListCancellationPolicyProviderCancellationPolicyInfoList()
                self.provider_cancellation_policy_info_list.append(temp_model.from_map(k1))

        return self

class TravelokaBookingSummaryResponseBodyDataProviderRoomBookingSummaryListCancellationPolicyProviderCancellationPolicyInfoList(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        cancel_date_time: str = None,
        cancellation_fee: float = None,
        currency: str = None,
        night_count: int = None,
    ):
        self.tracer_id = tracer_id
        self.cancel_date_time = cancel_date_time
        self.cancellation_fee = cancellation_fee
        self.currency = currency
        self.night_count = night_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        if self.cancel_date_time is not None:
            result['cancelDateTime'] = self.cancel_date_time

        if self.cancellation_fee is not None:
            result['cancellationFee'] = self.cancellation_fee

        if self.currency is not None:
            result['currency'] = self.currency

        if self.night_count is not None:
            result['nightCount'] = self.night_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('cancelDateTime') is not None:
            self.cancel_date_time = m.get('cancelDateTime')

        if m.get('cancellationFee') is not None:
            self.cancellation_fee = m.get('cancellationFee')

        if m.get('currency') is not None:
            self.currency = m.get('currency')

        if m.get('nightCount') is not None:
            self.night_count = m.get('nightCount')

        return self

class TravelokaBookingSummaryResponseBodyDataGuests(DaraModel):
    def __init__(
        self,
        tracer_id: str = None,
        first_name: str = None,
        last_name: str = None,
        title: str = None,
    ):
        self.tracer_id = tracer_id
        self.first_name = first_name
        self.last_name = last_name
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tracer_id is not None:
            result['TracerId'] = self.tracer_id

        if self.first_name is not None:
            result['firstName'] = self.first_name

        if self.last_name is not None:
            result['lastName'] = self.last_name

        if self.title is not None:
            result['title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TracerId') is not None:
            self.tracer_id = m.get('TracerId')

        if m.get('firstName') is not None:
            self.first_name = m.get('firstName')

        if m.get('lastName') is not None:
            self.last_name = m.get('lastName')

        if m.get('title') is not None:
            self.title = m.get('title')

        return self

