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
        self.ali_uid = ali_uid
        self.bid = bid
        self.current_page = current_page
        self.dealed = dealed
        self.event_ids = event_ids
        self.event_name = event_name
        self.from_ = from_
        self.gmt_event_end_ts = gmt_event_end_ts
        self.gmt_event_start_ts = gmt_event_start_ts
        self.group_id = group_id
        self.lang = lang
        self.level = level
        self.operation = operation
        self.page_size = page_size
        self.process_name = process_name
        self.remark = remark
        self.status_list = status_list
        self.tag = tag
        self.time_begin = time_begin
        self.time_end = time_end
        self.uuid = uuid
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

