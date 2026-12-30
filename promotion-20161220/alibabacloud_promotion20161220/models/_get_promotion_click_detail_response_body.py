# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetPromotionClickDetailResponseBody(DaraModel):
    def __init__(
        self,
        click_key: int = None,
        click_type: int = None,
        click_url: str = None,
        code: str = None,
        event_name: str = None,
        id: int = None,
        media: str = None,
        media_type: str = None,
        msg: str = None,
        niche: str = None,
    ):
        self.click_key = click_key
        self.click_type = click_type
        self.click_url = click_url
        self.code = code
        self.event_name = event_name
        self.id = id
        self.media = media
        self.media_type = media_type
        self.msg = msg
        self.niche = niche

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.click_key is not None:
            result['clickKey'] = self.click_key

        if self.click_type is not None:
            result['clickType'] = self.click_type

        if self.click_url is not None:
            result['clickUrl'] = self.click_url

        if self.code is not None:
            result['code'] = self.code

        if self.event_name is not None:
            result['eventName'] = self.event_name

        if self.id is not None:
            result['id'] = self.id

        if self.media is not None:
            result['media'] = self.media

        if self.media_type is not None:
            result['mediaType'] = self.media_type

        if self.msg is not None:
            result['msg'] = self.msg

        if self.niche is not None:
            result['niche'] = self.niche

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clickKey') is not None:
            self.click_key = m.get('clickKey')

        if m.get('clickType') is not None:
            self.click_type = m.get('clickType')

        if m.get('clickUrl') is not None:
            self.click_url = m.get('clickUrl')

        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('eventName') is not None:
            self.event_name = m.get('eventName')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('media') is not None:
            self.media = m.get('media')

        if m.get('mediaType') is not None:
            self.media_type = m.get('mediaType')

        if m.get('msg') is not None:
            self.msg = m.get('msg')

        if m.get('niche') is not None:
            self.niche = m.get('niche')

        return self

