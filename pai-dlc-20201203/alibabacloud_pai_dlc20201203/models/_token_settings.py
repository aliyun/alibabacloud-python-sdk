# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TokenSettings(DaraModel):
    def __init__(
        self,
        enable_cross_account_access: bool = None,
        enable_log_download_job: bool = None,
        share_type: str = None,
    ):
        # Specifies whether to allow cross-account access by using a shared link.
        self.enable_cross_account_access = enable_cross_account_access
        # Specifies whether to allow downloading task logs by using a shared link.
        self.enable_log_download_job = enable_log_download_job
        # Specifies the purpose of the token. This parameter takes effect only when TargetType is set to tensorboard. Valid values:
        # - Share: Used to share TensorBoard task information. It allows querying TensorBoard task details but does not allow access to the TensorBoard page. This is the default value.
        # - Access: Used to log on to and access the TensorBoard page. The token can be used for logon within 15 minutes after it is issued, and the access validity period is 24 hours after issuance.
        self.share_type = share_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_cross_account_access is not None:
            result['EnableCrossAccountAccess'] = self.enable_cross_account_access

        if self.enable_log_download_job is not None:
            result['EnableLogDownloadJob'] = self.enable_log_download_job

        if self.share_type is not None:
            result['ShareType'] = self.share_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnableCrossAccountAccess') is not None:
            self.enable_cross_account_access = m.get('EnableCrossAccountAccess')

        if m.get('EnableLogDownloadJob') is not None:
            self.enable_log_download_job = m.get('EnableLogDownloadJob')

        if m.get('ShareType') is not None:
            self.share_type = m.get('ShareType')

        return self

