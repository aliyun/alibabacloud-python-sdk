# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class GetDownloadJobResponseBody(DaraModel):
    def __init__(
        self,
        configuration: main_models.GetDownloadJobResponseBodyConfiguration = None,
        create_time: str = None,
        description: str = None,
        display_name: str = None,
        execution_details: main_models.GetDownloadJobResponseBodyExecutionDetails = None,
        name: str = None,
        status: str = None,
    ):
        # The download configuration.
        self.configuration = configuration
        # The creation time.
        # 
        # The value is a UNIX timestamp in seconds. It represents the number of seconds that have elapsed since 00:00:00 UTC on January 1, 1970.
        self.create_time = create_time
        # The description.
        self.description = description
        # The display name.
        self.display_name = display_name
        # The execution details.
        self.execution_details = execution_details
        # The name of the download job.
        self.name = name
        # The status of the download job.
        self.status = status

    def validate(self):
        if self.configuration:
            self.configuration.validate()
        if self.execution_details:
            self.execution_details.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.configuration is not None:
            result['configuration'] = self.configuration.to_map()

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.execution_details is not None:
            result['executionDetails'] = self.execution_details.to_map()

        if self.name is not None:
            result['name'] = self.name

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('configuration') is not None:
            temp_model = main_models.GetDownloadJobResponseBodyConfiguration()
            self.configuration = temp_model.from_map(m.get('configuration'))

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('executionDetails') is not None:
            temp_model = main_models.GetDownloadJobResponseBodyExecutionDetails()
            self.execution_details = temp_model.from_map(m.get('executionDetails'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class GetDownloadJobResponseBodyExecutionDetails(DaraModel):
    def __init__(
        self,
        check_sum: str = None,
        error_message: str = None,
        execute_time: int = None,
        file_path: str = None,
        file_size: int = None,
        log_count: int = None,
        notice: str = None,
        progress: int = None,
    ):
        # The ETag of the file.
        self.check_sum = check_sum
        # The error message of the download.
        self.error_message = error_message
        # The execution time of the download, in milliseconds.
        self.execute_time = execute_time
        # The URL of the download result.
        self.file_path = file_path
        # The size of the downloaded file.
        self.file_size = file_size
        # The number of downloaded log entries.
        self.log_count = log_count
        # The notification text.
        self.notice = notice
        # The download progress.
        self.progress = progress

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_sum is not None:
            result['checkSum'] = self.check_sum

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.execute_time is not None:
            result['executeTime'] = self.execute_time

        if self.file_path is not None:
            result['filePath'] = self.file_path

        if self.file_size is not None:
            result['fileSize'] = self.file_size

        if self.log_count is not None:
            result['logCount'] = self.log_count

        if self.notice is not None:
            result['notice'] = self.notice

        if self.progress is not None:
            result['progress'] = self.progress

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('checkSum') is not None:
            self.check_sum = m.get('checkSum')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('executeTime') is not None:
            self.execute_time = m.get('executeTime')

        if m.get('filePath') is not None:
            self.file_path = m.get('filePath')

        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')

        if m.get('logCount') is not None:
            self.log_count = m.get('logCount')

        if m.get('notice') is not None:
            self.notice = m.get('notice')

        if m.get('progress') is not None:
            self.progress = m.get('progress')

        return self

class GetDownloadJobResponseBodyConfiguration(DaraModel):
    def __init__(
        self,
        allow_in_complete: bool = None,
        from_time: int = None,
        logstore: str = None,
        power_sql: bool = None,
        query: str = None,
        sink: main_models.GetDownloadJobResponseBodyConfigurationSink = None,
        to_time: int = None,
    ):
        # Indicates whether incomplete data can be downloaded.
        self.allow_in_complete = allow_in_complete
        # The start timestamp.
        # 
        # The value is a UNIX timestamp in seconds. It represents the number of seconds that have elapsed since 00:00:00 UTC on January 1, 1970.
        self.from_time = from_time
        # The source Logstore.
        self.logstore = logstore
        # Indicates whether PowerSQL is enabled.
        self.power_sql = power_sql
        # The query statement.
        self.query = query
        # The export configuration.
        self.sink = sink
        # The end timestamp.
        # 
        # The value is a UNIX timestamp in seconds. It represents the number of seconds that have elapsed since 00:00:00 UTC on January 1, 1970.
        self.to_time = to_time

    def validate(self):
        if self.sink:
            self.sink.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_in_complete is not None:
            result['allowInComplete'] = self.allow_in_complete

        if self.from_time is not None:
            result['fromTime'] = self.from_time

        if self.logstore is not None:
            result['logstore'] = self.logstore

        if self.power_sql is not None:
            result['powerSql'] = self.power_sql

        if self.query is not None:
            result['query'] = self.query

        if self.sink is not None:
            result['sink'] = self.sink.to_map()

        if self.to_time is not None:
            result['toTime'] = self.to_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('allowInComplete') is not None:
            self.allow_in_complete = m.get('allowInComplete')

        if m.get('fromTime') is not None:
            self.from_time = m.get('fromTime')

        if m.get('logstore') is not None:
            self.logstore = m.get('logstore')

        if m.get('powerSql') is not None:
            self.power_sql = m.get('powerSql')

        if m.get('query') is not None:
            self.query = m.get('query')

        if m.get('sink') is not None:
            temp_model = main_models.GetDownloadJobResponseBodyConfigurationSink()
            self.sink = temp_model.from_map(m.get('sink'))

        if m.get('toTime') is not None:
            self.to_time = m.get('toTime')

        return self

class GetDownloadJobResponseBodyConfigurationSink(DaraModel):
    def __init__(
        self,
        bucket: str = None,
        compression_type: str = None,
        content_type: str = None,
        prefix: str = None,
        role_arn: str = None,
        type: str = None,
    ):
        # The OSS bucket.
        self.bucket = bucket
        # The compression format.
        self.compression_type = compression_type
        # The format of the downloaded file.
        self.content_type = content_type
        # The file prefix used when logs are downloaded to the user bucket.
        self.prefix = prefix
        # The ARN of the role used for the download.
        self.role_arn = role_arn
        # The value is fixed to AliyunOSS.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket is not None:
            result['bucket'] = self.bucket

        if self.compression_type is not None:
            result['compressionType'] = self.compression_type

        if self.content_type is not None:
            result['contentType'] = self.content_type

        if self.prefix is not None:
            result['prefix'] = self.prefix

        if self.role_arn is not None:
            result['roleArn'] = self.role_arn

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bucket') is not None:
            self.bucket = m.get('bucket')

        if m.get('compressionType') is not None:
            self.compression_type = m.get('compressionType')

        if m.get('contentType') is not None:
            self.content_type = m.get('contentType')

        if m.get('prefix') is not None:
            self.prefix = m.get('prefix')

        if m.get('roleArn') is not None:
            self.role_arn = m.get('roleArn')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

