# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class QueryGroupedSecurityEventMarkMissListResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        list: List[main_models.QueryGroupedSecurityEventMarkMissListResponseBodyList] = None,
        message: str = None,
        page_info: main_models.QueryGroupedSecurityEventMarkMissListResponseBodyPageInfo = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The status code. A value of **200** indicates success, whereas other values indicate failure. You can use this field to identify the cause of the failure.
        self.code = code
        # The collection of whitelist rules.
        self.list = list
        # The detailed information about the error code.
        self.message = message
        # The pagination information.
        self.page_info = page_info
        # The ID of the request.
        self.request_id = request_id
        # Indicates whether the request was successful. Valid values:
        # - **true**: The request was successful.
        # - **false**: The request failed.
        self.success = success

    def validate(self):
        if self.list:
            for v1 in self.list:
                 if v1:
                    v1.validate()
        if self.page_info:
            self.page_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        result['List'] = []
        if self.list is not None:
            for k1 in self.list:
                result['List'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['Message'] = self.message

        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        self.list = []
        if m.get('List') is not None:
            for k1 in m.get('List'):
                temp_model = main_models.QueryGroupedSecurityEventMarkMissListResponseBodyList()
                self.list.append(temp_model.from_map(k1))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PageInfo') is not None:
            temp_model = main_models.QueryGroupedSecurityEventMarkMissListResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class QueryGroupedSecurityEventMarkMissListResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        count: int = None,
        current_page: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The number of whitelist rules on the current page.
        self.count = count
        # The page number of the current page during paging in a paged query.
        self.current_page = current_page
        # The number of whitelist rules returned per page in a paged query. Default value: **20**, which indicates that 20 whitelist rules are displayed on each page during paging.
        self.page_size = page_size
        # The total number of whitelist rules returned.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class QueryGroupedSecurityEventMarkMissListResponseBodyList(DaraModel):
    def __init__(
        self,
        ali_uid: int = None,
        disposal_way: str = None,
        event_name: str = None,
        event_name_original: str = None,
        event_type: str = None,
        event_type_original: str = None,
        field: str = None,
        field_value: str = None,
        filed_alias_name: str = None,
        operate: str = None,
        uuids: str = None,
    ):
        # The user ID.
        self.ali_uid = ali_uid
        # The handling method. Valid values:
        # 
        # - **auto_add_white**: automatic whitelisting
        # - **defense_not_notification**: defense only without notification
        self.disposal_way = disposal_way
        # The name of the alert event (subtype).
        self.event_name = event_name
        # The original name of the alert event (parent type).
        self.event_name_original = event_name_original
        # The alerting event type (child class).
        self.event_type = event_type
        # The original alerting event type (parent type).
        self.event_type_original = event_type_original
        # The whitelisted field.
        self.field = field
        # The whitelisted value.
        self.field_value = field_value
        # The alias of the whitelisted field.
        self.filed_alias_name = filed_alias_name
        # The operator. Valid values:
        # 
        # - **contains**: contains
        # - **notContains**: does not contain
        # - **strEqual**: equal to
        # - **strNotEqual**: not equal to
        # - **regex**: regular expression
        self.operate = operate
        # The asset IDs. Separate multiple asset IDs with commas (,).
        self.uuids = uuids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ali_uid is not None:
            result['AliUid'] = self.ali_uid

        if self.disposal_way is not None:
            result['DisposalWay'] = self.disposal_way

        if self.event_name is not None:
            result['EventName'] = self.event_name

        if self.event_name_original is not None:
            result['EventNameOriginal'] = self.event_name_original

        if self.event_type is not None:
            result['EventType'] = self.event_type

        if self.event_type_original is not None:
            result['EventTypeOriginal'] = self.event_type_original

        if self.field is not None:
            result['Field'] = self.field

        if self.field_value is not None:
            result['FieldValue'] = self.field_value

        if self.filed_alias_name is not None:
            result['FiledAliasName'] = self.filed_alias_name

        if self.operate is not None:
            result['Operate'] = self.operate

        if self.uuids is not None:
            result['Uuids'] = self.uuids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AliUid') is not None:
            self.ali_uid = m.get('AliUid')

        if m.get('DisposalWay') is not None:
            self.disposal_way = m.get('DisposalWay')

        if m.get('EventName') is not None:
            self.event_name = m.get('EventName')

        if m.get('EventNameOriginal') is not None:
            self.event_name_original = m.get('EventNameOriginal')

        if m.get('EventType') is not None:
            self.event_type = m.get('EventType')

        if m.get('EventTypeOriginal') is not None:
            self.event_type_original = m.get('EventTypeOriginal')

        if m.get('Field') is not None:
            self.field = m.get('Field')

        if m.get('FieldValue') is not None:
            self.field_value = m.get('FieldValue')

        if m.get('FiledAliasName') is not None:
            self.filed_alias_name = m.get('FiledAliasName')

        if m.get('Operate') is not None:
            self.operate = m.get('Operate')

        if m.get('Uuids') is not None:
            self.uuids = m.get('Uuids')

        return self

