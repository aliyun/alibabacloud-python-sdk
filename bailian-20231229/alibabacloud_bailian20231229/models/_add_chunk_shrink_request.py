# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddChunkShrinkRequest(DaraModel):
    def __init__(
        self,
        pipeline_id: str = None,
        data_id: str = None,
        field_shrink: str = None,
    ):
        # The knowledge base ID.
        # 
        # This parameter is required.
        self.pipeline_id = pipeline_id
        # The file ID.
        self.data_id = data_id
        # The content information of the inserted chunks, passed in as key-value pairs. Document search knowledge bases use a fixed list of keys:
        # - content (**String**): **Required**. The text content of the chunk.
        # - title (**String**): **Optional**. The title of the chunk.
        # - image_urls (**Array**): **Optional**. The image URLs included in the chunk. A maximum of 10 images are supported.
        # 
        # For data query and image question answering knowledge bases, the keys are not fixed and are determined by the data source table of the knowledge base. The key is the Excel column header, and the value is the value of the corresponding column.
        self.field_shrink = field_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.pipeline_id is not None:
            result['PipelineId'] = self.pipeline_id

        if self.data_id is not None:
            result['dataId'] = self.data_id

        if self.field_shrink is not None:
            result['field'] = self.field_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PipelineId') is not None:
            self.pipeline_id = m.get('PipelineId')

        if m.get('dataId') is not None:
            self.data_id = m.get('dataId')

        if m.get('field') is not None:
            self.field_shrink = m.get('field')

        return self

