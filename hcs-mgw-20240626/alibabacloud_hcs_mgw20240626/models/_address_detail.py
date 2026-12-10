# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_hcs_mgw20240626 import models as main_models
from darabonba.model import DaraModel



class AddressDetail(DaraModel):
    def __init__(
        self,
        access_id: str = None,
        access_secret: str = None,
        address_type: str = None,
        agent_list: str = None,
        bucket: str = None,
        data_type: str = None,
        domain: str = None,
        hdfs_auth_config: main_models.HdfsAuthConfig = None,
        inv_access_id: str = None,
        inv_access_secret: str = None,
        inv_bucket: str = None,
        inv_domain: str = None,
        inv_location: str = None,
        inv_path: str = None,
        inv_region_id: str = None,
        inv_role: str = None,
        prefix: str = None,
        queue_config: main_models.QueueConfig = None,
        region_id: str = None,
        role: str = None,
    ):
        # The AccessKey ID of the storage space.
        # 
        # This parameter is required.
        self.access_id = access_id
        # The AccessKey secret of the storage space.
        # 
        # This parameter is required.
        self.access_secret = access_secret
        # The data address type. Valid values:
        # - Object storage: oss, s3, qiniu, cos, bos, obs, ks3, ucloud, upyun, azure, gcp, and tos
        # - File storage: local, obsfs, and ftp
        # - Inventory: inv
        # 
        # This parameter is required.
        self.address_type = address_type
        # The associated agent. To access data through Express Connect circuits or VPNs, you must associate an agent.
        self.agent_list = agent_list
        # The storage space.
        # 
        # This parameter is required.
        self.bucket = bucket
        # The data type used for general inventory. When AddressType is set to inv, DataType specifies the actual storage type. Valid values: oss, s3, and obs.
        self.data_type = data_type
        # The domain name of the storage space.
        # 
        # This parameter is required.
        self.domain = domain
        self.hdfs_auth_config = hdfs_auth_config
        # The AccessKey ID of the inventory storage space.
        self.inv_access_id = inv_access_id
        # The AccessKey secret of the inventory storage space.
        self.inv_access_secret = inv_access_secret
        # The inventory storage space.
        self.inv_bucket = inv_bucket
        # The domain name of the inventory storage space.
        self.inv_domain = inv_domain
        # The type of the inventory storage space. Valid values: oss and s3.
        self.inv_location = inv_location
        # The inventory manifest file. Specifies the inventory list and format.
        self.inv_path = inv_path
        # The region of the inventory storage space. If the inventory storage space is OSS, you must specify the region of the inventory storage space by using the OSS-specific region ID format, and you do not need to specify the domain name of the inventory storage space.
        self.inv_region_id = inv_region_id
        # The authorized role of the inventory storage space. If the inventory storage space is OSS, you can specify an authorized role instead of specifying the AccessKey pair of the inventory storage space.
        self.inv_role = inv_role
        # The prefix of the storage space.
        self.prefix = prefix
        # The MSMQ configuration. The source data address for creating a synchronization node must have this configuration.
        self.queue_config = queue_config
        # The region of the storage space. If the storage space is OSS, you must specify the region of the storage space by using the OSS-specific region ID format, and you do not need to specify the domain name of the storage space.
        self.region_id = region_id
        # The authorized role. If the storage space is OSS, you can specify an authorized role instead of specifying the AccessKey pair of the storage space.
        self.role = role

    def validate(self):
        if self.hdfs_auth_config:
            self.hdfs_auth_config.validate()
        if self.queue_config:
            self.queue_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_id is not None:
            result['AccessId'] = self.access_id

        if self.access_secret is not None:
            result['AccessSecret'] = self.access_secret

        if self.address_type is not None:
            result['AddressType'] = self.address_type

        if self.agent_list is not None:
            result['AgentList'] = self.agent_list

        if self.bucket is not None:
            result['Bucket'] = self.bucket

        if self.data_type is not None:
            result['DataType'] = self.data_type

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.hdfs_auth_config is not None:
            result['HdfsAuthConfig'] = self.hdfs_auth_config.to_map()

        if self.inv_access_id is not None:
            result['InvAccessId'] = self.inv_access_id

        if self.inv_access_secret is not None:
            result['InvAccessSecret'] = self.inv_access_secret

        if self.inv_bucket is not None:
            result['InvBucket'] = self.inv_bucket

        if self.inv_domain is not None:
            result['InvDomain'] = self.inv_domain

        if self.inv_location is not None:
            result['InvLocation'] = self.inv_location

        if self.inv_path is not None:
            result['InvPath'] = self.inv_path

        if self.inv_region_id is not None:
            result['InvRegionId'] = self.inv_region_id

        if self.inv_role is not None:
            result['InvRole'] = self.inv_role

        if self.prefix is not None:
            result['Prefix'] = self.prefix

        if self.queue_config is not None:
            result['QueueConfig'] = self.queue_config.to_map()

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.role is not None:
            result['Role'] = self.role

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessId') is not None:
            self.access_id = m.get('AccessId')

        if m.get('AccessSecret') is not None:
            self.access_secret = m.get('AccessSecret')

        if m.get('AddressType') is not None:
            self.address_type = m.get('AddressType')

        if m.get('AgentList') is not None:
            self.agent_list = m.get('AgentList')

        if m.get('Bucket') is not None:
            self.bucket = m.get('Bucket')

        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('HdfsAuthConfig') is not None:
            temp_model = main_models.HdfsAuthConfig()
            self.hdfs_auth_config = temp_model.from_map(m.get('HdfsAuthConfig'))

        if m.get('InvAccessId') is not None:
            self.inv_access_id = m.get('InvAccessId')

        if m.get('InvAccessSecret') is not None:
            self.inv_access_secret = m.get('InvAccessSecret')

        if m.get('InvBucket') is not None:
            self.inv_bucket = m.get('InvBucket')

        if m.get('InvDomain') is not None:
            self.inv_domain = m.get('InvDomain')

        if m.get('InvLocation') is not None:
            self.inv_location = m.get('InvLocation')

        if m.get('InvPath') is not None:
            self.inv_path = m.get('InvPath')

        if m.get('InvRegionId') is not None:
            self.inv_region_id = m.get('InvRegionId')

        if m.get('InvRole') is not None:
            self.inv_role = m.get('InvRole')

        if m.get('Prefix') is not None:
            self.prefix = m.get('Prefix')

        if m.get('QueueConfig') is not None:
            temp_model = main_models.QueueConfig()
            self.queue_config = temp_model.from_map(m.get('QueueConfig'))

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Role') is not None:
            self.role = m.get('Role')

        return self

