# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAppPublishStatusRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        deploy_order_id: int = None,
        publish_order_id: int = None,
        website_domain: str = None,
    ):
        # The business ID.
        self.biz_id = biz_id
        # The deployment order ID.
        self.deploy_order_id = deploy_order_id
        # The publishing order ID.
        self.publish_order_id = publish_order_id
        # The website domain name.
        self.website_domain = website_domain

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.deploy_order_id is not None:
            result['DeployOrderId'] = self.deploy_order_id

        if self.publish_order_id is not None:
            result['PublishOrderId'] = self.publish_order_id

        if self.website_domain is not None:
            result['WebsiteDomain'] = self.website_domain

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('DeployOrderId') is not None:
            self.deploy_order_id = m.get('DeployOrderId')

        if m.get('PublishOrderId') is not None:
            self.publish_order_id = m.get('PublishOrderId')

        if m.get('WebsiteDomain') is not None:
            self.website_domain = m.get('WebsiteDomain')

        return self

