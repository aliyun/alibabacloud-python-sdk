# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MultiModalGuardRequest(DaraModel):
    def __init__(
        self,
        service: str = None,
        service_parameters: str = None,
    ):
        # The moderation service category. Valid values:
        # 
        # - query_security_check_pro: Pro edition of AI input content security detection.
        # - response_security_check_pro: Pro edition of AI-generated content security detection.
        # - img_query_security_check: AIGC input image security detection.
        # - img_response_security_check: AIGC output image security detection.
        # - text_img_mix_guard: Multimodal (text and image) security detection.
        # - file_security_sync_check: AIGC input or output file security detection.
        # - text_file_sec_sync_check: Multimodal (text and file) real-time security detection.
        self.service = service
        # The parameter set required for the moderation service, in JSON string format. The input parameter for text content is content (String), the input parameter for image content is imageUrls (JSONArray), and the input parameter for file content is fileUrls (JSONArray).
        self.service_parameters = service_parameters

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.service is not None:
            result['Service'] = self.service

        if self.service_parameters is not None:
            result['ServiceParameters'] = self.service_parameters

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Service') is not None:
            self.service = m.get('Service')

        if m.get('ServiceParameters') is not None:
            self.service_parameters = m.get('ServiceParameters')

        return self

