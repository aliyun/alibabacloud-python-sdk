# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ImageAsyncModerationRequest(DaraModel):
    def __init__(
        self,
        service: str = None,
        service_parameters: str = None,
    ):
        # The moderation services supported by Image Moderation Enhancement Edition. Valid values:
        # - baselineCheck: General baseline check.
        # - baselineCheck_pro: General baseline check - Professional Edition.
        # - baselineCheck_cb: General baseline check - Overseas Edition.
        # - tonalityImprove: Content governance moderation.
        # - aigcCheck: AIGC image moderation.
        # - profilePhotoCheck: Profile photo moderation.
        # - advertisingCheck: Marketing material moderation.
        # - liveStreamCheck: Video or live stream snapshot moderation.
        self.service = service
        # The parameter set for the content moderation object in JSON character string format. When you specify imageUrl, the URL must be accessible from the Content Moderation backend via Direct Internet Access. Internal network URLs that require authentication, private links with access restrictions, or temporarily invalid URLs are not supported. Otherwise, a download error(imageUrl) fault is returned.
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

