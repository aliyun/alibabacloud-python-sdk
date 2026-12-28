# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EnqueueCustomEventRequest(DaraModel):
    def __init__(
        self,
        body: str = None,
        debug: bool = None,
        sign: str = None,
        timestamp: str = None,
    ):
        # The raw event content to report. Use a non-empty JSON object for a single event, or an array of non-empty JSON objects for batch events. Event fields are transformed according to the mapping rules of the selected event integration.
        self.body = body
        # Specifies whether to return the transformed event details. Set this parameter to true to verify the field mapping results of the event integration.
        self.debug = debug
        # The request signature. Required if a signature key is configured for the event integration. Concatenate the timestamp, a line feed (
        # ), and the integration signature key in sequence. Calculate the HMAC-SHA256 hash using the key, with the input encoded in UTF-8 and the result encoded in Base64. When appending the signature to the request URL, URL-encode the query parameter value.
        self.sign = sign
        # The timestamp string used for signing. If a signature key is configured for the event integration, pass a timestamp that matches the signature calculation. You can use a Unix timestamp in milliseconds.
        self.timestamp = timestamp

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body

        if self.debug is not None:
            result['debug'] = self.debug

        if self.sign is not None:
            result['sign'] = self.sign

        if self.timestamp is not None:
            result['timestamp'] = self.timestamp

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            self.body = m.get('body')

        if m.get('debug') is not None:
            self.debug = m.get('debug')

        if m.get('sign') is not None:
            self.sign = m.get('sign')

        if m.get('timestamp') is not None:
            self.timestamp = m.get('timestamp')

        return self

