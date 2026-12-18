# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dds20151201 import models as main_models
from darabonba.model import DaraModel

class CreateAccountRequest(DaraModel):
    def __init__(
        self,
        account_description: str = None,
        account_name: str = None,
        account_password: str = None,
        character_type: str = None,
        dbinstance_id: str = None,
        dbname: str = None,
        owner_account: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        roles: List[main_models.CreateAccountRequestRoles] = None,
    ):
        # The description of the account.
        # - The description cannot start with `http://` or `https://` (case-insensitive).
        # - It must start with a Chinese character or an English letter.
        # - The description can contain Chinese characters, English letters, underscores (_), hyphens (-), and digits. It must be 2 to 256 characters in length.
        # - Control characters are not allowed.
        self.account_description = account_description
        # The account name.
        # - Regular expression: `^[a-z]+[a-z0-9|_]*[a-z0-9]+$`. The name must start with a lowercase letter, end with a lowercase letter or a digit, and can contain lowercase letters, digits, and underscores (_). The name must be 2 to 16 characters in length.
        # - The reserved name `root` is not allowed (case-insensitive). It is a built-in system account and cannot be recreated.
        # - The name cannot start with `__cloud`, which is a reserved prefix for system accounts.
        # - If the name is invalid, the `InvalidAccountName.Malformed` error is returned.
        # 
        # This parameter is required.
        self.account_name = account_name
        # The account password.
        # - The password must be 8 to 32 characters in length. It can contain uppercase letters, lowercase letters, digits, and the following special characters: `!@#$%^&*()_+-=`.
        # - The password must contain at least **three** of the following character types: uppercase letters, lowercase letters, digits, and special characters.
        # - If the password is invalid, the `InvalidAccountPassword.Malformed` error is returned.
        # 
        # 
        # > For information about how to handle special characters, see [What do I do if a connection failure occurs because the account password in the connection string contains special characters?](https://help.aliyun.com/document_detail/471568.html)
        # 
        # This parameter is required.
        self.account_password = account_password
        # The account type.<br>Valid values:<br>- `normal`: replica set account. For a replica set instance, any value specified is processed as `normal`.<br>- `cs`: ConfigServer account of a sharded cluster instance.<br>- `db`: Shard direct connection account of a sharded cluster instance. For a sharded cluster instance, any value other than `cs` is processed as `db`.<br>Default value: `db`.
        self.character_type = character_type
        # The instance ID. For a sharded cluster instance, specify the ID of the sharded cluster. Account operations are performed from the perspective of the ConfigServer.
        # 
        # This parameter is required.
        self.dbinstance_id = dbinstance_id
        # The database to which the account belongs (authentication database).<br>
        # Default value: `admin`.<br>Rules: If this parameter is left empty, the request is allowed and the downstream system processes it as `admin`. If this parameter is specified, it must be 1 to 63 characters in length and cannot contain `/`, `\`, `.`, spaces, `"`, or `$`. The value cannot be `local`. If the value is invalid, the `InvalidParameter` error is returned.
        self.dbname = dbname
        self.owner_account = owner_account
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The list of authorization roles for the account. **Required for replica set and ConfigServer (cs) accounts**. **Must not be specified for Shard direct connection (db) accounts of sharded cluster instances**.
        # - **Globally prohibited roles** (returns `InvalidRoles.NotAllowed`): `root`, `clusterAdmin`, `hostManager`, `clusterManager`, `__system`, `__queryableBackup`, and `restore`.
        # - **Roles that can be authorized to any database (including admin)**: `read`, `userAdmin`, and `enableSharding`.
        # - **Roles that can only be authorized to non-admin databases** (returns `InvalidRoles.InvalidDB` if authorized to the admin database): `readWrite`, `dbAdmin`, and `dbOwner`.
        # - **Roles that can only be authorized to the admin database**: `readAnyDatabase`, `readWriteAnyDatabase`, `userAdminAnyDatabase`, `dbAdminAnyDatabase`, `clusterMonitor`, `backup`, and `alibabaCloudAdmin`. The `alibabaCloudAdmin` role is supported only for instances with kernel version 4.4 or later. For earlier versions, the `InvalidRoles.NotAllowed` error is returned.
        # - **Custom roles**: Roles other than the preceding ones are considered custom roles. They must already exist in the instance (you can call the DescribeAccountRoles operation to query them). Otherwise, the `InvalidRoles.NotFound` error is returned. The `Roles.N.DBName` parameter must be set to the database where the role is defined. Otherwise, the `InvalidRoles.DBNotMatch` error is returned.
        # - If the `Roles` parameter is missing entirely, the `MissingRoles` error is returned. If `Roles.N.Role` and `Roles.N.DBName` are not specified in pairs, the `InvalidRoles.Malformed` error is returned. If the `Roles` parameter is specified for a Shard direct connection (db) account of a sharded cluster instance, the `InvalidRoles.NotSupported` error is returned.
        self.roles = roles

    def validate(self):
        if self.roles:
            for v1 in self.roles:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_description is not None:
            result['AccountDescription'] = self.account_description

        if self.account_name is not None:
            result['AccountName'] = self.account_name

        if self.account_password is not None:
            result['AccountPassword'] = self.account_password

        if self.character_type is not None:
            result['CharacterType'] = self.character_type

        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.dbname is not None:
            result['DBName'] = self.dbname

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        result['Roles'] = []
        if self.roles is not None:
            for k1 in self.roles:
                result['Roles'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountDescription') is not None:
            self.account_description = m.get('AccountDescription')

        if m.get('AccountName') is not None:
            self.account_name = m.get('AccountName')

        if m.get('AccountPassword') is not None:
            self.account_password = m.get('AccountPassword')

        if m.get('CharacterType') is not None:
            self.character_type = m.get('CharacterType')

        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('DBName') is not None:
            self.dbname = m.get('DBName')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        self.roles = []
        if m.get('Roles') is not None:
            for k1 in m.get('Roles'):
                temp_model = main_models.CreateAccountRequestRoles()
                self.roles.append(temp_model.from_map(k1))

        return self



class CreateAccountRequestRoles(DaraModel):
    def __init__(
        self,
        dbname: str = None,
        role: str = None,
    ):
        # The database to which the account belongs (authentication database).<br>
        # Default value: `admin`.<br>Rules: If this parameter is left empty, the request is allowed and the downstream system processes it as `admin`. If this parameter is specified, it must be 1 to 63 characters in length and cannot contain `/`, `\`, `.`, spaces, `"`, or `$`. The value cannot be `local`. If the value is invalid, the `InvalidParameter` error is returned.
        self.dbname = dbname
        # The role name. It can be a built-in role or a custom role created on the instance. For information about the value rules, see [Roles parameter description](https://www.alibabacloud.com/help/en/mongodb/manage-database-accounts-through-the-console).
        self.role = role

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbname is not None:
            result['DBName'] = self.dbname

        if self.role is not None:
            result['Role'] = self.role

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBName') is not None:
            self.dbname = m.get('DBName')

        if m.get('Role') is not None:
            self.role = m.get('Role')

        return self

