# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetSparkSessionResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetSparkSessionResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The creation ticket and the retrieved Livy server and Spark session information.
        self.data = data
        # The error code returned if the API request fails.
        self.error_code = error_code
        # The error message returned if the API request fails.
        self.error_msg = error_msg
        # The HTTP status code of the API request.
        self.http_code = http_code
        # The unique identifier of the request.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetSparkSessionResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetSparkSessionResponseBodyData(DaraModel):
    def __init__(
        self,
        cluster: str = None,
        error_msg: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        livy_access_token: str = None,
        livy_config: str = None,
        livy_inst_id: str = None,
        livy_name: str = None,
        livy_quota_nick_name: str = None,
        livy_status: str = None,
        project_name: str = None,
        spark_config: str = None,
        spark_id: str = None,
        spark_kind: str = None,
        spark_state: str = None,
        status: str = None,
        tenant_id: str = None,
        ticket_id: str = None,
        user_id: str = None,
        user_type: str = None,
    ):
        # The identifier of the computing cluster that runs the Livy server. This field may be empty if the instance has not been started.
        self.cluster = cluster
        # The reason recorded when the creation fails.
        self.error_msg = error_msg
        # The time when the ticket was created.
        self.gmt_create = gmt_create
        # The time when the ticket was last updated.
        self.gmt_modified = gmt_modified
        # The JSON Web Token (JWT) used to access the Livy server. This field may be empty if the server has not generated a token. The example shows a fictitious token.
        self.livy_access_token = livy_access_token
        # The Livy server configuration. The value is a JSON object string in which both the key and value of each item are strings.
        self.livy_config = livy_config
        # The ID of the MaxCompute instance that runs the Livy server. This field may be empty if the instance has not been started.
        self.livy_inst_id = livy_inst_id
        # The name of the associated Livy server.
        self.livy_name = livy_name
        # The name of the MaxCompute computing quota used by the Livy server.
        self.livy_quota_nick_name = livy_quota_nick_name
        # The status of the associated Livy server. Valid values:
        # - Waiting: Waiting to start.
        # - Starting: Starting.
        # - Running: Running.
        # - Restarting: Restarting.
        # - Terminating: Terminating.
        # - Terminated: Terminated.
        # - Failed: Failed.
        self.livy_status = livy_status
        # The name of the MaxCompute project to which the Livy server belongs.
        self.project_name = project_name
        # The Spark session configuration retrieved from Livy, returned as a JSON object string.
        self.spark_config = spark_config
        # The identifier of the Spark session in the associated Livy server. This field may be empty if the session has not been created.
        self.spark_id = spark_id
        # The type of the Spark session retrieved from Livy.
        self.spark_kind = spark_kind
        # The running status of the Spark session retrieved from Livy. A value of idle indicates that the session is ready and idle.
        self.spark_state = spark_state
        # The asynchronous creation status. Valid values:
        # - pending: The creation is in progress.
        # - created: The creation is complete.
        # - failed: The creation failed.
        self.status = status
        # The ID of the MaxCompute tenant that submitted the creation request.
        self.tenant_id = tenant_id
        # The ticket ID of the creation request.
        self.ticket_id = ticket_id
        # The ID of the user that submitted the creation request.
        self.user_id = user_id
        # The account type of the user to which the Livy server belongs. Valid values:
        # - customer: Alibaba Cloud account.
        # - sub: RAM user.
        # - AssumedRoleUser: STS temporary identity.
        self.user_type = user_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster is not None:
            result['cluster'] = self.cluster

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.gmt_create is not None:
            result['gmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['gmtModified'] = self.gmt_modified

        if self.livy_access_token is not None:
            result['livyAccessToken'] = self.livy_access_token

        if self.livy_config is not None:
            result['livyConfig'] = self.livy_config

        if self.livy_inst_id is not None:
            result['livyInstId'] = self.livy_inst_id

        if self.livy_name is not None:
            result['livyName'] = self.livy_name

        if self.livy_quota_nick_name is not None:
            result['livyQuotaNickName'] = self.livy_quota_nick_name

        if self.livy_status is not None:
            result['livyStatus'] = self.livy_status

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.spark_config is not None:
            result['sparkConfig'] = self.spark_config

        if self.spark_id is not None:
            result['sparkId'] = self.spark_id

        if self.spark_kind is not None:
            result['sparkKind'] = self.spark_kind

        if self.spark_state is not None:
            result['sparkState'] = self.spark_state

        if self.status is not None:
            result['status'] = self.status

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.ticket_id is not None:
            result['ticketId'] = self.ticket_id

        if self.user_id is not None:
            result['userId'] = self.user_id

        if self.user_type is not None:
            result['userType'] = self.user_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cluster') is not None:
            self.cluster = m.get('cluster')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('gmtCreate') is not None:
            self.gmt_create = m.get('gmtCreate')

        if m.get('gmtModified') is not None:
            self.gmt_modified = m.get('gmtModified')

        if m.get('livyAccessToken') is not None:
            self.livy_access_token = m.get('livyAccessToken')

        if m.get('livyConfig') is not None:
            self.livy_config = m.get('livyConfig')

        if m.get('livyInstId') is not None:
            self.livy_inst_id = m.get('livyInstId')

        if m.get('livyName') is not None:
            self.livy_name = m.get('livyName')

        if m.get('livyQuotaNickName') is not None:
            self.livy_quota_nick_name = m.get('livyQuotaNickName')

        if m.get('livyStatus') is not None:
            self.livy_status = m.get('livyStatus')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('sparkConfig') is not None:
            self.spark_config = m.get('sparkConfig')

        if m.get('sparkId') is not None:
            self.spark_id = m.get('sparkId')

        if m.get('sparkKind') is not None:
            self.spark_kind = m.get('sparkKind')

        if m.get('sparkState') is not None:
            self.spark_state = m.get('sparkState')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('ticketId') is not None:
            self.ticket_id = m.get('ticketId')

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        if m.get('userType') is not None:
            self.user_type = m.get('userType')

        return self

