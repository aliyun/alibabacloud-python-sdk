# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class GenerateAppInstanceShareUrlForPartnerResponseBody(DaraModel):
    def __init__(
        self,
        module: main_models.GenerateAppInstanceShareUrlForPartnerResponseBodyModule = None,
        request_id: str = None,
    ):
        # The build status, original publish order ID, and conditionally returned share result of the PC share preview.
        self.module = module
        # The unique identifier of the current OpenAPI request, which is used to troubleshoot the call result.
        self.request_id = request_id

    def validate(self):
        if self.module:
            self.module.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.module is not None:
            result['Module'] = self.module.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Module') is not None:
            temp_model = main_models.GenerateAppInstanceShareUrlForPartnerResponseBodyModule()
            self.module = temp_model.from_map(m.get('Module'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GenerateAppInstanceShareUrlForPartnerResponseBodyModule(DaraModel):
    def __init__(
        self,
        expire_time: int = None,
        failure_reason: str = None,
        publish_order_id: int = None,
        share_url: str = None,
        status: str = None,
        temp_short_url: str = None,
    ):
        # Returned only when the status is READY. The expiration time of the share URL, which is a UNIX timestamp in milliseconds.
        self.expire_time = expire_time
        # The build failure description returned when the status is FAILED. You can use this description to provide feedback to the customer about the failure.
        self.failure_reason = failure_reason
        # The publish order ID of the current PC preview. Use this ID and the BizId of the same site to continue querying during the build process.
        self.publish_order_id = publish_order_id
        # Returned only when the status is READY. The complete PC build preview URL that contains the access token. Protect the access URL and token, and do not write them to logs.
        self.share_url = share_url
        # The build status. PUBLISHING indicates that the build is still in progress and you should continue to query by using the original ID. READY indicates that the preview is ready to be shared. FAILED indicates that the current build failed and you can read FailureReason for details.
        self.status = status
        # Returned only when the status is READY. The temporary share short URL that points to the same build preview.
        self.temp_short_url = temp_short_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.failure_reason is not None:
            result['FailureReason'] = self.failure_reason

        if self.publish_order_id is not None:
            result['PublishOrderId'] = self.publish_order_id

        if self.share_url is not None:
            result['ShareUrl'] = self.share_url

        if self.status is not None:
            result['Status'] = self.status

        if self.temp_short_url is not None:
            result['TempShortUrl'] = self.temp_short_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('FailureReason') is not None:
            self.failure_reason = m.get('FailureReason')

        if m.get('PublishOrderId') is not None:
            self.publish_order_id = m.get('PublishOrderId')

        if m.get('ShareUrl') is not None:
            self.share_url = m.get('ShareUrl')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TempShortUrl') is not None:
            self.temp_short_url = m.get('TempShortUrl')

        return self

