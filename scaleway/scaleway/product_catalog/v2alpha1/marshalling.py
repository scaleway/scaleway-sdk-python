# This file was automatically generated. DO NOT EDIT.
# If you have any remark or suggestion do not hesitate to open an issue.

from typing import Any
from dateutil import parser

from scaleway_core.bridge import (
    unmarshal_Money,
)
from .types import (
    PublicCatalogProductProductBadge,
    PublicCatalogProductPropertiesApacheKafkaAvailableVolumeType,
    PublicCatalogProductPropertiesGenerativeApisTask,
    PublicCatalogProductPropertiesHardwareCPUArch,
    PublicCatalogProductPropertiesHardwareRAMECCType,
    PublicCatalogProductPropertiesManagedMongoDBStorageTypeStorageClass,
    PublicCatalogProductPropertiesManagedRelationalDatabaseStorageTypeStorageClass,
    PublicCatalogProductPropertiesObjectStorageClassTypeStorageClass,
    PublicCatalogProductPropertiesObjectStorageInternetTrafficTypeTrafficType,
    PublicCatalogProductPropertiesObjectStorageRestoreTypeRestoreType,
    PublicCatalogProductStatus,
    PublicCatalogProductPropertiesHardwareCPUPhysical,
    PublicCatalogProductPropertiesHardwareCPUVirtual,
    PublicCatalogProductPropertiesApacheKafkaNodeType,
    PublicCatalogProductPropertiesApacheKafkaStorageType,
    PublicCatalogProductPropertiesBlockStorageSnapshotType,
    PublicCatalogProductPropertiesBlockStorageVolumeType,
    PublicCatalogProductPropertiesHardwareCPU,
    PublicCatalogProductPropertiesHardwareGPU,
    PublicCatalogProductPropertiesHardwareNetwork,
    PublicCatalogProductPropertiesHardwareRAM,
    PublicCatalogProductPropertiesHardwareStorage,
    PublicCatalogProductPropertiesKubernetesKapsuleControlPlaneType,
    PublicCatalogProductPropertiesKubernetesKosmosControlPlaneType,
    PublicCatalogProductPropertiesKubernetesKosmosNodeType,
    PublicCatalogProductPropertiesLoadBalancerIPV4Type,
    PublicCatalogProductPropertiesLoadBalancerNodeType,
    PublicCatalogProductPropertiesManagedInferenceManagedInferenceCustomModelStorage,
    PublicCatalogProductPropertiesManagedInferenceManagedInferenceDeployment,
    PublicCatalogProductPropertiesManagedMongoDBManagementType,
    PublicCatalogProductPropertiesManagedMongoDBNodeType,
    PublicCatalogProductPropertiesManagedMongoDBStorageType,
    PublicCatalogProductPropertiesManagedRelationalDatabaseManagementType,
    PublicCatalogProductPropertiesManagedRelationalDatabaseMultiAzType,
    PublicCatalogProductPropertiesManagedRelationalDatabaseNodeType,
    PublicCatalogProductPropertiesManagedRelationalDatabaseStorageType,
    PublicCatalogProductPropertiesObjectStorageClassType,
    PublicCatalogProductPropertiesObjectStorageInternetTrafficType,
    PublicCatalogProductPropertiesObjectStorageRegionTrafficType,
    PublicCatalogProductPropertiesObjectStorageRestoreType,
    PublicCatalogProductPropertiesServerlessContainersCPUType,
    PublicCatalogProductPropertiesServerlessContainersMemoryType,
    PublicCatalogProductPropertiesServerlessFunctionsConsumptionType,
    PublicCatalogProductPropertiesServerlessFunctionsFreeTierType,
    PublicCatalogProductPropertiesServerlessFunctionsProvisionType,
    PublicCatalogProductPropertiesServerlessFunctionsRequestType,
    PublicCatalogProductPropertiesServerlessFunctionsRuntimeResource,
    PublicCatalogProductPropertiesServerlessJobsCPUType,
    PublicCatalogProductPropertiesServerlessJobsMemoryType,
    PublicCatalogProductPropertiesApacheKafka,
    PublicCatalogProductPropertiesAppleSilicon,
    PublicCatalogProductPropertiesBlockStorage,
    PublicCatalogProductPropertiesCockpit,
    PublicCatalogProductPropertiesDedibox,
    PublicCatalogProductPropertiesElasticMetal,
    PublicCatalogProductPropertiesFileStorage,
    PublicCatalogProductPropertiesGenerativeApis,
    PublicCatalogProductPropertiesHardware,
    PublicCatalogProductPropertiesInstance,
    PublicCatalogProductPropertiesInstanceLocalSSDSnapshot,
    PublicCatalogProductPropertiesInstanceLocalSSDStorage,
    PublicCatalogProductPropertiesKeyManager,
    PublicCatalogProductPropertiesKubernetes,
    PublicCatalogProductPropertiesLoadBalancer,
    PublicCatalogProductPropertiesManagedInference,
    PublicCatalogProductPropertiesManagedMongoDB,
    PublicCatalogProductPropertiesManagedRedisDatabase,
    PublicCatalogProductPropertiesManagedRelationalDatabase,
    PublicCatalogProductPropertiesObjectStorage,
    PublicCatalogProductPropertiesOpenSearch,
    PublicCatalogProductPropertiesSecretManager,
    PublicCatalogProductPropertiesServerlessContainers,
    PublicCatalogProductPropertiesServerlessFunctions,
    PublicCatalogProductPropertiesServerlessJobs,
    PublicCatalogProductPropertiesServerlessSqlDatabase,
    PublicCatalogProductPropertiesSupportPlan,
    PublicCatalogProductEnvironmentalImpactEstimation,
    PublicCatalogProductLocality,
    PublicCatalogProductPrice,
    PublicCatalogProductProperties,
    PublicCatalogProductUnitOfMeasure,
    PublicCatalogProduct,
    ListPublicCatalogProductsResponse,
)


def unmarshal_PublicCatalogProductPropertiesHardwareCPUPhysical(
    data: Any,
) -> PublicCatalogProductPropertiesHardwareCPUPhysical:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesHardwareCPUPhysical' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("sockets", None)
    if field is not None:
        args["sockets"] = field
    else:
        args["sockets"] = 0

    field = data.get("cores_per_socket", None)
    if field is not None:
        args["cores_per_socket"] = field
    else:
        args["cores_per_socket"] = 0

    field = data.get("threads_per_core", None)
    if field is not None:
        args["threads_per_core"] = field
    else:
        args["threads_per_core"] = 0

    field = data.get("frequency", None)
    if field is not None:
        args["frequency"] = field
    else:
        args["frequency"] = 0

    field = data.get("benchmark", None)
    if field is not None:
        args["benchmark"] = field
    else:
        args["benchmark"] = 0

    return PublicCatalogProductPropertiesHardwareCPUPhysical(**args)


def unmarshal_PublicCatalogProductPropertiesHardwareCPUVirtual(
    data: Any,
) -> PublicCatalogProductPropertiesHardwareCPUVirtual:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesHardwareCPUVirtual' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("count", None)
    if field is not None:
        args["count"] = field
    else:
        args["count"] = 0

    return PublicCatalogProductPropertiesHardwareCPUVirtual(**args)


def unmarshal_PublicCatalogProductPropertiesApacheKafkaNodeType(
    data: Any,
) -> PublicCatalogProductPropertiesApacheKafkaNodeType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesApacheKafkaNodeType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("versions", None)
    if field is not None:
        args["versions"] = field
    else:
        args["versions"] = []

    field = data.get("vcpu_count", None)
    if field is not None:
        args["vcpu_count"] = field
    else:
        args["vcpu_count"] = 0

    field = data.get("is_multi_az", None)
    if field is not None:
        args["is_multi_az"] = field
    else:
        args["is_multi_az"] = False

    field = data.get("memory_size", None)
    if field is not None:
        args["memory_size"] = field
    else:
        args["memory_size"] = 0

    return PublicCatalogProductPropertiesApacheKafkaNodeType(**args)


def unmarshal_PublicCatalogProductPropertiesApacheKafkaStorageType(
    data: Any,
) -> PublicCatalogProductPropertiesApacheKafkaStorageType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesApacheKafkaStorageType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("type", None)
    if field is not None:
        args["type_"] = field
    else:
        args["type_"] = (
            PublicCatalogProductPropertiesApacheKafkaAvailableVolumeType.UNKNOWN_TYPE
        )

    field = data.get("min_size", None)
    if field is not None:
        args["min_size"] = field
    else:
        args["min_size"] = 0

    field = data.get("max_size", None)
    if field is not None:
        args["max_size"] = field
    else:
        args["max_size"] = 0

    field = data.get("is_multi_az", None)
    if field is not None:
        args["is_multi_az"] = field
    else:
        args["is_multi_az"] = False

    return PublicCatalogProductPropertiesApacheKafkaStorageType(**args)


def unmarshal_PublicCatalogProductPropertiesBlockStorageSnapshotType(
    data: Any,
) -> PublicCatalogProductPropertiesBlockStorageSnapshotType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesBlockStorageSnapshotType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesBlockStorageSnapshotType(**args)


def unmarshal_PublicCatalogProductPropertiesBlockStorageVolumeType(
    data: Any,
) -> PublicCatalogProductPropertiesBlockStorageVolumeType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesBlockStorageVolumeType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("min_size", None)
    if field is not None:
        args["min_size"] = field
    else:
        args["min_size"] = 0

    field = data.get("max_size", None)
    if field is not None:
        args["max_size"] = field
    else:
        args["max_size"] = 0

    return PublicCatalogProductPropertiesBlockStorageVolumeType(**args)


def unmarshal_PublicCatalogProductPropertiesHardwareCPU(
    data: Any,
) -> PublicCatalogProductPropertiesHardwareCPU:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesHardwareCPU' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("description", None)
    if field is not None:
        args["description"] = field
    else:
        args["description"] = None

    field = data.get("arch", None)
    if field is not None:
        args["arch"] = field
    else:
        args["arch"] = PublicCatalogProductPropertiesHardwareCPUArch.UNKNOWN_ARCH

    field = data.get("type", None)
    if field is not None:
        args["type_"] = field
    else:
        args["type_"] = None

    field = data.get("threads", None)
    if field is not None:
        args["threads"] = field
    else:
        args["threads"] = 0

    field = data.get("shared", None)
    if field is not None:
        args["shared"] = field
    else:
        args["shared"] = False

    field = data.get("virtual", None)
    if field is not None:
        args["virtual"] = unmarshal_PublicCatalogProductPropertiesHardwareCPUVirtual(
            field
        )
    else:
        args["virtual"] = None

    field = data.get("physical", None)
    if field is not None:
        args["physical"] = unmarshal_PublicCatalogProductPropertiesHardwareCPUPhysical(
            field
        )
    else:
        args["physical"] = None

    return PublicCatalogProductPropertiesHardwareCPU(**args)


def unmarshal_PublicCatalogProductPropertiesHardwareGPU(
    data: Any,
) -> PublicCatalogProductPropertiesHardwareGPU:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesHardwareGPU' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("description", None)
    if field is not None:
        args["description"] = field
    else:
        args["description"] = None

    field = data.get("count", None)
    if field is not None:
        args["count"] = field
    else:
        args["count"] = 0

    field = data.get("type", None)
    if field is not None:
        args["type_"] = field
    else:
        args["type_"] = None

    return PublicCatalogProductPropertiesHardwareGPU(**args)


def unmarshal_PublicCatalogProductPropertiesHardwareNetwork(
    data: Any,
) -> PublicCatalogProductPropertiesHardwareNetwork:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesHardwareNetwork' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("description", None)
    if field is not None:
        args["description"] = field
    else:
        args["description"] = None

    field = data.get("internal_bandwidth", None)
    if field is not None:
        args["internal_bandwidth"] = field
    else:
        args["internal_bandwidth"] = 0

    field = data.get("public_bandwidth", None)
    if field is not None:
        args["public_bandwidth"] = field
    else:
        args["public_bandwidth"] = 0

    field = data.get("max_public_bandwidth", None)
    if field is not None:
        args["max_public_bandwidth"] = field
    else:
        args["max_public_bandwidth"] = 0

    return PublicCatalogProductPropertiesHardwareNetwork(**args)


def unmarshal_PublicCatalogProductPropertiesHardwareRAM(
    data: Any,
) -> PublicCatalogProductPropertiesHardwareRAM:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesHardwareRAM' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("description", None)
    if field is not None:
        args["description"] = field
    else:
        args["description"] = None

    field = data.get("size", None)
    if field is not None:
        args["size"] = field
    else:
        args["size"] = 0

    field = data.get("type", None)
    if field is not None:
        args["type_"] = field
    else:
        args["type_"] = None

    field = data.get("ecc_type", None)
    if field is not None:
        args["ecc_type"] = field
    else:
        args["ecc_type"] = (
            PublicCatalogProductPropertiesHardwareRAMECCType.UNKNOWN_ECC_TYPE
        )

    return PublicCatalogProductPropertiesHardwareRAM(**args)


def unmarshal_PublicCatalogProductPropertiesHardwareStorage(
    data: Any,
) -> PublicCatalogProductPropertiesHardwareStorage:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesHardwareStorage' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("description", None)
    if field is not None:
        args["description"] = field
    else:
        args["description"] = None

    field = data.get("total", None)
    if field is not None:
        args["total"] = field
    else:
        args["total"] = 0

    return PublicCatalogProductPropertiesHardwareStorage(**args)


def unmarshal_PublicCatalogProductPropertiesKubernetesKapsuleControlPlaneType(
    data: Any,
) -> PublicCatalogProductPropertiesKubernetesKapsuleControlPlaneType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesKubernetesKapsuleControlPlaneType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesKubernetesKapsuleControlPlaneType(**args)


def unmarshal_PublicCatalogProductPropertiesKubernetesKosmosControlPlaneType(
    data: Any,
) -> PublicCatalogProductPropertiesKubernetesKosmosControlPlaneType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesKubernetesKosmosControlPlaneType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesKubernetesKosmosControlPlaneType(**args)


def unmarshal_PublicCatalogProductPropertiesKubernetesKosmosNodeType(
    data: Any,
) -> PublicCatalogProductPropertiesKubernetesKosmosNodeType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesKubernetesKosmosNodeType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesKubernetesKosmosNodeType(**args)


def unmarshal_PublicCatalogProductPropertiesLoadBalancerIPV4Type(
    data: Any,
) -> PublicCatalogProductPropertiesLoadBalancerIPV4Type:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesLoadBalancerIPV4Type' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesLoadBalancerIPV4Type(**args)


def unmarshal_PublicCatalogProductPropertiesLoadBalancerNodeType(
    data: Any,
) -> PublicCatalogProductPropertiesLoadBalancerNodeType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesLoadBalancerNodeType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("offer_id", None)
    if field is not None:
        args["offer_id"] = field
    else:
        args["offer_id"] = None

    field = data.get("multi_cloud_provider", None)
    if field is not None:
        args["multi_cloud_provider"] = field
    else:
        args["multi_cloud_provider"] = False

    field = data.get("bandwidth", None)
    if field is not None:
        args["bandwidth"] = field
    else:
        args["bandwidth"] = 0

    return PublicCatalogProductPropertiesLoadBalancerNodeType(**args)


def unmarshal_PublicCatalogProductPropertiesManagedInferenceManagedInferenceCustomModelStorage(
    data: Any,
) -> PublicCatalogProductPropertiesManagedInferenceManagedInferenceCustomModelStorage:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesManagedInferenceManagedInferenceCustomModelStorage' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesManagedInferenceManagedInferenceCustomModelStorage(
        **args
    )


def unmarshal_PublicCatalogProductPropertiesManagedInferenceManagedInferenceDeployment(
    data: Any,
) -> PublicCatalogProductPropertiesManagedInferenceManagedInferenceDeployment:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesManagedInferenceManagedInferenceDeployment' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("instance_gpu_name", None)
    if field is not None:
        args["instance_gpu_name"] = field
    else:
        args["instance_gpu_name"] = None

    return PublicCatalogProductPropertiesManagedInferenceManagedInferenceDeployment(
        **args
    )


def unmarshal_PublicCatalogProductPropertiesManagedMongoDBManagementType(
    data: Any,
) -> PublicCatalogProductPropertiesManagedMongoDBManagementType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesManagedMongoDBManagementType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesManagedMongoDBManagementType(**args)


def unmarshal_PublicCatalogProductPropertiesManagedMongoDBNodeType(
    data: Any,
) -> PublicCatalogProductPropertiesManagedMongoDBNodeType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesManagedMongoDBNodeType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesManagedMongoDBNodeType(**args)


def unmarshal_PublicCatalogProductPropertiesManagedMongoDBStorageType(
    data: Any,
) -> PublicCatalogProductPropertiesManagedMongoDBStorageType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesManagedMongoDBStorageType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("storage_class", None)
    if field is not None:
        args["storage_class"] = field
    else:
        args["storage_class"] = (
            PublicCatalogProductPropertiesManagedMongoDBStorageTypeStorageClass.UNKNOWN_STORAGE_CLASS
        )

    return PublicCatalogProductPropertiesManagedMongoDBStorageType(**args)


def unmarshal_PublicCatalogProductPropertiesManagedRelationalDatabaseManagementType(
    data: Any,
) -> PublicCatalogProductPropertiesManagedRelationalDatabaseManagementType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesManagedRelationalDatabaseManagementType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesManagedRelationalDatabaseManagementType(**args)


def unmarshal_PublicCatalogProductPropertiesManagedRelationalDatabaseMultiAzType(
    data: Any,
) -> PublicCatalogProductPropertiesManagedRelationalDatabaseMultiAzType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesManagedRelationalDatabaseMultiAzType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesManagedRelationalDatabaseMultiAzType(**args)


def unmarshal_PublicCatalogProductPropertiesManagedRelationalDatabaseNodeType(
    data: Any,
) -> PublicCatalogProductPropertiesManagedRelationalDatabaseNodeType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesManagedRelationalDatabaseNodeType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesManagedRelationalDatabaseNodeType(**args)


def unmarshal_PublicCatalogProductPropertiesManagedRelationalDatabaseStorageType(
    data: Any,
) -> PublicCatalogProductPropertiesManagedRelationalDatabaseStorageType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesManagedRelationalDatabaseStorageType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("storage_class", None)
    if field is not None:
        args["storage_class"] = field
    else:
        args["storage_class"] = (
            PublicCatalogProductPropertiesManagedRelationalDatabaseStorageTypeStorageClass.UNKNOWN_STORAGE_CLASS
        )

    return PublicCatalogProductPropertiesManagedRelationalDatabaseStorageType(**args)


def unmarshal_PublicCatalogProductPropertiesObjectStorageClassType(
    data: Any,
) -> PublicCatalogProductPropertiesObjectStorageClassType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesObjectStorageClassType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("storage_class", None)
    if field is not None:
        args["storage_class"] = field
    else:
        args["storage_class"] = (
            PublicCatalogProductPropertiesObjectStorageClassTypeStorageClass.UNKNOWN_STORAGE_CLASS
        )

    return PublicCatalogProductPropertiesObjectStorageClassType(**args)


def unmarshal_PublicCatalogProductPropertiesObjectStorageInternetTrafficType(
    data: Any,
) -> PublicCatalogProductPropertiesObjectStorageInternetTrafficType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesObjectStorageInternetTrafficType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("traffic_type", None)
    if field is not None:
        args["traffic_type"] = field
    else:
        args["traffic_type"] = (
            PublicCatalogProductPropertiesObjectStorageInternetTrafficTypeTrafficType.UNKNOWN_TRAFFIC_TYPE
        )

    return PublicCatalogProductPropertiesObjectStorageInternetTrafficType(**args)


def unmarshal_PublicCatalogProductPropertiesObjectStorageRegionTrafficType(
    data: Any,
) -> PublicCatalogProductPropertiesObjectStorageRegionTrafficType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesObjectStorageRegionTrafficType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("region_destination", None)
    if field is not None:
        args["region_destination"] = field
    else:
        args["region_destination"] = None

    return PublicCatalogProductPropertiesObjectStorageRegionTrafficType(**args)


def unmarshal_PublicCatalogProductPropertiesObjectStorageRestoreType(
    data: Any,
) -> PublicCatalogProductPropertiesObjectStorageRestoreType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesObjectStorageRestoreType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("restore_type", None)
    if field is not None:
        args["restore_type"] = field
    else:
        args["restore_type"] = (
            PublicCatalogProductPropertiesObjectStorageRestoreTypeRestoreType.UNKNOWN_RESTORE_TYPE
        )

    return PublicCatalogProductPropertiesObjectStorageRestoreType(**args)


def unmarshal_PublicCatalogProductPropertiesServerlessContainersCPUType(
    data: Any,
) -> PublicCatalogProductPropertiesServerlessContainersCPUType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesServerlessContainersCPUType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("mvcpu_counts", None)
    if field is not None:
        args["mvcpu_counts"] = field
    else:
        args["mvcpu_counts"] = []

    return PublicCatalogProductPropertiesServerlessContainersCPUType(**args)


def unmarshal_PublicCatalogProductPropertiesServerlessContainersMemoryType(
    data: Any,
) -> PublicCatalogProductPropertiesServerlessContainersMemoryType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesServerlessContainersMemoryType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("sizes", None)
    if field is not None:
        args["sizes"] = field
    else:
        args["sizes"] = []

    return PublicCatalogProductPropertiesServerlessContainersMemoryType(**args)


def unmarshal_PublicCatalogProductPropertiesServerlessFunctionsConsumptionType(
    data: Any,
) -> PublicCatalogProductPropertiesServerlessFunctionsConsumptionType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesServerlessFunctionsConsumptionType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesServerlessFunctionsConsumptionType(**args)


def unmarshal_PublicCatalogProductPropertiesServerlessFunctionsFreeTierType(
    data: Any,
) -> PublicCatalogProductPropertiesServerlessFunctionsFreeTierType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesServerlessFunctionsFreeTierType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesServerlessFunctionsFreeTierType(**args)


def unmarshal_PublicCatalogProductPropertiesServerlessFunctionsProvisionType(
    data: Any,
) -> PublicCatalogProductPropertiesServerlessFunctionsProvisionType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesServerlessFunctionsProvisionType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesServerlessFunctionsProvisionType(**args)


def unmarshal_PublicCatalogProductPropertiesServerlessFunctionsRequestType(
    data: Any,
) -> PublicCatalogProductPropertiesServerlessFunctionsRequestType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesServerlessFunctionsRequestType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesServerlessFunctionsRequestType(**args)


def unmarshal_PublicCatalogProductPropertiesServerlessFunctionsRuntimeResource(
    data: Any,
) -> PublicCatalogProductPropertiesServerlessFunctionsRuntimeResource:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesServerlessFunctionsRuntimeResource' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("memory_size", None)
    if field is not None:
        args["memory_size"] = field
    else:
        args["memory_size"] = 0

    field = data.get("mvcpu_count", None)
    if field is not None:
        args["mvcpu_count"] = field
    else:
        args["mvcpu_count"] = 0

    return PublicCatalogProductPropertiesServerlessFunctionsRuntimeResource(**args)


def unmarshal_PublicCatalogProductPropertiesServerlessJobsCPUType(
    data: Any,
) -> PublicCatalogProductPropertiesServerlessJobsCPUType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesServerlessJobsCPUType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("mvcpu_counts", None)
    if field is not None:
        args["mvcpu_counts"] = field
    else:
        args["mvcpu_counts"] = []

    return PublicCatalogProductPropertiesServerlessJobsCPUType(**args)


def unmarshal_PublicCatalogProductPropertiesServerlessJobsMemoryType(
    data: Any,
) -> PublicCatalogProductPropertiesServerlessJobsMemoryType:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesServerlessJobsMemoryType' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("sizes", None)
    if field is not None:
        args["sizes"] = field
    else:
        args["sizes"] = []

    return PublicCatalogProductPropertiesServerlessJobsMemoryType(**args)


def unmarshal_PublicCatalogProductPropertiesApacheKafka(
    data: Any,
) -> PublicCatalogProductPropertiesApacheKafka:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesApacheKafka' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("node", None)
    if field is not None:
        args["node"] = unmarshal_PublicCatalogProductPropertiesApacheKafkaNodeType(
            field
        )
    else:
        args["node"] = None

    field = data.get("storage", None)
    if field is not None:
        args["storage"] = (
            unmarshal_PublicCatalogProductPropertiesApacheKafkaStorageType(field)
        )
    else:
        args["storage"] = None

    return PublicCatalogProductPropertiesApacheKafka(**args)


def unmarshal_PublicCatalogProductPropertiesAppleSilicon(
    data: Any,
) -> PublicCatalogProductPropertiesAppleSilicon:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesAppleSilicon' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("range", None)
    if field is not None:
        args["range"] = field
    else:
        args["range"] = None

    field = data.get("server_type", None)
    if field is not None:
        args["server_type"] = field
    else:
        args["server_type"] = None

    return PublicCatalogProductPropertiesAppleSilicon(**args)


def unmarshal_PublicCatalogProductPropertiesBlockStorage(
    data: Any,
) -> PublicCatalogProductPropertiesBlockStorage:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesBlockStorage' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("min_volume_size", None)
    if field is not None:
        args["min_volume_size"] = field
    else:
        args["min_volume_size"] = None

    field = data.get("max_volume_size", None)
    if field is not None:
        args["max_volume_size"] = field
    else:
        args["max_volume_size"] = None

    field = data.get("snapshot", None)
    if field is not None:
        args["snapshot"] = (
            unmarshal_PublicCatalogProductPropertiesBlockStorageSnapshotType(field)
        )
    else:
        args["snapshot"] = None

    field = data.get("volume", None)
    if field is not None:
        args["volume"] = unmarshal_PublicCatalogProductPropertiesBlockStorageVolumeType(
            field
        )
    else:
        args["volume"] = None

    return PublicCatalogProductPropertiesBlockStorage(**args)


def unmarshal_PublicCatalogProductPropertiesCockpit(
    data: Any,
) -> PublicCatalogProductPropertiesCockpit:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesCockpit' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesCockpit(**args)


def unmarshal_PublicCatalogProductPropertiesDedibox(
    data: Any,
) -> PublicCatalogProductPropertiesDedibox:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesDedibox' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("range", None)
    if field is not None:
        args["range"] = field
    else:
        args["range"] = None

    field = data.get("offer_id", None)
    if field is not None:
        args["offer_id"] = field
    else:
        args["offer_id"] = 0

    return PublicCatalogProductPropertiesDedibox(**args)


def unmarshal_PublicCatalogProductPropertiesElasticMetal(
    data: Any,
) -> PublicCatalogProductPropertiesElasticMetal:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesElasticMetal' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("range", None)
    if field is not None:
        args["range"] = field
    else:
        args["range"] = None

    field = data.get("offer_id", None)
    if field is not None:
        args["offer_id"] = field
    else:
        args["offer_id"] = None

    return PublicCatalogProductPropertiesElasticMetal(**args)


def unmarshal_PublicCatalogProductPropertiesFileStorage(
    data: Any,
) -> PublicCatalogProductPropertiesFileStorage:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesFileStorage' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("min_size", None)
    if field is not None:
        args["min_size"] = field
    else:
        args["min_size"] = 0

    field = data.get("max_size", None)
    if field is not None:
        args["max_size"] = field
    else:
        args["max_size"] = 0

    return PublicCatalogProductPropertiesFileStorage(**args)


def unmarshal_PublicCatalogProductPropertiesGenerativeApis(
    data: Any,
) -> PublicCatalogProductPropertiesGenerativeApis:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesGenerativeApis' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("reasoning", None)
    if field is not None:
        args["reasoning"] = field
    else:
        args["reasoning"] = None

    field = data.get("supported_apis", None)
    if field is not None:
        args["supported_apis"] = field
    else:
        args["supported_apis"] = None

    field = data.get("consumption_mode", None)
    if field is not None:
        args["consumption_mode"] = field
    else:
        args["consumption_mode"] = None

    field = data.get("provider_name", None)
    if field is not None:
        args["provider_name"] = field
    else:
        args["provider_name"] = None

    field = data.get("tasks", None)
    if field is not None:
        args["tasks"] = (
            [PublicCatalogProductPropertiesGenerativeApisTask(v) for v in field]
            if field is not None
            else None
        )
    else:
        args["tasks"] = None

    field = data.get("token_type", None)
    if field is not None:
        args["token_type"] = field
    else:
        args["token_type"] = None

    field = data.get("supported_reasoning_values", None)
    if field is not None:
        args["supported_reasoning_values"] = field
    else:
        args["supported_reasoning_values"] = None

    field = data.get("default_reasoning_value", None)
    if field is not None:
        args["default_reasoning_value"] = field
    else:
        args["default_reasoning_value"] = None

    return PublicCatalogProductPropertiesGenerativeApis(**args)


def unmarshal_PublicCatalogProductPropertiesHardware(
    data: Any,
) -> PublicCatalogProductPropertiesHardware:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesHardware' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("cpu", None)
    if field is not None:
        args["cpu"] = unmarshal_PublicCatalogProductPropertiesHardwareCPU(field)
    else:
        args["cpu"] = None

    field = data.get("ram", None)
    if field is not None:
        args["ram"] = unmarshal_PublicCatalogProductPropertiesHardwareRAM(field)
    else:
        args["ram"] = None

    field = data.get("storage", None)
    if field is not None:
        args["storage"] = unmarshal_PublicCatalogProductPropertiesHardwareStorage(field)
    else:
        args["storage"] = None

    field = data.get("network", None)
    if field is not None:
        args["network"] = unmarshal_PublicCatalogProductPropertiesHardwareNetwork(field)
    else:
        args["network"] = None

    field = data.get("gpu", None)
    if field is not None:
        args["gpu"] = unmarshal_PublicCatalogProductPropertiesHardwareGPU(field)
    else:
        args["gpu"] = None

    return PublicCatalogProductPropertiesHardware(**args)


def unmarshal_PublicCatalogProductPropertiesInstance(
    data: Any,
) -> PublicCatalogProductPropertiesInstance:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesInstance' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("range", None)
    if field is not None:
        args["range"] = field
    else:
        args["range"] = None

    field = data.get("offer_id", None)
    if field is not None:
        args["offer_id"] = field
    else:
        args["offer_id"] = None

    field = data.get("recommended_replacement_offer_ids", None)
    if field is not None:
        args["recommended_replacement_offer_ids"] = field
    else:
        args["recommended_replacement_offer_ids"] = []

    return PublicCatalogProductPropertiesInstance(**args)


def unmarshal_PublicCatalogProductPropertiesInstanceLocalSSDSnapshot(
    data: Any,
) -> PublicCatalogProductPropertiesInstanceLocalSSDSnapshot:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesInstanceLocalSSDSnapshot' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesInstanceLocalSSDSnapshot(**args)


def unmarshal_PublicCatalogProductPropertiesInstanceLocalSSDStorage(
    data: Any,
) -> PublicCatalogProductPropertiesInstanceLocalSSDStorage:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesInstanceLocalSSDStorage' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesInstanceLocalSSDStorage(**args)


def unmarshal_PublicCatalogProductPropertiesKeyManager(
    data: Any,
) -> PublicCatalogProductPropertiesKeyManager:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesKeyManager' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesKeyManager(**args)


def unmarshal_PublicCatalogProductPropertiesKubernetes(
    data: Any,
) -> PublicCatalogProductPropertiesKubernetes:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesKubernetes' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("kapsule_control_plane", None)
    if field is not None:
        args["kapsule_control_plane"] = (
            unmarshal_PublicCatalogProductPropertiesKubernetesKapsuleControlPlaneType(
                field
            )
        )
    else:
        args["kapsule_control_plane"] = None

    field = data.get("kosmos_control_plane", None)
    if field is not None:
        args["kosmos_control_plane"] = (
            unmarshal_PublicCatalogProductPropertiesKubernetesKosmosControlPlaneType(
                field
            )
        )
    else:
        args["kosmos_control_plane"] = None

    field = data.get("kosmos_node", None)
    if field is not None:
        args["kosmos_node"] = (
            unmarshal_PublicCatalogProductPropertiesKubernetesKosmosNodeType(field)
        )
    else:
        args["kosmos_node"] = None

    return PublicCatalogProductPropertiesKubernetes(**args)


def unmarshal_PublicCatalogProductPropertiesLoadBalancer(
    data: Any,
) -> PublicCatalogProductPropertiesLoadBalancer:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesLoadBalancer' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("node", None)
    if field is not None:
        args["node"] = unmarshal_PublicCatalogProductPropertiesLoadBalancerNodeType(
            field
        )
    else:
        args["node"] = None

    field = data.get("ipv4", None)
    if field is not None:
        args["ipv4"] = unmarshal_PublicCatalogProductPropertiesLoadBalancerIPV4Type(
            field
        )
    else:
        args["ipv4"] = None

    return PublicCatalogProductPropertiesLoadBalancer(**args)


def unmarshal_PublicCatalogProductPropertiesManagedInference(
    data: Any,
) -> PublicCatalogProductPropertiesManagedInference:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesManagedInference' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("instance_gpu_name", None)
    if field is not None:
        args["instance_gpu_name"] = field
    else:
        args["instance_gpu_name"] = None

    field = data.get("deployment", None)
    if field is not None:
        args["deployment"] = (
            unmarshal_PublicCatalogProductPropertiesManagedInferenceManagedInferenceDeployment(
                field
            )
        )
    else:
        args["deployment"] = None

    field = data.get("custom_model_storage", None)
    if field is not None:
        args["custom_model_storage"] = (
            unmarshal_PublicCatalogProductPropertiesManagedInferenceManagedInferenceCustomModelStorage(
                field
            )
        )
    else:
        args["custom_model_storage"] = None

    return PublicCatalogProductPropertiesManagedInference(**args)


def unmarshal_PublicCatalogProductPropertiesManagedMongoDB(
    data: Any,
) -> PublicCatalogProductPropertiesManagedMongoDB:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesManagedMongoDB' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("management", None)
    if field is not None:
        args["management"] = (
            unmarshal_PublicCatalogProductPropertiesManagedMongoDBManagementType(field)
        )
    else:
        args["management"] = None

    field = data.get("node", None)
    if field is not None:
        args["node"] = unmarshal_PublicCatalogProductPropertiesManagedMongoDBNodeType(
            field
        )
    else:
        args["node"] = None

    field = data.get("storage", None)
    if field is not None:
        args["storage"] = (
            unmarshal_PublicCatalogProductPropertiesManagedMongoDBStorageType(field)
        )
    else:
        args["storage"] = None

    return PublicCatalogProductPropertiesManagedMongoDB(**args)


def unmarshal_PublicCatalogProductPropertiesManagedRedisDatabase(
    data: Any,
) -> PublicCatalogProductPropertiesManagedRedisDatabase:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesManagedRedisDatabase' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesManagedRedisDatabase(**args)


def unmarshal_PublicCatalogProductPropertiesManagedRelationalDatabase(
    data: Any,
) -> PublicCatalogProductPropertiesManagedRelationalDatabase:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesManagedRelationalDatabase' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("management", None)
    if field is not None:
        args["management"] = (
            unmarshal_PublicCatalogProductPropertiesManagedRelationalDatabaseManagementType(
                field
            )
        )
    else:
        args["management"] = None

    field = data.get("node", None)
    if field is not None:
        args["node"] = (
            unmarshal_PublicCatalogProductPropertiesManagedRelationalDatabaseNodeType(
                field
            )
        )
    else:
        args["node"] = None

    field = data.get("storage", None)
    if field is not None:
        args["storage"] = (
            unmarshal_PublicCatalogProductPropertiesManagedRelationalDatabaseStorageType(
                field
            )
        )
    else:
        args["storage"] = None

    field = data.get("multi_az", None)
    if field is not None:
        args["multi_az"] = (
            unmarshal_PublicCatalogProductPropertiesManagedRelationalDatabaseMultiAzType(
                field
            )
        )
    else:
        args["multi_az"] = None

    return PublicCatalogProductPropertiesManagedRelationalDatabase(**args)


def unmarshal_PublicCatalogProductPropertiesObjectStorage(
    data: Any,
) -> PublicCatalogProductPropertiesObjectStorage:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesObjectStorage' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("class", None)
    if field is not None:
        args["class_"] = unmarshal_PublicCatalogProductPropertiesObjectStorageClassType(
            field
        )
    else:
        args["class_"] = None

    field = data.get("restore", None)
    if field is not None:
        args["restore"] = (
            unmarshal_PublicCatalogProductPropertiesObjectStorageRestoreType(field)
        )
    else:
        args["restore"] = None

    field = data.get("internet_traffic", None)
    if field is not None:
        args["internet_traffic"] = (
            unmarshal_PublicCatalogProductPropertiesObjectStorageInternetTrafficType(
                field
            )
        )
    else:
        args["internet_traffic"] = None

    field = data.get("region_traffic", None)
    if field is not None:
        args["region_traffic"] = (
            unmarshal_PublicCatalogProductPropertiesObjectStorageRegionTrafficType(
                field
            )
        )
    else:
        args["region_traffic"] = None

    return PublicCatalogProductPropertiesObjectStorage(**args)


def unmarshal_PublicCatalogProductPropertiesOpenSearch(
    data: Any,
) -> PublicCatalogProductPropertiesOpenSearch:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesOpenSearch' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesOpenSearch(**args)


def unmarshal_PublicCatalogProductPropertiesSecretManager(
    data: Any,
) -> PublicCatalogProductPropertiesSecretManager:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesSecretManager' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesSecretManager(**args)


def unmarshal_PublicCatalogProductPropertiesServerlessContainers(
    data: Any,
) -> PublicCatalogProductPropertiesServerlessContainers:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesServerlessContainers' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("memory", None)
    if field is not None:
        args["memory"] = (
            unmarshal_PublicCatalogProductPropertiesServerlessContainersMemoryType(
                field
            )
        )
    else:
        args["memory"] = None

    field = data.get("cpu", None)
    if field is not None:
        args["cpu"] = (
            unmarshal_PublicCatalogProductPropertiesServerlessContainersCPUType(field)
        )
    else:
        args["cpu"] = None

    return PublicCatalogProductPropertiesServerlessContainers(**args)


def unmarshal_PublicCatalogProductPropertiesServerlessFunctions(
    data: Any,
) -> PublicCatalogProductPropertiesServerlessFunctions:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesServerlessFunctions' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("resources", None)
    if field is not None:
        args["resources"] = (
            [
                unmarshal_PublicCatalogProductPropertiesServerlessFunctionsRuntimeResource(
                    v
                )
                for v in field
            ]
            if field is not None
            else None
        )
    else:
        args["resources"] = []

    field = data.get("consumption", None)
    if field is not None:
        args["consumption"] = (
            unmarshal_PublicCatalogProductPropertiesServerlessFunctionsConsumptionType(
                field
            )
        )
    else:
        args["consumption"] = None

    field = data.get("request", None)
    if field is not None:
        args["request"] = (
            unmarshal_PublicCatalogProductPropertiesServerlessFunctionsRequestType(
                field
            )
        )
    else:
        args["request"] = None

    field = data.get("provision", None)
    if field is not None:
        args["provision"] = (
            unmarshal_PublicCatalogProductPropertiesServerlessFunctionsProvisionType(
                field
            )
        )
    else:
        args["provision"] = None

    field = data.get("free_tier", None)
    if field is not None:
        args["free_tier"] = (
            unmarshal_PublicCatalogProductPropertiesServerlessFunctionsFreeTierType(
                field
            )
        )
    else:
        args["free_tier"] = None

    return PublicCatalogProductPropertiesServerlessFunctions(**args)


def unmarshal_PublicCatalogProductPropertiesServerlessJobs(
    data: Any,
) -> PublicCatalogProductPropertiesServerlessJobs:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesServerlessJobs' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("memory", None)
    if field is not None:
        args["memory"] = (
            unmarshal_PublicCatalogProductPropertiesServerlessJobsMemoryType(field)
        )
    else:
        args["memory"] = None

    field = data.get("cpu", None)
    if field is not None:
        args["cpu"] = unmarshal_PublicCatalogProductPropertiesServerlessJobsCPUType(
            field
        )
    else:
        args["cpu"] = None

    return PublicCatalogProductPropertiesServerlessJobs(**args)


def unmarshal_PublicCatalogProductPropertiesServerlessSqlDatabase(
    data: Any,
) -> PublicCatalogProductPropertiesServerlessSqlDatabase:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesServerlessSqlDatabase' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesServerlessSqlDatabase(**args)


def unmarshal_PublicCatalogProductPropertiesSupportPlan(
    data: Any,
) -> PublicCatalogProductPropertiesSupportPlan:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPropertiesSupportPlan' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    return PublicCatalogProductPropertiesSupportPlan(**args)


def unmarshal_PublicCatalogProductEnvironmentalImpactEstimation(
    data: Any,
) -> PublicCatalogProductEnvironmentalImpactEstimation:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductEnvironmentalImpactEstimation' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("kg_co2_equivalent", None)
    if field is not None:
        args["kg_co2_equivalent"] = field
    else:
        args["kg_co2_equivalent"] = None

    field = data.get("m3_water_usage", None)
    if field is not None:
        args["m3_water_usage"] = field
    else:
        args["m3_water_usage"] = None

    return PublicCatalogProductEnvironmentalImpactEstimation(**args)


def unmarshal_PublicCatalogProductLocality(data: Any) -> PublicCatalogProductLocality:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductLocality' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("global", None)
    if field is not None:
        args["global_"] = field
    else:
        args["global_"] = False

    field = data.get("region", None)
    if field is not None:
        args["region"] = field
    else:
        args["region"] = None

    field = data.get("zone", None)
    if field is not None:
        args["zone"] = field
    else:
        args["zone"] = None

    field = data.get("datacenter", None)
    if field is not None:
        args["datacenter"] = field
    else:
        args["datacenter"] = None

    return PublicCatalogProductLocality(**args)


def unmarshal_PublicCatalogProductPrice(data: Any) -> PublicCatalogProductPrice:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductPrice' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("retail_price", None)
    if field is not None:
        args["retail_price"] = unmarshal_Money(field)
    else:
        args["retail_price"] = None

    return PublicCatalogProductPrice(**args)


def unmarshal_PublicCatalogProductProperties(
    data: Any,
) -> PublicCatalogProductProperties:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductProperties' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("hardware", None)
    if field is not None:
        args["hardware"] = unmarshal_PublicCatalogProductPropertiesHardware(field)
    else:
        args["hardware"] = None

    field = data.get("dedibox", None)
    if field is not None:
        args["dedibox"] = unmarshal_PublicCatalogProductPropertiesDedibox(field)
    else:
        args["dedibox"] = None

    field = data.get("elastic_metal", None)
    if field is not None:
        args["elastic_metal"] = unmarshal_PublicCatalogProductPropertiesElasticMetal(
            field
        )
    else:
        args["elastic_metal"] = None

    field = data.get("apple_silicon", None)
    if field is not None:
        args["apple_silicon"] = unmarshal_PublicCatalogProductPropertiesAppleSilicon(
            field
        )
    else:
        args["apple_silicon"] = None

    field = data.get("instance", None)
    if field is not None:
        args["instance"] = unmarshal_PublicCatalogProductPropertiesInstance(field)
    else:
        args["instance"] = None

    field = data.get("block_storage", None)
    if field is not None:
        args["block_storage"] = unmarshal_PublicCatalogProductPropertiesBlockStorage(
            field
        )
    else:
        args["block_storage"] = None

    field = data.get("object_storage", None)
    if field is not None:
        args["object_storage"] = unmarshal_PublicCatalogProductPropertiesObjectStorage(
            field
        )
    else:
        args["object_storage"] = None

    field = data.get("managed_inference", None)
    if field is not None:
        args["managed_inference"] = (
            unmarshal_PublicCatalogProductPropertiesManagedInference(field)
        )
    else:
        args["managed_inference"] = None

    field = data.get("generative_apis", None)
    if field is not None:
        args["generative_apis"] = (
            unmarshal_PublicCatalogProductPropertiesGenerativeApis(field)
        )
    else:
        args["generative_apis"] = None

    field = data.get("load_balancer", None)
    if field is not None:
        args["load_balancer"] = unmarshal_PublicCatalogProductPropertiesLoadBalancer(
            field
        )
    else:
        args["load_balancer"] = None

    field = data.get("secret_manager", None)
    if field is not None:
        args["secret_manager"] = unmarshal_PublicCatalogProductPropertiesSecretManager(
            field
        )
    else:
        args["secret_manager"] = None

    field = data.get("managed_redis_database", None)
    if field is not None:
        args["managed_redis_database"] = (
            unmarshal_PublicCatalogProductPropertiesManagedRedisDatabase(field)
        )
    else:
        args["managed_redis_database"] = None

    field = data.get("key_manager", None)
    if field is not None:
        args["key_manager"] = unmarshal_PublicCatalogProductPropertiesKeyManager(field)
    else:
        args["key_manager"] = None

    field = data.get("kubernetes", None)
    if field is not None:
        args["kubernetes"] = unmarshal_PublicCatalogProductPropertiesKubernetes(field)
    else:
        args["kubernetes"] = None

    field = data.get("managed_relational_database", None)
    if field is not None:
        args["managed_relational_database"] = (
            unmarshal_PublicCatalogProductPropertiesManagedRelationalDatabase(field)
        )
    else:
        args["managed_relational_database"] = None

    field = data.get("serverless_functions", None)
    if field is not None:
        args["serverless_functions"] = (
            unmarshal_PublicCatalogProductPropertiesServerlessFunctions(field)
        )
    else:
        args["serverless_functions"] = None

    field = data.get("serverless_containers", None)
    if field is not None:
        args["serverless_containers"] = (
            unmarshal_PublicCatalogProductPropertiesServerlessContainers(field)
        )
    else:
        args["serverless_containers"] = None

    field = data.get("managed_mongodb", None)
    if field is not None:
        args["managed_mongodb"] = (
            unmarshal_PublicCatalogProductPropertiesManagedMongoDB(field)
        )
    else:
        args["managed_mongodb"] = None

    field = data.get("serverless_jobs", None)
    if field is not None:
        args["serverless_jobs"] = (
            unmarshal_PublicCatalogProductPropertiesServerlessJobs(field)
        )
    else:
        args["serverless_jobs"] = None

    field = data.get("serverless_sql_database", None)
    if field is not None:
        args["serverless_sql_database"] = (
            unmarshal_PublicCatalogProductPropertiesServerlessSqlDatabase(field)
        )
    else:
        args["serverless_sql_database"] = None

    field = data.get("apache_kafka", None)
    if field is not None:
        args["apache_kafka"] = unmarshal_PublicCatalogProductPropertiesApacheKafka(
            field
        )
    else:
        args["apache_kafka"] = None

    field = data.get("open_search", None)
    if field is not None:
        args["open_search"] = unmarshal_PublicCatalogProductPropertiesOpenSearch(field)
    else:
        args["open_search"] = None

    field = data.get("instance_local_ssd_snapshot", None)
    if field is not None:
        args["instance_local_ssd_snapshot"] = (
            unmarshal_PublicCatalogProductPropertiesInstanceLocalSSDSnapshot(field)
        )
    else:
        args["instance_local_ssd_snapshot"] = None

    field = data.get("instance_local_ssd_storage", None)
    if field is not None:
        args["instance_local_ssd_storage"] = (
            unmarshal_PublicCatalogProductPropertiesInstanceLocalSSDStorage(field)
        )
    else:
        args["instance_local_ssd_storage"] = None

    field = data.get("file_storage", None)
    if field is not None:
        args["file_storage"] = unmarshal_PublicCatalogProductPropertiesFileStorage(
            field
        )
    else:
        args["file_storage"] = None

    field = data.get("cockpit", None)
    if field is not None:
        args["cockpit"] = unmarshal_PublicCatalogProductPropertiesCockpit(field)
    else:
        args["cockpit"] = None

    field = data.get("support_plan", None)
    if field is not None:
        args["support_plan"] = unmarshal_PublicCatalogProductPropertiesSupportPlan(
            field
        )
    else:
        args["support_plan"] = None

    return PublicCatalogProductProperties(**args)


def unmarshal_PublicCatalogProductUnitOfMeasure(
    data: Any,
) -> PublicCatalogProductUnitOfMeasure:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProductUnitOfMeasure' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("unit", None)
    if field is not None:
        args["unit"] = field
    else:
        args["unit"] = None

    field = data.get("size", None)
    if field is not None:
        args["size"] = field
    else:
        args["size"] = None

    return PublicCatalogProductUnitOfMeasure(**args)


def unmarshal_PublicCatalogProduct(data: Any) -> PublicCatalogProduct:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'PublicCatalogProduct' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("sku", None)
    if field is not None:
        args["sku"] = field
    else:
        args["sku"] = None

    field = data.get("service_category", None)
    if field is not None:
        args["service_category"] = field
    else:
        args["service_category"] = None

    field = data.get("product_category", None)
    if field is not None:
        args["product_category"] = field
    else:
        args["product_category"] = None

    field = data.get("product", None)
    if field is not None:
        args["product"] = field
    else:
        args["product"] = None

    field = data.get("variant", None)
    if field is not None:
        args["variant"] = field
    else:
        args["variant"] = None

    field = data.get("description", None)
    if field is not None:
        args["description"] = field
    else:
        args["description"] = None

    field = data.get("locality", None)
    if field is not None:
        args["locality"] = unmarshal_PublicCatalogProductLocality(field)
    else:
        args["locality"] = None

    field = data.get("price", None)
    if field is not None:
        args["price"] = unmarshal_PublicCatalogProductPrice(field)
    else:
        args["price"] = None

    field = data.get("status", None)
    if field is not None:
        args["status"] = field
    else:
        args["status"] = PublicCatalogProductStatus.UNKNOWN_STATUS

    field = data.get("badges", None)
    if field is not None:
        args["badges"] = (
            [PublicCatalogProductProductBadge(v) for v in field]
            if field is not None
            else None
        )
    else:
        args["badges"] = []

    field = data.get("properties", None)
    if field is not None:
        args["properties"] = unmarshal_PublicCatalogProductProperties(field)
    else:
        args["properties"] = None

    field = data.get("environmental_impact_estimation", None)
    if field is not None:
        args["environmental_impact_estimation"] = (
            unmarshal_PublicCatalogProductEnvironmentalImpactEstimation(field)
        )
    else:
        args["environmental_impact_estimation"] = None

    field = data.get("unit_of_measure", None)
    if field is not None:
        args["unit_of_measure"] = unmarshal_PublicCatalogProductUnitOfMeasure(field)
    else:
        args["unit_of_measure"] = None

    field = data.get("end_of_life_at", None)
    if field is not None:
        args["end_of_life_at"] = (
            parser.isoparse(field) if isinstance(field, str) else field
        )
    else:
        args["end_of_life_at"] = None

    field = data.get("end_of_growth_at", None)
    if field is not None:
        args["end_of_growth_at"] = (
            parser.isoparse(field) if isinstance(field, str) else field
        )
    else:
        args["end_of_growth_at"] = None

    field = data.get("end_of_sale_at", None)
    if field is not None:
        args["end_of_sale_at"] = (
            parser.isoparse(field) if isinstance(field, str) else field
        )
    else:
        args["end_of_sale_at"] = None

    return PublicCatalogProduct(**args)


def unmarshal_ListPublicCatalogProductsResponse(
    data: Any,
) -> ListPublicCatalogProductsResponse:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'ListPublicCatalogProductsResponse' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("products", None)
    if field is not None:
        args["products"] = (
            [unmarshal_PublicCatalogProduct(v) for v in field]
            if field is not None
            else None
        )
    else:
        args["products"] = []

    field = data.get("total_count", None)
    if field is not None:
        args["total_count"] = field
    else:
        args["total_count"] = 0

    return ListPublicCatalogProductsResponse(**args)
