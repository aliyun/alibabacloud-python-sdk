# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_csas20230120 import models as main_models
from darabonba.model import DaraModel

class DownloadControlHintConfig(DaraModel):
    def __init__(
        self,
        block_text_en: main_models.DownloadControlHintText = None,
        block_text_zh: main_models.DownloadControlHintText = None,
    ):
        self.block_text_en = block_text_en
        self.block_text_zh = block_text_zh

    def validate(self):
        if self.block_text_en:
            self.block_text_en.validate()
        if self.block_text_zh:
            self.block_text_zh.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.block_text_en is not None:
            result['BlockTextEn'] = self.block_text_en.to_map()

        if self.block_text_zh is not None:
            result['BlockTextZh'] = self.block_text_zh.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BlockTextEn') is not None:
            temp_model = main_models.DownloadControlHintText()
            self.block_text_en = temp_model.from_map(m.get('BlockTextEn'))

        if m.get('BlockTextZh') is not None:
            temp_model = main_models.DownloadControlHintText()
            self.block_text_zh = temp_model.from_map(m.get('BlockTextZh'))

        return self

