# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteLiveTranscodeTemplateRequest(DaraModel):
    def __init__(
        self,
        template_id: str = None,
    ):
        # The template ID. You can obtain the template ID from the [Intelligent Media Services console](https://ice.console.aliyun.com/summary) by choosing Templates > Real-time Transcoding Templates, or from the response parameters of [Create a real-time transcoding template](https://help.aliyun.com/document_detail/449217.html).
        # 
        # This parameter is required.
        self.template_id = template_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        return self

