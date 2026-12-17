# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeWebLockEventsRequest(DaraModel):
    def __init__(
        self,
        ali_uid: int = None,
        bid: str = None,
        current_page: int = None,
        dealed: str = None,
        event_ids: str = None,
        event_name: str = None,
        from_: str = None,
        gmt_event_end_ts: int = None,
        gmt_event_start_ts: int = None,
        group_id: str = None,
        lang: str = None,
        level: str = None,
        operation: str = None,
        page_size: int = None,
        process_name: str = None,
        remark: str = None,
        status_list: str = None,
        tag: str = None,
        time_begin: int = None,
        time_end: int = None,
        uuid: str = None,
        uuids: str = None,
    ):
        # The UID of the Alibaba Cloud account. This parameter is automatically populated by the POP gateway based on the caller identity. If you explicitly specify a value, the specified value is used. If this parameter is empty, an invalid parameter error is returned.
        self.ali_uid = ali_uid
        # The channel BID. This parameter is automatically populated by the POP gateway based on the caller identity and is not consumed by this operation. Valid values:
        # - **26842**: China site.
        # - **26888**: International site.
        self.bid = bid
        # The page number of the returned page. Default value: **1**.
        self.current_page = current_page
        # Specifies whether the queried web tamper-proofing events are handled. Valid values:
        # - **n**: Not handled.
        # - **y**: Handled.
        self.dealed = dealed
        # Reserved parameter. This operation does not consume this parameter, and any value does not affect the query result. The event IDs are consumed by the ModifyWebLockOperateEvents operation. Separate multiple event IDs with commas (,).
        self.event_ids = event_ids
        # The name of the web tamper-proofing event. Fuzzy match is supported. You can specify a partial string of the full event name. Valid values:
        # - **异常添加文件**: Abnormal file addition event.
        # - **异常修改文件**: Abnormal file modification event.
        # - **异常删除文件**: Abnormal file deletion event.
        # > If the language is set to English (Lang=en), the valid values are **File Added**, **File Modified**, and **File Deleted**. If you specify a value that does not match any event, an empty list is returned.
        self.event_name = event_name
        # Reserved parameter. This operation does not consume this parameter, and any value does not affect the query result. The data source identifier. Set the value to **sas**.
        self.from_ = from_
        # Reserved parameter. This operation does not consume this parameter, and any value does not affect the query result. The end time of the event occurrence range used by the web tamper-proofing event statistics operation. The value is a UNIX timestamp in milliseconds.
        self.gmt_event_end_ts = gmt_event_end_ts
        # Reserved parameter. This operation does not consume this parameter, and any value does not affect the query result. The start time of the event occurrence range used by the web tamper-proofing event statistics operation. The value is a UNIX timestamp in milliseconds.
        self.gmt_event_start_ts = gmt_event_start_ts
        # The IDs of the asset groups. Separate multiple IDs with commas (,).
        # > You can call the [DescribeAllGroups](~~DescribeAllGroups~~) operation to query the asset group IDs.
        self.group_id = group_id
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang
        # The vulnerability priority of the event. Separate multiple priorities with commas (,). Only **medium** (medium-risk) is supported. The specified value must include medium. Otherwise, an empty list is returned.
        self.level = level
        # Reserved parameter. This operation does not consume this parameter, and any value does not affect the query result. The event handling operation type is consumed by the ModifyWebLockOperateEvents operation. Valid values:
        # - **mark_mis_info**: Mark as false positive.
        # - **rm_mark_mis_info**: Unmark as false positive.
        # - **offline_handled**: Handled offline.
        # - **whitelist**: Add to whitelist.
        # - **rm_whitelist**: Remove from whitelist.
        self.operation = operation
        # The number of tamper-proofing events to return on each page during a paged query. Default value: **10**. If you specify a value less than or equal to 0 or greater than 1,000,000, the default value 10 is used.
        self.page_size = page_size
        # Reserved parameter. This operation does not consume this parameter, and any value does not affect the query result. The name of the process.
        self.process_name = process_name
        # The name of the asset.
        # > Call the [DescribeCloudCenterInstances](~~DescribeCloudCenterInstances~~) operation to query the asset name.
        self.remark = remark
        # The statuses of the events. Separate multiple statuses with commas (,). Valid values:
        # - **1**: Not handled.
        # - **2**: Ignored.
        # - **4**: Handled offline.
        # - **8**: False positive.
        # - **10**: Added to whitelist.
        # - **16**: Handling.
        # - **32**: Defended.
        # - **64**: Invalidated.
        # - **128**: Deleted.
        # - **512**: Automatically handled.
        # > If both Dealed and StatusList are specified, the intersection of the corresponding status sets is used.
        self.status_list = status_list
        # The IDs of the asset tags. Separate multiple IDs with commas (,).
        # > You can call the [DescribeGroupedTags](~~DescribeGroupedTags~~) operation to query the asset tag IDs.
        self.tag = tag
        # Reserved parameter. This operation does not consume this parameter, and any value does not affect the query result.
        self.time_begin = time_begin
        # Reserved parameter. This operation does not consume this parameter, and any value does not affect the query result.
        self.time_end = time_end
        # Reserved parameter. This operation does not consume this parameter, and any value does not affect the query result. The UUID of the asset instance.
        self.uuid = uuid
        # Reserved parameter. This operation does not consume this parameter, and any value does not affect the query result. The UUIDs of the asset instances. Separate multiple UUIDs with commas (,).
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

        if self.bid is not None:
            result['Bid'] = self.bid

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.dealed is not None:
            result['Dealed'] = self.dealed

        if self.event_ids is not None:
            result['EventIds'] = self.event_ids

        if self.event_name is not None:
            result['EventName'] = self.event_name

        if self.from_ is not None:
            result['From'] = self.from_

        if self.gmt_event_end_ts is not None:
            result['GmtEventEndTs'] = self.gmt_event_end_ts

        if self.gmt_event_start_ts is not None:
            result['GmtEventStartTs'] = self.gmt_event_start_ts

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.level is not None:
            result['Level'] = self.level

        if self.operation is not None:
            result['Operation'] = self.operation

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.process_name is not None:
            result['ProcessName'] = self.process_name

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.status_list is not None:
            result['StatusList'] = self.status_list

        if self.tag is not None:
            result['Tag'] = self.tag

        if self.time_begin is not None:
            result['TimeBegin'] = self.time_begin

        if self.time_end is not None:
            result['TimeEnd'] = self.time_end

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        if self.uuids is not None:
            result['Uuids'] = self.uuids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AliUid') is not None:
            self.ali_uid = m.get('AliUid')

        if m.get('Bid') is not None:
            self.bid = m.get('Bid')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('Dealed') is not None:
            self.dealed = m.get('Dealed')

        if m.get('EventIds') is not None:
            self.event_ids = m.get('EventIds')

        if m.get('EventName') is not None:
            self.event_name = m.get('EventName')

        if m.get('From') is not None:
            self.from_ = m.get('From')

        if m.get('GmtEventEndTs') is not None:
            self.gmt_event_end_ts = m.get('GmtEventEndTs')

        if m.get('GmtEventStartTs') is not None:
            self.gmt_event_start_ts = m.get('GmtEventStartTs')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Level') is not None:
            self.level = m.get('Level')

        if m.get('Operation') is not None:
            self.operation = m.get('Operation')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProcessName') is not None:
            self.process_name = m.get('ProcessName')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('StatusList') is not None:
            self.status_list = m.get('StatusList')

        if m.get('Tag') is not None:
            self.tag = m.get('Tag')

        if m.get('TimeBegin') is not None:
            self.time_begin = m.get('TimeBegin')

        if m.get('TimeEnd') is not None:
            self.time_end = m.get('TimeEnd')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        if m.get('Uuids') is not None:
            self.uuids = m.get('Uuids')

        return self

