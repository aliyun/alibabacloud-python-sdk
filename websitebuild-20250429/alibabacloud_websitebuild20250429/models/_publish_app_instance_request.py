# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PublishAppInstanceRequest(DaraModel):
    def __init__(
        self,
        artifact_digest: str = None,
        biz_id: str = None,
        candidate_id: str = None,
        deploy_channel: str = None,
        description: str = None,
        ext: str = None,
        idempotency_key: str = None,
        logical_number: int = None,
        platform_appid: str = None,
        plugin_declaration_hash: str = None,
        privacy_draft_id: str = None,
        privacy_revision: str = None,
        publish_number: str = None,
        publish_order_id: int = None,
        upload_sequence: int = None,
        weapp_action: str = None,
    ):
        # The artifact digest confirmed by the customer.
        self.artifact_digest = artifact_digest
        # The business ID.
        self.biz_id = biz_id
        # The candidate ID confirmed by the customer.
        self.candidate_id = candidate_id
        # The deployment channel.
        self.deploy_channel = deploy_channel
        # The publish description.
        self.description = description
        # The extension parameters for audit material revision.
        self.ext = ext
        # The idempotency key for confirmation.
        self.idempotency_key = idempotency_key
        # The logical version number.
        self.logical_number = logical_number
        # The AppID of the target mini program.
        self.platform_appid = platform_appid
        # The plugin declaration hash confirmed by the customer.
        self.plugin_declaration_hash = plugin_declaration_hash
        # The privacy draft ID confirmed by the customer.
        self.privacy_draft_id = privacy_draft_id
        # The privacy statement revision confirmed by the customer.
        self.privacy_revision = privacy_revision
        # The publish number.
        self.publish_number = publish_number
        # The ID of the target publish order to confirm or cancel. It must be consistent when provided together with an action suffix.
        self.publish_order_id = publish_order_id
        # The upload sequence confirmed by the customer.
        self.upload_sequence = upload_sequence
        # The action.
        self.weapp_action = weapp_action

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.artifact_digest is not None:
            result['ArtifactDigest'] = self.artifact_digest

        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.candidate_id is not None:
            result['CandidateId'] = self.candidate_id

        if self.deploy_channel is not None:
            result['DeployChannel'] = self.deploy_channel

        if self.description is not None:
            result['Description'] = self.description

        if self.ext is not None:
            result['Ext'] = self.ext

        if self.idempotency_key is not None:
            result['IdempotencyKey'] = self.idempotency_key

        if self.logical_number is not None:
            result['LogicalNumber'] = self.logical_number

        if self.platform_appid is not None:
            result['PlatformAppid'] = self.platform_appid

        if self.plugin_declaration_hash is not None:
            result['PluginDeclarationHash'] = self.plugin_declaration_hash

        if self.privacy_draft_id is not None:
            result['PrivacyDraftId'] = self.privacy_draft_id

        if self.privacy_revision is not None:
            result['PrivacyRevision'] = self.privacy_revision

        if self.publish_number is not None:
            result['PublishNumber'] = self.publish_number

        if self.publish_order_id is not None:
            result['PublishOrderId'] = self.publish_order_id

        if self.upload_sequence is not None:
            result['UploadSequence'] = self.upload_sequence

        if self.weapp_action is not None:
            result['WeappAction'] = self.weapp_action

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArtifactDigest') is not None:
            self.artifact_digest = m.get('ArtifactDigest')

        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('CandidateId') is not None:
            self.candidate_id = m.get('CandidateId')

        if m.get('DeployChannel') is not None:
            self.deploy_channel = m.get('DeployChannel')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Ext') is not None:
            self.ext = m.get('Ext')

        if m.get('IdempotencyKey') is not None:
            self.idempotency_key = m.get('IdempotencyKey')

        if m.get('LogicalNumber') is not None:
            self.logical_number = m.get('LogicalNumber')

        if m.get('PlatformAppid') is not None:
            self.platform_appid = m.get('PlatformAppid')

        if m.get('PluginDeclarationHash') is not None:
            self.plugin_declaration_hash = m.get('PluginDeclarationHash')

        if m.get('PrivacyDraftId') is not None:
            self.privacy_draft_id = m.get('PrivacyDraftId')

        if m.get('PrivacyRevision') is not None:
            self.privacy_revision = m.get('PrivacyRevision')

        if m.get('PublishNumber') is not None:
            self.publish_number = m.get('PublishNumber')

        if m.get('PublishOrderId') is not None:
            self.publish_order_id = m.get('PublishOrderId')

        if m.get('UploadSequence') is not None:
            self.upload_sequence = m.get('UploadSequence')

        if m.get('WeappAction') is not None:
            self.weapp_action = m.get('WeappAction')

        return self

