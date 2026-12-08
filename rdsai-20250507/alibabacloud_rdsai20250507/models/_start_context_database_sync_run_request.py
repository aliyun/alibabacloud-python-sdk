# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class StartContextDatabaseSyncRunRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dry_run: bool = None,
        force: bool = None,
        job_id: str = None,
        workspace_id: str = None,
    ):
        # The idempotence token.
        self.client_token = client_token
        # Specifies whether the run is a dry run.
        self.dry_run = dry_run
        # Specifies whether to force a resynchronization. Default value: false. If set to true, the system skips the change comparison between the source document and the local synchronization snapshot, and re-exports and uploads writable documents, which consumes the export quota of the source platform. The knowledge base document status check is not skipped. This parameter takes effect only for the current run. Retries of failed runs do not inherit this flag. This parameter has no actual effect when DryRun is set to true. This parameter is involved in idempotence verification. Changing the Force value for the same ClientToken returns an idempotence conflict error.
        self.force = force
        # The job ID, which is a system-generated UUID.
        # 
        # This parameter is required.
        self.job_id = job_id
        # The workspace ID.
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.force is not None:
            result['Force'] = self.force

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('Force') is not None:
            self.force = m.get('Force')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

