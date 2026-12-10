# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDatabaseRequest(DaraModel):
    def __init__(
        self,
        account_name: str = None,
        account_privilege: str = None,
        character_set_name: str = None,
        client_token: str = None,
        collate: str = None,
        ctype: str = None,
        dbcluster_id: str = None,
        dbdescription: str = None,
        dbname: str = None,
        dry_run: bool = None,
        owner_account: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
    ):
        # The name of the account that is authorized to access the database. You can call the [DescribeAccounts](https://help.aliyun.com/document_detail/98107.html) operation to query account information.
        # 
        # > - Only standard accounts are supported. A privileged account has all permissions on the database by default and does not require authorization.
        # > - This parameter is required if the cluster is a PolarDB for PostgreSQL (Compatible with Oracle) or PolarDB for PostgreSQL cluster. This parameter is optional if the cluster is a PolarDB for MySQL cluster.
        self.account_name = account_name
        # The permissions of the account. Valid values:
        # * **ReadWrite**: read and write. 
        # * **ReadOnly**: read-only. 
        # * **DMLOnly**: DML-only. 
        # * **DDLOnly**: DDL-only.  
        # * **ReadIndex**: read-only and index.  
        # 
        # If you do not specify this parameter, the default value is **ReadWrite**.
        # 
        # 
        # > - This parameter takes effect only when **AccountName** is not empty.
        # > - This parameter is optional for PolarDB for PostgreSQL (Compatible with Oracle), PolarDB for PostgreSQL, and PolarDB for MySQL clusters. If **AccountName** is specified, the account becomes the owner of the created database.
        self.account_privilege = account_privilege
        # The character set. For information about the valid values of the character set, see [Character sets](https://help.aliyun.com/document_detail/99716.html).
        # 
        # This parameter is required.
        self.character_set_name = character_set_name
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the token, but you must make sure that the token is unique among different requests. The token can contain only ASCII characters and is case-sensitive. It can be up to 64 characters in length.
        self.client_token = client_token
        # The locale settings used to specify the collation of the new database.
        # 
        # > - The locale must be compatible with the character set specified by the **CharacterSetName** parameter.
        # > - This parameter is required if the cluster is a PolarDB for PostgreSQL (Compatible with Oracle) or PolarDB for PostgreSQL cluster. This parameter is optional if the cluster is a PolarDB for MySQL cluster.
        # To view the valid values of this parameter, log on to the PolarDB console, go to the **Databases** tab on the **Configuration and Management** page, and click **Create Database**.
        self.collate = collate
        # The locale settings used to specify the character classification of the database.
        # 
        # > - The locale must be compatible with the character set specified by the **CharacterSetName** parameter.
        # > - The value must be the same as the value of **Collate**.
        # > - This parameter is required if the cluster is a PolarDB for PostgreSQL (Compatible with Oracle) or PolarDB for PostgreSQL cluster. This parameter is optional if the cluster is a PolarDB for MySQL cluster.
        # To view the valid values of this parameter, log on to the PolarDB console, go to the **Databases** tab on the **Configuration and Management** page, and click **Create Database**.
        self.ctype = ctype
        # The ID of the cluster.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The description of the database. The description must meet the following requirements: 
        # * It cannot start with `http://` or `https://`. 
        # * It must be 2 to 256 characters in length.
        # 
        # > This parameter is required if the cluster is a PolarDB for PostgreSQL (Compatible with Oracle) or PolarDB for PostgreSQL cluster. This parameter is optional if the cluster is a PolarDB for MySQL cluster.
        self.dbdescription = dbdescription
        # The name of the database. The name must meet the following requirements:
        # * It can contain lowercase letters, digits, hyphens (-), and underscores (_).
        # * It must start with a letter and end with a letter or digit. It can be up to 64 characters in length. 
        # 
        # > - An underscore (_) counts as two characters.
        # > - Do not use reserved keywords as the database name, such as `test` and `mysql`.
        # 
        # This parameter is required.
        self.dbname = dbname
        # Specifies whether to perform only a dry run. Valid values: true and false. Default value: false. If you set this parameter to true, the system checks your identity and permissions, request parameters, destination cluster, engine-related parameters, and database name availability. If the dry run succeeds, the system returns the DryRunOperation error code and does not perform actual resource changes or tasks. If the dry run fails, the system returns a corresponding error code, such as InvalidDBName.Malformed. For example, if DryRun is set to true and the checks succeed, the system returns Code=DryRunOperation. If the checks fail, the system returns Code=InvalidDBName.Malformed. A dry run does not cover all quota, dependency, or conflict checks in the actual execution phase. Passing a dry run does not guarantee the success of the subsequent actual execution. If you set this parameter to false, the request is executed normally.
        self.dry_run = dry_run
        self.owner_account = owner_account
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_name is not None:
            result['AccountName'] = self.account_name

        if self.account_privilege is not None:
            result['AccountPrivilege'] = self.account_privilege

        if self.character_set_name is not None:
            result['CharacterSetName'] = self.character_set_name

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.collate is not None:
            result['Collate'] = self.collate

        if self.ctype is not None:
            result['Ctype'] = self.ctype

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.dbdescription is not None:
            result['DBDescription'] = self.dbdescription

        if self.dbname is not None:
            result['DBName'] = self.dbname

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountName') is not None:
            self.account_name = m.get('AccountName')

        if m.get('AccountPrivilege') is not None:
            self.account_privilege = m.get('AccountPrivilege')

        if m.get('CharacterSetName') is not None:
            self.character_set_name = m.get('CharacterSetName')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Collate') is not None:
            self.collate = m.get('Collate')

        if m.get('Ctype') is not None:
            self.ctype = m.get('Ctype')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('DBDescription') is not None:
            self.dbdescription = m.get('DBDescription')

        if m.get('DBName') is not None:
            self.dbname = m.get('DBName')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

