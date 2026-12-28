# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateJenkinsImageScanTaskRequest(DaraModel):
    def __init__(
        self,
        digest: str = None,
        image_create: int = None,
        image_id: str = None,
        image_size: int = None,
        image_update: int = None,
        jenkins_env: str = None,
        namespace: str = None,
        repo_name: str = None,
        resource_directory_account_id: int = None,
        source_ip: str = None,
        tag: str = None,
        token: str = None,
        uuid: str = None,
    ):
        # The digest of the image.
        self.digest = digest
        # The time when the image was created.
        self.image_create = image_create
        # The ID of the image.
        self.image_id = image_id
        # The size of the image. Unit: bytes.
        self.image_size = image_size
        # The time when the image was updated. The value is a UNIX timestamp in milliseconds.
        self.image_update = image_update
        # The Jenkins environment context. You can leave this parameter empty or set it to the fixed value **release**.
        self.jenkins_env = jenkins_env
        # The namespace.
        self.namespace = namespace
        # The name of the repository.
        self.repo_name = repo_name
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to query this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The source IP address of the request.
        self.source_ip = source_ip
        # The tag of the image.
        self.tag = tag
        # The access token for the Jenkins image registry. You can obtain the token from the documentation center by navigating to Home > Security Center > User Guide > Container Protection > CI/CD Integration Settings. Alternatively, call the CreateJenkinsImageRegistry operation to create a CI/CD image registry and obtain the token from the Data.Token response parameter. For an existing registry, call the PageImageRegistry operation to query the token.
        self.token = token
        # The UUID of the image asset.
        self.uuid = uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.digest is not None:
            result['Digest'] = self.digest

        if self.image_create is not None:
            result['ImageCreate'] = self.image_create

        if self.image_id is not None:
            result['ImageId'] = self.image_id

        if self.image_size is not None:
            result['ImageSize'] = self.image_size

        if self.image_update is not None:
            result['ImageUpdate'] = self.image_update

        if self.jenkins_env is not None:
            result['JenkinsEnv'] = self.jenkins_env

        if self.namespace is not None:
            result['Namespace'] = self.namespace

        if self.repo_name is not None:
            result['RepoName'] = self.repo_name

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        if self.tag is not None:
            result['Tag'] = self.tag

        if self.token is not None:
            result['Token'] = self.token

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Digest') is not None:
            self.digest = m.get('Digest')

        if m.get('ImageCreate') is not None:
            self.image_create = m.get('ImageCreate')

        if m.get('ImageId') is not None:
            self.image_id = m.get('ImageId')

        if m.get('ImageSize') is not None:
            self.image_size = m.get('ImageSize')

        if m.get('ImageUpdate') is not None:
            self.image_update = m.get('ImageUpdate')

        if m.get('JenkinsEnv') is not None:
            self.jenkins_env = m.get('JenkinsEnv')

        if m.get('Namespace') is not None:
            self.namespace = m.get('Namespace')

        if m.get('RepoName') is not None:
            self.repo_name = m.get('RepoName')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('Tag') is not None:
            self.tag = m.get('Tag')

        if m.get('Token') is not None:
            self.token = m.get('Token')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

