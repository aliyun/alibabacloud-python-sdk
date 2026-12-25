# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class LoadAgentSessionRequest(DaraModel):
    def __init__(
        self,
        id: str = None,
        jsonrpc: str = None,
        params: main_models.LoadAgentSessionRequestParams = None,
    ):
        # The ID provided by the requester, which is echoed back as is.
        self.id = id
        # The JSON-RPC version. Set the value to 2.0.
        self.jsonrpc = jsonrpc
        # The business parameters.
        self.params = params

    def validate(self):
        if self.params:
            self.params.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.jsonrpc is not None:
            result['Jsonrpc'] = self.jsonrpc

        if self.params is not None:
            result['Params'] = self.params.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Jsonrpc') is not None:
            self.jsonrpc = m.get('Jsonrpc')

        if m.get('Params') is not None:
            temp_model = main_models.LoadAgentSessionRequestParams()
            self.params = temp_model.from_map(m.get('Params'))

        return self

class LoadAgentSessionRequestParams(DaraModel):
    def __init__(
        self,
        meta: main_models.LoadAgentSessionRequestParamsMeta = None,
        session_id: str = None,
    ):
        # The ACP extension parameters for DataWorks.
        self.meta = meta
        # The ID of the target session. If the session does not exist, an SSE error frame is returned.
        self.session_id = session_id

    def validate(self):
        if self.meta:
            self.meta.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.meta is not None:
            result['Meta'] = self.meta.to_map()

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Meta') is not None:
            temp_model = main_models.LoadAgentSessionRequestParamsMeta()
            self.meta = temp_model.from_map(m.get('Meta'))

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        return self

class LoadAgentSessionRequestParamsMeta(DaraModel):
    def __init__(
        self,
        begin_log_offset: int = None,
        include_pending_interactions: bool = None,
        is_reload: bool = None,
    ):
        # In a resumable transfer scenario, pulls subsequent SSE output from the specified position.
        self.begin_log_offset = begin_log_offset
        # Specifies whether to query the pending interaction status. If you set this parameter to true, the system attempts to return hasActivePrompt and pendingInteractions in the Result._meta of the final history frame to verify unanswered questions or pending approval requests when resuming a session. If this parameter is omitted or set to false, the original loading behavior applies. The history can still be returned when the status query is unavailable. The absence of status fields indicates that the status is unknown. An empty list in an archived snapshot does not indicate that there are no pending interaction requests.
        self.include_pending_interactions = include_pending_interactions
        # Specifies whether the scenario is a resumable transfer. In scenarios where the SSE stream is unstable, such as network instability causing the SSE stream to be interrupted, you can use this flag to indicate that SSE return data should be repulled from the breakpoint position.
        self.is_reload = is_reload

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.begin_log_offset is not None:
            result['BeginLogOffset'] = self.begin_log_offset

        if self.include_pending_interactions is not None:
            result['IncludePendingInteractions'] = self.include_pending_interactions

        if self.is_reload is not None:
            result['IsReload'] = self.is_reload

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BeginLogOffset') is not None:
            self.begin_log_offset = m.get('BeginLogOffset')

        if m.get('IncludePendingInteractions') is not None:
            self.include_pending_interactions = m.get('IncludePendingInteractions')

        if m.get('IsReload') is not None:
            self.is_reload = m.get('IsReload')

        return self

