# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms_enterprise20181101 import models as main_models
from darabonba.model import DaraModel

class CreateDataImportOrderRequest(DaraModel):
    def __init__(
        self,
        attachment_key: str = None,
        comment: str = None,
        param: main_models.CreateDataImportOrderRequestParam = None,
        real_login_user_uid: str = None,
        related_user_list: List[int] = None,
        tid: int = None,
    ):
        # The attachment key of the ticket, which is used to supplement the ticket information. You can call the [GetUserUploadFileJob](https://help.aliyun.com/document_detail/206069.html) operation to obtain the value of this parameter.
        self.attachment_key = attachment_key
        # The business background of the data import, which helps reduce communication costs.
        # 
        # This parameter is required.
        self.comment = comment
        # The ticket parameters.
        # 
        # This parameter is required.
        self.param = param
        # The UID of the Alibaba Cloud account that actually calls the API operation.
        self.real_login_user_uid = real_login_user_uid
        # The list of relevant users.
        self.related_user_list = related_user_list
        # The tenant ID. You can call the [GetUserActiveTenant](https://help.aliyun.com/document_detail/198073.html) or [ListUserTenants](https://help.aliyun.com/document_detail/198074.html) operation to obtain the value of this parameter.
        self.tid = tid

    def validate(self):
        if self.param:
            self.param.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attachment_key is not None:
            result['AttachmentKey'] = self.attachment_key

        if self.comment is not None:
            result['Comment'] = self.comment

        if self.param is not None:
            result['Param'] = self.param.to_map()

        if self.real_login_user_uid is not None:
            result['RealLoginUserUid'] = self.real_login_user_uid

        if self.related_user_list is not None:
            result['RelatedUserList'] = self.related_user_list

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttachmentKey') is not None:
            self.attachment_key = m.get('AttachmentKey')

        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('Param') is not None:
            temp_model = main_models.CreateDataImportOrderRequestParam()
            self.param = temp_model.from_map(m.get('Param'))

        if m.get('RealLoginUserUid') is not None:
            self.real_login_user_uid = m.get('RealLoginUserUid')

        if m.get('RelatedUserList') is not None:
            self.related_user_list = m.get('RelatedUserList')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

class CreateDataImportOrderRequestParam(DaraModel):
    def __init__(
        self,
        attachment_name: str = None,
        classify: str = None,
        csv_first_row_is_column_def: bool = None,
        db_item_list: List[main_models.CreateDataImportOrderRequestParamDbItemList] = None,
        exec_mode: str = None,
        file_encoding: str = None,
        file_type: str = None,
        ignore_error: bool = None,
        import_mode: str = None,
        insert_type: str = None,
        rollback_attachment_name: str = None,
        rollback_sql: str = None,
        rollback_sql_type: str = None,
        table_name: str = None,
    ):
        # The attachment key of the imported data. You can call the [GetUserUploadFileJob](https://help.aliyun.com/document_detail/206069.html) operation to obtain the value of this parameter.
        # 
        # This parameter is required.
        self.attachment_name = attachment_name
        # The reason for the data import.
        self.classify = classify
        # Specifies whether the first row of the CSV file contains column names. Valid values:
        # - **true**: The first row of the CSV file contains column names.
        # - **false**: The first row of the CSV file contains data.
        # 
        # > If **FileType** is set to **CSV**, this parameter is required.
        self.csv_first_row_is_column_def = csv_first_row_is_column_def
        # The list of databases to which data is to be imported. Currently, you can import data to only one database at a time.
        # 
        # This parameter is required.
        self.db_item_list = db_item_list
        # The execution method of the ticket. Valid values:
        # - **COMMITOR**: The submitter executes the ticket after the ticket is approved.
        # - **AUTO**: The ticket is automatically executed after it is approved.
        # - **LAST_AUDITOR**: The last approver executes the ticket after the ticket is approved.
        self.exec_mode = exec_mode
        # The encoding format of the file. Valid values:
        # - **AUTO**: Automatic recognition.
        # - **UTF-8**: UTF-8 encoding.
        # - **GBK**: GBK encoding.
        # - **ISO-8859-1**: ISO-8859-1 encoding.
        self.file_encoding = file_encoding
        # The type of the file. Valid values:
        # - **SQL**: SQL file.
        # - **CSV**: CSV file.
        # - **EXCEL**: Excel file.
        # - **JSON**: JSON file. Only specific databases, such as MongoDB, support JSON files.
        # 
        # This parameter is required.
        self.file_type = file_type
        # Specifies whether to ignore errors. Valid values:
        # - **true**: Ignores errors. If an error occurs, the failed SQL script is skipped and the execution continues.
        # - **false**: Does not ignore errors. If an error occurs, the subsequent SQL scripts are interrupted and no longer executed.
        self.ignore_error = ignore_error
        # The import mode. Valid values:
        # - **FAST_MODE**: Fast mode. The file is read during the execution phase, and the SQL statements are directly executed in the specified destination database. This mode has lower security than the safe mode but higher execution efficiency.
        # - **SAFE_MODE**: Safe mode. The file is parsed during the precheck phase, and the SQL or CSV data is cached in the database. During the execution phase, the data is read from the cache and executed in the specified destination database. This mode has higher security but lower execution efficiency than the fast mode.
        self.import_mode = import_mode
        # The insert type. Valid values:
        # 
        # - **INSERT**: The database checks the primary key when data is inserted. If a duplicate primary key exists, an error is reported.
        # - **INSERT_IGNORE**: If an identical record already exists in the table, the new data is ignored.
        # - **REPLACE_INTO**: If a row of data already exists in the table based on the primary key or unique index, the existing row is deleted before the new data is inserted.
        # 
        # > If **FileType** is set to **CSV**, this parameter is required.
        self.insert_type = insert_type
        # The attachment key of the rollback SQL statement. You can call the [GetUserUploadFileJob](https://help.aliyun.com/document_detail/206069.html) operation to obtain the value of this parameter.
        # 
        # > If **RollbackSqlType** is set to **ATTACHMENT**, this parameter is required.
        self.rollback_attachment_name = rollback_attachment_name
        # The rollback SQL statement.
        # > If **RollbackSqlType** is set to **TEXT**, this parameter is required.
        self.rollback_sql = rollback_sql
        # The submission method of the rollback SQL statement. Valid values:
        # - **TEXT**: Text.
        # - **ATTACHMENT**: Attachment.
        self.rollback_sql_type = rollback_sql_type
        # The name of the destination table to which data in the CSV file is imported.
        # > If **FileType** is set to **CSV**, this parameter is required.
        self.table_name = table_name

    def validate(self):
        if self.db_item_list:
            for v1 in self.db_item_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attachment_name is not None:
            result['AttachmentName'] = self.attachment_name

        if self.classify is not None:
            result['Classify'] = self.classify

        if self.csv_first_row_is_column_def is not None:
            result['CsvFirstRowIsColumnDef'] = self.csv_first_row_is_column_def

        result['DbItemList'] = []
        if self.db_item_list is not None:
            for k1 in self.db_item_list:
                result['DbItemList'].append(k1.to_map() if k1 else None)

        if self.exec_mode is not None:
            result['ExecMode'] = self.exec_mode

        if self.file_encoding is not None:
            result['FileEncoding'] = self.file_encoding

        if self.file_type is not None:
            result['FileType'] = self.file_type

        if self.ignore_error is not None:
            result['IgnoreError'] = self.ignore_error

        if self.import_mode is not None:
            result['ImportMode'] = self.import_mode

        if self.insert_type is not None:
            result['InsertType'] = self.insert_type

        if self.rollback_attachment_name is not None:
            result['RollbackAttachmentName'] = self.rollback_attachment_name

        if self.rollback_sql is not None:
            result['RollbackSQL'] = self.rollback_sql

        if self.rollback_sql_type is not None:
            result['RollbackSqlType'] = self.rollback_sql_type

        if self.table_name is not None:
            result['TableName'] = self.table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttachmentName') is not None:
            self.attachment_name = m.get('AttachmentName')

        if m.get('Classify') is not None:
            self.classify = m.get('Classify')

        if m.get('CsvFirstRowIsColumnDef') is not None:
            self.csv_first_row_is_column_def = m.get('CsvFirstRowIsColumnDef')

        self.db_item_list = []
        if m.get('DbItemList') is not None:
            for k1 in m.get('DbItemList'):
                temp_model = main_models.CreateDataImportOrderRequestParamDbItemList()
                self.db_item_list.append(temp_model.from_map(k1))

        if m.get('ExecMode') is not None:
            self.exec_mode = m.get('ExecMode')

        if m.get('FileEncoding') is not None:
            self.file_encoding = m.get('FileEncoding')

        if m.get('FileType') is not None:
            self.file_type = m.get('FileType')

        if m.get('IgnoreError') is not None:
            self.ignore_error = m.get('IgnoreError')

        if m.get('ImportMode') is not None:
            self.import_mode = m.get('ImportMode')

        if m.get('InsertType') is not None:
            self.insert_type = m.get('InsertType')

        if m.get('RollbackAttachmentName') is not None:
            self.rollback_attachment_name = m.get('RollbackAttachmentName')

        if m.get('RollbackSQL') is not None:
            self.rollback_sql = m.get('RollbackSQL')

        if m.get('RollbackSqlType') is not None:
            self.rollback_sql_type = m.get('RollbackSqlType')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        return self

class CreateDataImportOrderRequestParamDbItemList(DaraModel):
    def __init__(
        self,
        db_id: int = None,
        logic: bool = None,
    ):
        # The ID of the database. Databases are classified into physical databases and logical databases:
        # - Physical database ID: You can call the [ListDatabases](https://help.aliyun.com/document_detail/141873.html) or [SearchDatabase](https://help.aliyun.com/document_detail/141876.html) operation to obtain the value of this parameter.
        # - Logical database ID: You can call the [ListLogicDatabases](https://help.aliyun.com/document_detail/141874.html) or [SearchDatabase](https://help.aliyun.com/document_detail/141876.html) operation to obtain the value of this parameter.
        # 
        # This parameter is required.
        self.db_id = db_id
        # Specifies whether the database is a logical database. Valid values:
        # - **true**: The database is a logical database.
        # - **false**: The database is a physical database.
        # 
        # > If you set this parameter to **true**, the destination database must be a logical database.
        # 
        # This parameter is required.
        self.logic = logic

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.db_id is not None:
            result['DbId'] = self.db_id

        if self.logic is not None:
            result['Logic'] = self.logic

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DbId') is not None:
            self.db_id = m.get('DbId')

        if m.get('Logic') is not None:
            self.logic = m.get('Logic')

        return self

