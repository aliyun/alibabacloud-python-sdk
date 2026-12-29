# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_airticketopen20230117 import models as main_models
from darabonba.model import DaraModel

class TravelokaHotelOperationV2ResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.TravelokaHotelOperationV2ResponseBodyData = None,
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
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyData()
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

class TravelokaHotelOperationV2ResponseBodyData(DaraModel):
    def __init__(
        self,
        errors: List[main_models.TravelokaHotelOperationV2ResponseBodyDataErrors] = None,
        hotels: List[main_models.TravelokaHotelOperationV2ResponseBodyDataHotels] = None,
    ):
        self.errors = errors
        self.hotels = hotels

    def validate(self):
        if self.errors:
            for v1 in self.errors:
                 if v1:
                    v1.validate()
        if self.hotels:
            for v1 in self.hotels:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['errors'] = []
        if self.errors is not None:
            for k1 in self.errors:
                result['errors'].append(k1.to_map() if k1 else None)

        result['hotels'] = []
        if self.hotels is not None:
            for k1 in self.hotels:
                result['hotels'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.errors = []
        if m.get('errors') is not None:
            for k1 in m.get('errors'):
                temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataErrors()
                self.errors.append(temp_model.from_map(k1))

        self.hotels = []
        if m.get('hotels') is not None:
            for k1 in m.get('hotels'):
                temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotels()
                self.hotels.append(temp_model.from_map(k1))

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotels(DaraModel):
    def __init__(
        self,
        property: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsProperty = None,
        provider_id: str = None,
        rooms: List[main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRooms] = None,
    ):
        self.property = property
        self.provider_id = provider_id
        self.rooms = rooms

    def validate(self):
        if self.property:
            self.property.validate()
        if self.rooms:
            for v1 in self.rooms:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.property is not None:
            result['property'] = self.property.to_map()

        if self.provider_id is not None:
            result['providerId'] = self.provider_id

        result['rooms'] = []
        if self.rooms is not None:
            for k1 in self.rooms:
                result['rooms'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('property') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsProperty()
            self.property = temp_model.from_map(m.get('property'))

        if m.get('providerId') is not None:
            self.provider_id = m.get('providerId')

        self.rooms = []
        if m.get('rooms') is not None:
            for k1 in m.get('rooms'):
                temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRooms()
                self.rooms.append(temp_model.from_map(k1))

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsRooms(DaraModel):
    def __init__(
        self,
        provider_property_id: str = None,
        provider_room_id: str = None,
        room_description: str = None,
        room_facilities: List[main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomFacilities] = None,
        room_images: List[main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomImages] = None,
        room_layouts: List[main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomLayouts] = None,
        room_name: str = None,
        room_occupancies: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomOccupancies = None,
        room_size: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomSize = None,
        room_view: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomView = None,
        status: str = None,
    ):
        self.provider_property_id = provider_property_id
        self.provider_room_id = provider_room_id
        self.room_description = room_description
        self.room_facilities = room_facilities
        self.room_images = room_images
        self.room_layouts = room_layouts
        self.room_name = room_name
        self.room_occupancies = room_occupancies
        self.room_size = room_size
        self.room_view = room_view
        self.status = status

    def validate(self):
        if self.room_facilities:
            for v1 in self.room_facilities:
                 if v1:
                    v1.validate()
        if self.room_images:
            for v1 in self.room_images:
                 if v1:
                    v1.validate()
        if self.room_layouts:
            for v1 in self.room_layouts:
                 if v1:
                    v1.validate()
        if self.room_occupancies:
            self.room_occupancies.validate()
        if self.room_size:
            self.room_size.validate()
        if self.room_view:
            self.room_view.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.provider_property_id is not None:
            result['providerPropertyId'] = self.provider_property_id

        if self.provider_room_id is not None:
            result['providerRoomId'] = self.provider_room_id

        if self.room_description is not None:
            result['roomDescription'] = self.room_description

        result['roomFacilities'] = []
        if self.room_facilities is not None:
            for k1 in self.room_facilities:
                result['roomFacilities'].append(k1.to_map() if k1 else None)

        result['roomImages'] = []
        if self.room_images is not None:
            for k1 in self.room_images:
                result['roomImages'].append(k1.to_map() if k1 else None)

        result['roomLayouts'] = []
        if self.room_layouts is not None:
            for k1 in self.room_layouts:
                result['roomLayouts'].append(k1.to_map() if k1 else None)

        if self.room_name is not None:
            result['roomName'] = self.room_name

        if self.room_occupancies is not None:
            result['roomOccupancies'] = self.room_occupancies.to_map()

        if self.room_size is not None:
            result['roomSize'] = self.room_size.to_map()

        if self.room_view is not None:
            result['roomView'] = self.room_view.to_map()

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('providerPropertyId') is not None:
            self.provider_property_id = m.get('providerPropertyId')

        if m.get('providerRoomId') is not None:
            self.provider_room_id = m.get('providerRoomId')

        if m.get('roomDescription') is not None:
            self.room_description = m.get('roomDescription')

        self.room_facilities = []
        if m.get('roomFacilities') is not None:
            for k1 in m.get('roomFacilities'):
                temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomFacilities()
                self.room_facilities.append(temp_model.from_map(k1))

        self.room_images = []
        if m.get('roomImages') is not None:
            for k1 in m.get('roomImages'):
                temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomImages()
                self.room_images.append(temp_model.from_map(k1))

        self.room_layouts = []
        if m.get('roomLayouts') is not None:
            for k1 in m.get('roomLayouts'):
                temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomLayouts()
                self.room_layouts.append(temp_model.from_map(k1))

        if m.get('roomName') is not None:
            self.room_name = m.get('roomName')

        if m.get('roomOccupancies') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomOccupancies()
            self.room_occupancies = temp_model.from_map(m.get('roomOccupancies'))

        if m.get('roomSize') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomSize()
            self.room_size = temp_model.from_map(m.get('roomSize'))

        if m.get('roomView') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomView()
            self.room_view = temp_model.from_map(m.get('roomView'))

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomView(DaraModel):
    def __init__(
        self,
        has_window: bool = None,
        room_views: List[str] = None,
    ):
        self.has_window = has_window
        self.room_views = room_views

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.has_window is not None:
            result['hasWindow'] = self.has_window

        if self.room_views is not None:
            result['roomViews'] = self.room_views

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('hasWindow') is not None:
            self.has_window = m.get('hasWindow')

        if m.get('roomViews') is not None:
            self.room_views = m.get('roomViews')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomSize(DaraModel):
    def __init__(
        self,
        size: float = None,
        unit_of_measurement: str = None,
    ):
        self.size = size
        self.unit_of_measurement = unit_of_measurement

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.size is not None:
            result['size'] = self.size

        if self.unit_of_measurement is not None:
            result['unitOfMeasurement'] = self.unit_of_measurement

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('size') is not None:
            self.size = m.get('size')

        if m.get('unitOfMeasurement') is not None:
            self.unit_of_measurement = m.get('unitOfMeasurement')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomOccupancies(DaraModel):
    def __init__(
        self,
        max_adult_occupancy: int = None,
        max_child_occupancy: int = None,
        max_occupancy: int = None,
    ):
        self.max_adult_occupancy = max_adult_occupancy
        self.max_child_occupancy = max_child_occupancy
        self.max_occupancy = max_occupancy

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_adult_occupancy is not None:
            result['maxAdultOccupancy'] = self.max_adult_occupancy

        if self.max_child_occupancy is not None:
            result['maxChildOccupancy'] = self.max_child_occupancy

        if self.max_occupancy is not None:
            result['maxOccupancy'] = self.max_occupancy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxAdultOccupancy') is not None:
            self.max_adult_occupancy = m.get('maxAdultOccupancy')

        if m.get('maxChildOccupancy') is not None:
            self.max_child_occupancy = m.get('maxChildOccupancy')

        if m.get('maxOccupancy') is not None:
            self.max_occupancy = m.get('maxOccupancy')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomLayouts(DaraModel):
    def __init__(
        self,
        arrangements: List[main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomLayoutsArrangements] = None,
    ):
        self.arrangements = arrangements

    def validate(self):
        if self.arrangements:
            for v1 in self.arrangements:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['arrangements'] = []
        if self.arrangements is not None:
            for k1 in self.arrangements:
                result['arrangements'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.arrangements = []
        if m.get('arrangements') is not None:
            for k1 in m.get('arrangements'):
                temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomLayoutsArrangements()
                self.arrangements.append(temp_model.from_map(k1))

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomLayoutsArrangements(DaraModel):
    def __init__(
        self,
        beds: List[main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomLayoutsArrangementsBeds] = None,
    ):
        self.beds = beds

    def validate(self):
        if self.beds:
            for v1 in self.beds:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['beds'] = []
        if self.beds is not None:
            for k1 in self.beds:
                result['beds'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.beds = []
        if m.get('beds') is not None:
            for k1 in m.get('beds'):
                temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomLayoutsArrangementsBeds()
                self.beds.append(temp_model.from_map(k1))

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomLayoutsArrangementsBeds(DaraModel):
    def __init__(
        self,
        bed_type: str = None,
        num_beds: int = None,
    ):
        self.bed_type = bed_type
        self.num_beds = num_beds

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bed_type is not None:
            result['bedType'] = self.bed_type

        if self.num_beds is not None:
            result['numBeds'] = self.num_beds

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bedType') is not None:
            self.bed_type = m.get('bedType')

        if m.get('numBeds') is not None:
            self.num_beds = m.get('numBeds')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomImages(DaraModel):
    def __init__(
        self,
        caption: str = None,
        is_active: bool = None,
        is_main: bool = None,
        sort: int = None,
        url: str = None,
    ):
        self.caption = caption
        self.is_active = is_active
        self.is_main = is_main
        self.sort = sort
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.caption is not None:
            result['caption'] = self.caption

        if self.is_active is not None:
            result['isActive'] = self.is_active

        if self.is_main is not None:
            result['isMain'] = self.is_main

        if self.sort is not None:
            result['sort'] = self.sort

        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('caption') is not None:
            self.caption = m.get('caption')

        if m.get('isActive') is not None:
            self.is_active = m.get('isActive')

        if m.get('isMain') is not None:
            self.is_main = m.get('isMain')

        if m.get('sort') is not None:
            self.sort = m.get('sort')

        if m.get('url') is not None:
            self.url = m.get('url')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomFacilities(DaraModel):
    def __init__(
        self,
        facility_type: str = None,
        fee_info: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomFacilitiesFeeInfo = None,
    ):
        self.facility_type = facility_type
        self.fee_info = fee_info

    def validate(self):
        if self.fee_info:
            self.fee_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.facility_type is not None:
            result['facilityType'] = self.facility_type

        if self.fee_info is not None:
            result['feeInfo'] = self.fee_info.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('facilityType') is not None:
            self.facility_type = m.get('facilityType')

        if m.get('feeInfo') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomFacilitiesFeeInfo()
            self.fee_info = temp_model.from_map(m.get('feeInfo'))

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsRoomsRoomFacilitiesFeeInfo(DaraModel):
    def __init__(
        self,
        is_free: bool = None,
    ):
        self.is_free = is_free

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.is_free is not None:
            result['isFree'] = self.is_free

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('isFree') is not None:
            self.is_free = m.get('isFree')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsProperty(DaraModel):
    def __init__(
        self,
        property_categorization: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyCategorization = None,
        property_check_in_out: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyCheckInOut = None,
        property_description: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyDescription = None,
        property_facilities: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyFacilities = None,
        property_images: List[main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyImages] = None,
        property_location: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyLocation = None,
        property_name: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyName = None,
        property_payment_method: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyPaymentMethod = None,
        property_statistics: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyStatistics = None,
        provider_property_id: str = None,
        status: str = None,
    ):
        self.property_categorization = property_categorization
        self.property_check_in_out = property_check_in_out
        self.property_description = property_description
        self.property_facilities = property_facilities
        self.property_images = property_images
        self.property_location = property_location
        self.property_name = property_name
        self.property_payment_method = property_payment_method
        self.property_statistics = property_statistics
        self.provider_property_id = provider_property_id
        self.status = status

    def validate(self):
        if self.property_categorization:
            self.property_categorization.validate()
        if self.property_check_in_out:
            self.property_check_in_out.validate()
        if self.property_description:
            self.property_description.validate()
        if self.property_facilities:
            self.property_facilities.validate()
        if self.property_images:
            for v1 in self.property_images:
                 if v1:
                    v1.validate()
        if self.property_location:
            self.property_location.validate()
        if self.property_name:
            self.property_name.validate()
        if self.property_payment_method:
            self.property_payment_method.validate()
        if self.property_statistics:
            self.property_statistics.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.property_categorization is not None:
            result['propertyCategorization'] = self.property_categorization.to_map()

        if self.property_check_in_out is not None:
            result['propertyCheckInOut'] = self.property_check_in_out.to_map()

        if self.property_description is not None:
            result['propertyDescription'] = self.property_description.to_map()

        if self.property_facilities is not None:
            result['propertyFacilities'] = self.property_facilities.to_map()

        result['propertyImages'] = []
        if self.property_images is not None:
            for k1 in self.property_images:
                result['propertyImages'].append(k1.to_map() if k1 else None)

        if self.property_location is not None:
            result['propertyLocation'] = self.property_location.to_map()

        if self.property_name is not None:
            result['propertyName'] = self.property_name.to_map()

        if self.property_payment_method is not None:
            result['propertyPaymentMethod'] = self.property_payment_method.to_map()

        if self.property_statistics is not None:
            result['propertyStatistics'] = self.property_statistics.to_map()

        if self.provider_property_id is not None:
            result['providerPropertyId'] = self.provider_property_id

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('propertyCategorization') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyCategorization()
            self.property_categorization = temp_model.from_map(m.get('propertyCategorization'))

        if m.get('propertyCheckInOut') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyCheckInOut()
            self.property_check_in_out = temp_model.from_map(m.get('propertyCheckInOut'))

        if m.get('propertyDescription') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyDescription()
            self.property_description = temp_model.from_map(m.get('propertyDescription'))

        if m.get('propertyFacilities') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyFacilities()
            self.property_facilities = temp_model.from_map(m.get('propertyFacilities'))

        self.property_images = []
        if m.get('propertyImages') is not None:
            for k1 in m.get('propertyImages'):
                temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyImages()
                self.property_images.append(temp_model.from_map(k1))

        if m.get('propertyLocation') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyLocation()
            self.property_location = temp_model.from_map(m.get('propertyLocation'))

        if m.get('propertyName') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyName()
            self.property_name = temp_model.from_map(m.get('propertyName'))

        if m.get('propertyPaymentMethod') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyPaymentMethod()
            self.property_payment_method = temp_model.from_map(m.get('propertyPaymentMethod'))

        if m.get('propertyStatistics') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyStatistics()
            self.property_statistics = temp_model.from_map(m.get('propertyStatistics'))

        if m.get('providerPropertyId') is not None:
            self.provider_property_id = m.get('providerPropertyId')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyStatistics(DaraModel):
    def __init__(
        self,
        built_year: int = None,
        last_renovated_year: int = None,
        num_floors: int = None,
        num_rooms: int = None,
    ):
        self.built_year = built_year
        self.last_renovated_year = last_renovated_year
        self.num_floors = num_floors
        self.num_rooms = num_rooms

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.built_year is not None:
            result['builtYear'] = self.built_year

        if self.last_renovated_year is not None:
            result['lastRenovatedYear'] = self.last_renovated_year

        if self.num_floors is not None:
            result['numFloors'] = self.num_floors

        if self.num_rooms is not None:
            result['numRooms'] = self.num_rooms

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('builtYear') is not None:
            self.built_year = m.get('builtYear')

        if m.get('lastRenovatedYear') is not None:
            self.last_renovated_year = m.get('lastRenovatedYear')

        if m.get('numFloors') is not None:
            self.num_floors = m.get('numFloors')

        if m.get('numRooms') is not None:
            self.num_rooms = m.get('numRooms')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyPaymentMethod(DaraModel):
    def __init__(
        self,
        rate_types: List[str] = None,
    ):
        self.rate_types = rate_types

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.rate_types is not None:
            result['rateTypes'] = self.rate_types

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('rateTypes') is not None:
            self.rate_types = m.get('rateTypes')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyName(DaraModel):
    def __init__(
        self,
        former_name: str = None,
        name: str = None,
    ):
        self.former_name = former_name
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.former_name is not None:
            result['formerName'] = self.former_name

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('formerName') is not None:
            self.former_name = m.get('formerName')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyLocation(DaraModel):
    def __init__(
        self,
        address: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyLocationAddress = None,
        country_iso: str = None,
        geo_location: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyLocationGeoLocation = None,
    ):
        self.address = address
        self.country_iso = country_iso
        self.geo_location = geo_location

    def validate(self):
        if self.address:
            self.address.validate()
        if self.geo_location:
            self.geo_location.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address is not None:
            result['address'] = self.address.to_map()

        if self.country_iso is not None:
            result['countryIso'] = self.country_iso

        if self.geo_location is not None:
            result['geoLocation'] = self.geo_location.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('address') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyLocationAddress()
            self.address = temp_model.from_map(m.get('address'))

        if m.get('countryIso') is not None:
            self.country_iso = m.get('countryIso')

        if m.get('geoLocation') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyLocationGeoLocation()
            self.geo_location = temp_model.from_map(m.get('geoLocation'))

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyLocationGeoLocation(DaraModel):
    def __init__(
        self,
        latitude: float = None,
        longitude: float = None,
    ):
        self.latitude = latitude
        self.longitude = longitude

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.latitude is not None:
            result['latitude'] = self.latitude

        if self.longitude is not None:
            result['longitude'] = self.longitude

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('latitude') is not None:
            self.latitude = m.get('latitude')

        if m.get('longitude') is not None:
            self.longitude = m.get('longitude')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyLocationAddress(DaraModel):
    def __init__(
        self,
        city: str = None,
        country: str = None,
        line: List[str] = None,
        postal_code: str = None,
        province: str = None,
    ):
        self.city = city
        self.country = country
        self.line = line
        self.postal_code = postal_code
        self.province = province

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.city is not None:
            result['city'] = self.city

        if self.country is not None:
            result['country'] = self.country

        if self.line is not None:
            result['line'] = self.line

        if self.postal_code is not None:
            result['postalCode'] = self.postal_code

        if self.province is not None:
            result['province'] = self.province

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('city') is not None:
            self.city = m.get('city')

        if m.get('country') is not None:
            self.country = m.get('country')

        if m.get('line') is not None:
            self.line = m.get('line')

        if m.get('postalCode') is not None:
            self.postal_code = m.get('postalCode')

        if m.get('province') is not None:
            self.province = m.get('province')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyImages(DaraModel):
    def __init__(
        self,
        caption: str = None,
        height: int = None,
        is_active: bool = None,
        is_main: bool = None,
        sort: int = None,
        url: str = None,
        width: int = None,
    ):
        self.caption = caption
        self.height = height
        self.is_active = is_active
        self.is_main = is_main
        self.sort = sort
        self.url = url
        self.width = width

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.caption is not None:
            result['caption'] = self.caption

        if self.height is not None:
            result['height'] = self.height

        if self.is_active is not None:
            result['isActive'] = self.is_active

        if self.is_main is not None:
            result['isMain'] = self.is_main

        if self.sort is not None:
            result['sort'] = self.sort

        if self.url is not None:
            result['url'] = self.url

        if self.width is not None:
            result['width'] = self.width

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('caption') is not None:
            self.caption = m.get('caption')

        if m.get('height') is not None:
            self.height = m.get('height')

        if m.get('isActive') is not None:
            self.is_active = m.get('isActive')

        if m.get('isMain') is not None:
            self.is_main = m.get('isMain')

        if m.get('sort') is not None:
            self.sort = m.get('sort')

        if m.get('url') is not None:
            self.url = m.get('url')

        if m.get('width') is not None:
            self.width = m.get('width')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyFacilities(DaraModel):
    def __init__(
        self,
        facilities: List[main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyFacilitiesFacilities] = None,
    ):
        self.facilities = facilities

    def validate(self):
        if self.facilities:
            for v1 in self.facilities:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['facilities'] = []
        if self.facilities is not None:
            for k1 in self.facilities:
                result['facilities'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.facilities = []
        if m.get('facilities') is not None:
            for k1 in m.get('facilities'):
                temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyFacilitiesFacilities()
                self.facilities.append(temp_model.from_map(k1))

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyFacilitiesFacilities(DaraModel):
    def __init__(
        self,
        facility_type: str = None,
        fee_info: main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyFacilitiesFacilitiesFeeInfo = None,
    ):
        self.facility_type = facility_type
        self.fee_info = fee_info

    def validate(self):
        if self.fee_info:
            self.fee_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.facility_type is not None:
            result['facilityType'] = self.facility_type

        if self.fee_info is not None:
            result['feeInfo'] = self.fee_info.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('facilityType') is not None:
            self.facility_type = m.get('facilityType')

        if m.get('feeInfo') is not None:
            temp_model = main_models.TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyFacilitiesFacilitiesFeeInfo()
            self.fee_info = temp_model.from_map(m.get('feeInfo'))

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyFacilitiesFacilitiesFeeInfo(DaraModel):
    def __init__(
        self,
        is_free: bool = None,
    ):
        self.is_free = is_free

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.is_free is not None:
            result['isFree'] = self.is_free

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('isFree') is not None:
            self.is_free = m.get('isFree')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyDescription(DaraModel):
    def __init__(
        self,
        general: str = None,
    ):
        self.general = general

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.general is not None:
            result['general'] = self.general

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('general') is not None:
            self.general = m.get('general')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyCheckInOut(DaraModel):
    def __init__(
        self,
        check_in_time: str = None,
        check_out_time: str = None,
    ):
        self.check_in_time = check_in_time
        self.check_out_time = check_out_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_in_time is not None:
            result['checkInTime'] = self.check_in_time

        if self.check_out_time is not None:
            result['checkOutTime'] = self.check_out_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('checkInTime') is not None:
            self.check_in_time = m.get('checkInTime')

        if m.get('checkOutTime') is not None:
            self.check_out_time = m.get('checkOutTime')

        return self

class TravelokaHotelOperationV2ResponseBodyDataHotelsPropertyPropertyCategorization(DaraModel):
    def __init__(
        self,
        property_type: str = None,
        star_rating: float = None,
    ):
        self.property_type = property_type
        self.star_rating = star_rating

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.property_type is not None:
            result['propertyType'] = self.property_type

        if self.star_rating is not None:
            result['starRating'] = self.star_rating

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('propertyType') is not None:
            self.property_type = m.get('propertyType')

        if m.get('starRating') is not None:
            self.star_rating = m.get('starRating')

        return self

class TravelokaHotelOperationV2ResponseBodyDataErrors(DaraModel):
    def __init__(
        self,
        error_id: str = None,
        error_message: str = None,
        error_status: str = None,
    ):
        self.error_id = error_id
        self.error_message = error_message
        self.error_status = error_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_id is not None:
            result['errorId'] = self.error_id

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.error_status is not None:
            result['errorStatus'] = self.error_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('errorId') is not None:
            self.error_id = m.get('errorId')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('errorStatus') is not None:
            self.error_status = m.get('errorStatus')

        return self

