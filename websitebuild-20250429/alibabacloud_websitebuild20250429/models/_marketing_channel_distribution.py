# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MarketingChannelDistribution(DaraModel):
    def __init__(
        self,
        article_count: int = None,
        channel: str = None,
    ):
        # The number of articles in the channel.
        self.article_count = article_count
        # The content distribution channel.
        self.channel = channel

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.article_count is not None:
            result['ArticleCount'] = self.article_count

        if self.channel is not None:
            result['Channel'] = self.channel

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArticleCount') is not None:
            self.article_count = m.get('ArticleCount')

        if m.get('Channel') is not None:
            self.channel = m.get('Channel')

        return self

