# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DataResultsValue(DaraModel):
    def __init__(
        self,
        route_id: str = None,
        status: str = None,
        error_message: str = None,
        skip_reason: str = None,
    ):
        # The route ID corresponding to this result, which is consistent with the key in results.
        self.route_id = route_id
        # The final deletion result of the route. A value of Succeeded indicates that the route is successfully deleted. A value of Failed indicates that the route fails to be deleted.
        self.status = status
        # The cause of the deletion failure for the route. This field is returned only when status is Failed.
        self.error_message = error_message
        # The reason why the route is skipped. This parameter is returned only when status is Skipped.
        self.skip_reason = skip_reason

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.route_id is not None:
            result['routeId'] = self.route_id

        if self.status is not None:
            result['status'] = self.status

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.skip_reason is not None:
            result['skipReason'] = self.skip_reason

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('routeId') is not None:
            self.route_id = m.get('routeId')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('skipReason') is not None:
            self.skip_reason = m.get('skipReason')

        return self

