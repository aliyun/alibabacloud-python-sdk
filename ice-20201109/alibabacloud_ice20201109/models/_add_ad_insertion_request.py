# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddAdInsertionRequest(DaraModel):
    def __init__(
        self,
        ad_marker_passthrough: str = None,
        ads_url: str = None,
        cdn_ad_segment_url_prefix: str = None,
        cdn_content_segment_url_prefix: str = None,
        client_token: str = None,
        config_aliases: str = None,
        content_url_prefix: str = None,
        name: str = None,
        personalization_threshold: int = None,
        slate_ad_url: str = None,
    ):
        # Specifies whether ad marker passthrough is enabled. Valid values: ON and OFF. Default value: OFF.
        self.ad_marker_passthrough = ad_marker_passthrough
        # The ad decision server URL. It supports the HTTP and HTTPS protocols and can be up to 2,048 characters in length.
        # 
        # This parameter is required.
        self.ads_url = ads_url
        # The CDN prefix for ad segments. It supports the HTTP and HTTPS protocols and can be up to 512 characters in length.
        self.cdn_ad_segment_url_prefix = cdn_ad_segment_url_prefix
        # The CDN prefix for video content segments. It supports the HTTP and HTTPS protocols and can be up to 512 characters in length.
        self.cdn_content_segment_url_prefix = cdn_content_segment_url_prefix
        # The client token that is used to ensure idempotency. Each submission must use a unique token to prevent duplicate form submissions. It can be up to 200 characters in length.
        self.client_token = client_token
        # The dynamic configuration aliases. This parameter is a JSON string. You can add up to 20 player_params.{name} entries. The name part can be up to 150 characters in length. Under each player_params.xxx, you can add up to 50 key-value pairs. The key can be up to 150 characters in length, and the value can be up to 500 characters in length. Example:
        # {
        #   "player_params.{name}": {
        #     "{key}": "{value}"
        #   }
        # }
        self.config_aliases = config_aliases
        # The content URL prefix. It supports the HTTP and HTTPS protocols and can be up to 512 characters in length.
        # 
        # This parameter is required.
        self.content_url_prefix = content_url_prefix
        # The configuration name. The name must be unique within the same account. It can be up to 128 characters in length and can contain only letters, digits, underscores (_), and hyphens (-).
        # 
        # This parameter is required.
        self.name = name
        # The personalization configuration threshold. Unit: seconds. Default value: 8.
        self.personalization_threshold = personalization_threshold
        # The slate ad URL. It supports the HTTP and HTTPS protocols and only MP4 files (.mp4). It can be up to 2,048 characters in length.
        self.slate_ad_url = slate_ad_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ad_marker_passthrough is not None:
            result['AdMarkerPassthrough'] = self.ad_marker_passthrough

        if self.ads_url is not None:
            result['AdsUrl'] = self.ads_url

        if self.cdn_ad_segment_url_prefix is not None:
            result['CdnAdSegmentUrlPrefix'] = self.cdn_ad_segment_url_prefix

        if self.cdn_content_segment_url_prefix is not None:
            result['CdnContentSegmentUrlPrefix'] = self.cdn_content_segment_url_prefix

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.config_aliases is not None:
            result['ConfigAliases'] = self.config_aliases

        if self.content_url_prefix is not None:
            result['ContentUrlPrefix'] = self.content_url_prefix

        if self.name is not None:
            result['Name'] = self.name

        if self.personalization_threshold is not None:
            result['PersonalizationThreshold'] = self.personalization_threshold

        if self.slate_ad_url is not None:
            result['SlateAdUrl'] = self.slate_ad_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdMarkerPassthrough') is not None:
            self.ad_marker_passthrough = m.get('AdMarkerPassthrough')

        if m.get('AdsUrl') is not None:
            self.ads_url = m.get('AdsUrl')

        if m.get('CdnAdSegmentUrlPrefix') is not None:
            self.cdn_ad_segment_url_prefix = m.get('CdnAdSegmentUrlPrefix')

        if m.get('CdnContentSegmentUrlPrefix') is not None:
            self.cdn_content_segment_url_prefix = m.get('CdnContentSegmentUrlPrefix')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ConfigAliases') is not None:
            self.config_aliases = m.get('ConfigAliases')

        if m.get('ContentUrlPrefix') is not None:
            self.content_url_prefix = m.get('ContentUrlPrefix')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PersonalizationThreshold') is not None:
            self.personalization_threshold = m.get('PersonalizationThreshold')

        if m.get('SlateAdUrl') is not None:
            self.slate_ad_url = m.get('SlateAdUrl')

        return self

