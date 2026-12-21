# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDataAssetShrinkRequest(DaraModel):
    def __init__(
        self,
        data_asset_list_shrink: str = None,
        lang: str = None,
    ):
        # The list of data assets to be authorized. The list must contain at least one item. Each item must provide `InstanceId` and specify the asset type by using `ProductCode` or `ProductId`.
        self.data_asset_list_shrink = data_asset_list_shrink
        # The language code used in the request. Example for Simplified Chinese: `zh_cn`.
        self.lang = lang

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_asset_list_shrink is not None:
            result['DataAssetList'] = self.data_asset_list_shrink

        if self.lang is not None:
            result['Lang'] = self.lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataAssetList') is not None:
            self.data_asset_list_shrink = m.get('DataAssetList')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        return self

