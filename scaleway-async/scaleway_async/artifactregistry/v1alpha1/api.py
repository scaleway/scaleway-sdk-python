# This file was automatically generated. DO NOT EDIT.
# If you have any remark or suggestion do not hesitate to open an issue.

from typing import Awaitable, Optional, Union

from scaleway_core.api import API
from scaleway_core.bridge import (
    Region as ScwRegion,
)
from scaleway_core.utils import (
    OneOfPossibility,
    WaitForOptions,
    resolve_one_of,
    validate_path_param,
    fetch_all_pages_async,
    wait_for_resource_async,
)
from .types import (
    ListArtifactsRequestOrderBy,
    ListArtifactsRequestTagsFilter,
    ListNamespacesRequestOrderBy,
    ListRegistriesRequestOrderBy,
    ListRepositoriesRequestOrderBy,
    Artifact,
    CreateArtifactTagRequest,
    CreateNamespaceRequest,
    CreateRegistryRequest,
    ListArtifactsResponse,
    ListNamespacesResponse,
    ListRegistriesResponse,
    ListRepositoriesResponse,
    Namespace,
    Registry,
    Repository,
    UpdateNamespaceRequest,
    UpdateRegistryRequest,
)
from .content import (
    NAMESPACE_TRANSIENT_STATUSES,
    REGISTRY_TRANSIENT_STATUSES,
)
from .marshalling import (
    unmarshal_Artifact,
    unmarshal_Namespace,
    unmarshal_Registry,
    unmarshal_Repository,
    unmarshal_ListArtifactsResponse,
    unmarshal_ListNamespacesResponse,
    unmarshal_ListRegistriesResponse,
    unmarshal_ListRepositoriesResponse,
    marshal_CreateArtifactTagRequest,
    marshal_CreateNamespaceRequest,
    marshal_CreateRegistryRequest,
    marshal_UpdateNamespaceRequest,
    marshal_UpdateRegistryRequest,
)


class ArtifactregistryV1Alpha1API(API):
    """
    This API allows you to manage your OCI compliant resources, containers, helm charts...
    """

    async def list_registries(
        self,
        *,
        region: Optional[ScwRegion] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListRegistriesRequestOrderBy] = None,
        name: Optional[str] = None,
        project_id: Optional[str] = None,
        organization_id: Optional[str] = None,
    ) -> ListRegistriesResponse:
        """
        List registries.
        List all registries for an organization.
        :param region: Region to target. If none is passed will use default region from the config.
        :param page: Page number to return for registries, from the paginated results.
        :param page_size: Maximum number of registries per page.
        :param order_by: Sort order of returned registries, defaults to `created_at_asc`.
        :param name: Name on which to filter the returned registries (partial match).
        :param project_id: Project ID on which to filter on.
        One-Of ('scope'): at most one of 'project_id', 'organization_id' could be set.
        :param organization_id: Organization ID on which to filter on.
        One-Of ('scope'): at most one of 'project_id', 'organization_id' could be set.
        :return: :class:`ListRegistriesResponse <ListRegistriesResponse>`

        Usage:
        ::

            result = await api.list_registries()
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "GET",
            f"/artifact-registry/v1alpha1/regions/{param_region}/registries",
            params={
                "name": name,
                "order_by": order_by,
                "page": page,
                "page_size": page_size or self.client.default_page_size,
                **resolve_one_of(
                    [
                        OneOfPossibility("organization_id", organization_id),
                        OneOfPossibility("project_id", project_id),
                    ]
                ),
            },
        )

        self._throw_on_error(res)
        return unmarshal_ListRegistriesResponse(res.json())

    async def list_registries_all(
        self,
        *,
        region: Optional[ScwRegion] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListRegistriesRequestOrderBy] = None,
        name: Optional[str] = None,
        project_id: Optional[str] = None,
        organization_id: Optional[str] = None,
    ) -> list[Registry]:
        """
        List registries.
        List all registries for an organization.
        :param region: Region to target. If none is passed will use default region from the config.
        :param page: Page number to return for registries, from the paginated results.
        :param page_size: Maximum number of registries per page.
        :param order_by: Sort order of returned registries, defaults to `created_at_asc`.
        :param name: Name on which to filter the returned registries (partial match).
        :param project_id: Project ID on which to filter on.
        One-Of ('scope'): at most one of 'project_id', 'organization_id' could be set.
        :param organization_id: Organization ID on which to filter on.
        One-Of ('scope'): at most one of 'project_id', 'organization_id' could be set.
        :return: :class:`list[Registry] <list[Registry]>`

        Usage:
        ::

            result = await api.list_registries_all()
        """

        return await fetch_all_pages_async(
            type=ListRegistriesResponse,
            key="registries",
            fetcher=self.list_registries,
            args={
                "region": region,
                "page": page,
                "page_size": page_size,
                "order_by": order_by,
                "name": name,
                "project_id": project_id,
                "organization_id": organization_id,
            },
        )

    async def get_registry(
        self,
        *,
        registry_id: str,
        region: Optional[ScwRegion] = None,
    ) -> Registry:
        """
        Get a registry.
        Retrieve information about a given registry.
        :param registry_id: ID of the registry to get.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`Registry <Registry>`

        Usage:
        ::

            result = await api.get_registry(
                registry_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_registry_id = validate_path_param("registry_id", registry_id)

        res = self._request(
            "GET",
            f"/artifact-registry/v1alpha1/regions/{param_region}/registries/{param_registry_id}",
        )

        self._throw_on_error(res)
        return unmarshal_Registry(res.json())

    async def wait_for_registry(
        self,
        *,
        registry_id: str,
        region: Optional[ScwRegion] = None,
        options: Optional[
            WaitForOptions[Registry, Union[bool, Awaitable[bool]]]
        ] = None,
    ) -> Registry:
        """
        Get a registry.
        Retrieve information about a given registry.
        :param registry_id: ID of the registry to get.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`Registry <Registry>`

        Usage:
        ::

            result = await api.get_registry(
                registry_id="example",
            )
        """

        if not options:
            options = WaitForOptions()

        if not options.stop:
            options.stop = lambda res: res.status not in REGISTRY_TRANSIENT_STATUSES

        return await wait_for_resource_async(
            fetcher=self.get_registry,
            options=options,
            args={
                "registry_id": registry_id,
                "region": region,
            },
        )

    async def create_registry(
        self,
        *,
        name: str,
        region: Optional[ScwRegion] = None,
        description: Optional[str] = None,
        project_id: Optional[str] = None,
        default_kms_key_id: Optional[str] = None,
    ) -> Registry:
        """
        Create a registry.
        Create a new registry. You must specify the `name` and the `project_id`.
        :param name: Registry name.
        :param region: Region to target. If none is passed will use default region from the config.
        :param description: Registry description.
        :param project_id: Project ID on which the registry will be created.
        :param default_kms_key_id: The default KMS Key ID populated to namespaces.
        :return: :class:`Registry <Registry>`

        Usage:
        ::

            result = await api.create_registry(
                name="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "POST",
            f"/artifact-registry/v1alpha1/regions/{param_region}/registries",
            body=marshal_CreateRegistryRequest(
                CreateRegistryRequest(
                    name=name,
                    region=region,
                    description=description,
                    project_id=project_id,
                    default_kms_key_id=default_kms_key_id,
                ),
                self.client,
            ),
        )

        self._throw_on_error(res)
        return unmarshal_Registry(res.json())

    async def update_registry(
        self,
        *,
        registry_id: str,
        region: Optional[ScwRegion] = None,
        description: Optional[str] = None,
        default_kms_key_id: Optional[str] = None,
    ) -> Registry:
        """
        Update an existing registry.
        Update properties for a given registry.
        :param registry_id: ID of the registry to update.
        :param region: Region to target. If none is passed will use default region from the config.
        :param description: Registry description.
        :param default_kms_key_id: The default KMS Key ID populated to namespaces.
        :return: :class:`Registry <Registry>`

        Usage:
        ::

            result = await api.update_registry(
                registry_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_registry_id = validate_path_param("registry_id", registry_id)

        res = self._request(
            "PATCH",
            f"/artifact-registry/v1alpha1/regions/{param_region}/registries/{param_registry_id}",
            body=marshal_UpdateRegistryRequest(
                UpdateRegistryRequest(
                    registry_id=registry_id,
                    region=region,
                    description=description,
                    default_kms_key_id=default_kms_key_id,
                ),
                self.client,
            ),
        )

        self._throw_on_error(res)
        return unmarshal_Registry(res.json())

    async def delete_registry(
        self,
        *,
        registry_id: str,
        region: Optional[ScwRegion] = None,
    ) -> Registry:
        """
        Delete a registry.
        Delete a given registry and all the namespaces it contains.
        :param registry_id: ID of the registry to delete.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`Registry <Registry>`

        Usage:
        ::

            result = await api.delete_registry(
                registry_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_registry_id = validate_path_param("registry_id", registry_id)

        res = self._request(
            "DELETE",
            f"/artifact-registry/v1alpha1/regions/{param_region}/registries/{param_registry_id}",
        )

        self._throw_on_error(res)
        return unmarshal_Registry(res.json())

    async def list_namespaces(
        self,
        *,
        registry_id: str,
        region: Optional[ScwRegion] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListNamespacesRequestOrderBy] = None,
        name: Optional[str] = None,
    ) -> ListNamespacesResponse:
        """
        List namespaces.
        List all namespaces for a registry.
        :param registry_id: Registry ID the namespace belongs to.
        :param region: Region to target. If none is passed will use default region from the config.
        :param page: Page number to return for namespaces, from the paginated results.
        :param page_size: Maximum number of namespaces per page.
        :param order_by: Sort order of returned namespaces, defaults to `created_at_asc`.
        :param name: Name on which to filter the returned namespaces (partial match).
        :return: :class:`ListNamespacesResponse <ListNamespacesResponse>`

        Usage:
        ::

            result = await api.list_namespaces(
                registry_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "GET",
            f"/artifact-registry/v1alpha1/regions/{param_region}/namespaces",
            params={
                "name": name,
                "order_by": order_by,
                "page": page,
                "page_size": page_size or self.client.default_page_size,
                "registry_id": registry_id,
            },
        )

        self._throw_on_error(res)
        return unmarshal_ListNamespacesResponse(res.json())

    async def list_namespaces_all(
        self,
        *,
        registry_id: str,
        region: Optional[ScwRegion] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListNamespacesRequestOrderBy] = None,
        name: Optional[str] = None,
    ) -> list[Namespace]:
        """
        List namespaces.
        List all namespaces for a registry.
        :param registry_id: Registry ID the namespace belongs to.
        :param region: Region to target. If none is passed will use default region from the config.
        :param page: Page number to return for namespaces, from the paginated results.
        :param page_size: Maximum number of namespaces per page.
        :param order_by: Sort order of returned namespaces, defaults to `created_at_asc`.
        :param name: Name on which to filter the returned namespaces (partial match).
        :return: :class:`list[Namespace] <list[Namespace]>`

        Usage:
        ::

            result = await api.list_namespaces_all(
                registry_id="example",
            )
        """

        return await fetch_all_pages_async(
            type=ListNamespacesResponse,
            key="namespaces",
            fetcher=self.list_namespaces,
            args={
                "registry_id": registry_id,
                "region": region,
                "page": page,
                "page_size": page_size,
                "order_by": order_by,
                "name": name,
            },
        )

    async def get_namespace(
        self,
        *,
        namespace_id: str,
        region: Optional[ScwRegion] = None,
    ) -> Namespace:
        """
        Get a namespace.
        Retrieve information about a given namespace.
        :param namespace_id: ID of the namespace to get.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`Namespace <Namespace>`

        Usage:
        ::

            result = await api.get_namespace(
                namespace_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_namespace_id = validate_path_param("namespace_id", namespace_id)

        res = self._request(
            "GET",
            f"/artifact-registry/v1alpha1/regions/{param_region}/namespaces/{param_namespace_id}",
        )

        self._throw_on_error(res)
        return unmarshal_Namespace(res.json())

    async def wait_for_namespace(
        self,
        *,
        namespace_id: str,
        region: Optional[ScwRegion] = None,
        options: Optional[
            WaitForOptions[Namespace, Union[bool, Awaitable[bool]]]
        ] = None,
    ) -> Namespace:
        """
        Get a namespace.
        Retrieve information about a given namespace.
        :param namespace_id: ID of the namespace to get.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`Namespace <Namespace>`

        Usage:
        ::

            result = await api.get_namespace(
                namespace_id="example",
            )
        """

        if not options:
            options = WaitForOptions()

        if not options.stop:
            options.stop = lambda res: res.status not in NAMESPACE_TRANSIENT_STATUSES

        return await wait_for_resource_async(
            fetcher=self.get_namespace,
            options=options,
            args={
                "namespace_id": namespace_id,
                "region": region,
            },
        )

    async def create_namespace(
        self,
        *,
        name: str,
        registry_id: str,
        region: Optional[ScwRegion] = None,
        description: Optional[str] = None,
        kms_key_id: Optional[str] = None,
    ) -> Namespace:
        """
        Create a namespace.
        Create a new Artifact Registry namespace. You must specify the `name` and the `registry_id`.
        :param name: Namespace name.
        :param registry_id: Registry ID the namespace belongs to.
        :param region: Region to target. If none is passed will use default region from the config.
        :param description: Namespace description.
        :param kms_key_id: The KMS Key ID used to encrypt the data.
        :return: :class:`Namespace <Namespace>`

        Usage:
        ::

            result = await api.create_namespace(
                name="example",
                registry_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "POST",
            f"/artifact-registry/v1alpha1/regions/{param_region}/namespaces",
            body=marshal_CreateNamespaceRequest(
                CreateNamespaceRequest(
                    name=name,
                    registry_id=registry_id,
                    region=region,
                    description=description,
                    kms_key_id=kms_key_id,
                ),
                self.client,
            ),
        )

        self._throw_on_error(res)
        return unmarshal_Namespace(res.json())

    async def update_namespace(
        self,
        *,
        namespace_id: str,
        region: Optional[ScwRegion] = None,
        description: Optional[str] = None,
        kms_key_id: Optional[str] = None,
    ) -> Namespace:
        """
        Update an existing namespace.
        Update properties for a given namespace.
        :param namespace_id: ID of the namespace to update.
        :param region: Region to target. If none is passed will use default region from the config.
        :param description: Namespace description.
        :param kms_key_id: The KMS Key ID used to encrypt the data.
        :return: :class:`Namespace <Namespace>`

        Usage:
        ::

            result = await api.update_namespace(
                namespace_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_namespace_id = validate_path_param("namespace_id", namespace_id)

        res = self._request(
            "PATCH",
            f"/artifact-registry/v1alpha1/regions/{param_region}/namespaces/{param_namespace_id}",
            body=marshal_UpdateNamespaceRequest(
                UpdateNamespaceRequest(
                    namespace_id=namespace_id,
                    region=region,
                    description=description,
                    kms_key_id=kms_key_id,
                ),
                self.client,
            ),
        )

        self._throw_on_error(res)
        return unmarshal_Namespace(res.json())

    async def delete_namespace(
        self,
        *,
        namespace_id: str,
        region: Optional[ScwRegion] = None,
    ) -> Namespace:
        """
        Delete a namespace.
        Delete a given namespace and all the repositories it contains.
        :param namespace_id: ID of the namespace to delete.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`Namespace <Namespace>`

        Usage:
        ::

            result = await api.delete_namespace(
                namespace_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_namespace_id = validate_path_param("namespace_id", namespace_id)

        res = self._request(
            "DELETE",
            f"/artifact-registry/v1alpha1/regions/{param_region}/namespaces/{param_namespace_id}",
        )

        self._throw_on_error(res)
        return unmarshal_Namespace(res.json())

    async def list_repositories(
        self,
        *,
        namespace_id: str,
        region: Optional[ScwRegion] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListRepositoriesRequestOrderBy] = None,
        name: Optional[str] = None,
    ) -> ListRepositoriesResponse:
        """
        List Repositories.
        :param namespace_id: Namespace ID on which to filter the returned repositories.
        :param region: Region to target. If none is passed will use default region from the config.
        :param page: Page number to return for repositories, from the paginated results.
        :param page_size: Maximum number of repositories per page.
        :param order_by: Sort order of returned repositories, defaults to `created_at_asc`.
        :param name: Name on which to filter the returned repositories (partial match).
        :return: :class:`ListRepositoriesResponse <ListRepositoriesResponse>`

        Usage:
        ::

            result = await api.list_repositories(
                namespace_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "GET",
            f"/artifact-registry/v1alpha1/regions/{param_region}/repositories",
            params={
                "name": name,
                "namespace_id": namespace_id,
                "order_by": order_by,
                "page": page,
                "page_size": page_size or self.client.default_page_size,
            },
        )

        self._throw_on_error(res)
        return unmarshal_ListRepositoriesResponse(res.json())

    async def list_repositories_all(
        self,
        *,
        namespace_id: str,
        region: Optional[ScwRegion] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListRepositoriesRequestOrderBy] = None,
        name: Optional[str] = None,
    ) -> list[Repository]:
        """
        List Repositories.
        :param namespace_id: Namespace ID on which to filter the returned repositories.
        :param region: Region to target. If none is passed will use default region from the config.
        :param page: Page number to return for repositories, from the paginated results.
        :param page_size: Maximum number of repositories per page.
        :param order_by: Sort order of returned repositories, defaults to `created_at_asc`.
        :param name: Name on which to filter the returned repositories (partial match).
        :return: :class:`list[Repository] <list[Repository]>`

        Usage:
        ::

            result = await api.list_repositories_all(
                namespace_id="example",
            )
        """

        return await fetch_all_pages_async(
            type=ListRepositoriesResponse,
            key="repositories",
            fetcher=self.list_repositories,
            args={
                "namespace_id": namespace_id,
                "region": region,
                "page": page,
                "page_size": page_size,
                "order_by": order_by,
                "name": name,
            },
        )

    async def get_repository(
        self,
        *,
        repository_id: str,
        region: Optional[ScwRegion] = None,
    ) -> Repository:
        """
        Retrieve information about a given OCI repository.
        :param repository_id: ID of the repository to get.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`Repository <Repository>`

        Usage:
        ::

            result = await api.get_repository(
                repository_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_repository_id = validate_path_param("repository_id", repository_id)

        res = self._request(
            "GET",
            f"/artifact-registry/v1alpha1/regions/{param_region}/repositories/{param_repository_id}",
        )

        self._throw_on_error(res)
        return unmarshal_Repository(res.json())

    async def delete_repository(
        self,
        *,
        repository_id: str,
        region: Optional[ScwRegion] = None,
    ) -> Repository:
        """
        Delete a given repository and all its associated artifacts.
        :param repository_id: ID of the repository to delete.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`Repository <Repository>`

        Usage:
        ::

            result = await api.delete_repository(
                repository_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_repository_id = validate_path_param("repository_id", repository_id)

        res = self._request(
            "DELETE",
            f"/artifact-registry/v1alpha1/regions/{param_region}/repositories/{param_repository_id}",
        )

        self._throw_on_error(res)
        return unmarshal_Repository(res.json())

    async def list_artifacts(
        self,
        *,
        repository_id: str,
        region: Optional[ScwRegion] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListArtifactsRequestOrderBy] = None,
        tags_filter: Optional[ListArtifactsRequestTagsFilter] = None,
    ) -> ListArtifactsResponse:
        """
        List Artifacts.
        :param repository_id: Repository ID on which to filter the returned artifacts.
        :param region: Region to target. If none is passed will use default region from the config.
        :param page: Page number to return for artifacts, from the paginated results.
        :param page_size: Maximum number of artifacts per page.
        :param order_by: Sort order of returned artifacts, defaults to `created_at_asc`.
        :param tags_filter: Filter on artifacts that are tagged or untagged (sha256 addressed).
        :return: :class:`ListArtifactsResponse <ListArtifactsResponse>`

        Usage:
        ::

            result = await api.list_artifacts(
                repository_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "GET",
            f"/artifact-registry/v1alpha1/regions/{param_region}/artifacts",
            params={
                "order_by": order_by,
                "page": page,
                "page_size": page_size or self.client.default_page_size,
                "repository_id": repository_id,
                "tags_filter": tags_filter,
            },
        )

        self._throw_on_error(res)
        return unmarshal_ListArtifactsResponse(res.json())

    async def list_artifacts_all(
        self,
        *,
        repository_id: str,
        region: Optional[ScwRegion] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListArtifactsRequestOrderBy] = None,
        tags_filter: Optional[ListArtifactsRequestTagsFilter] = None,
    ) -> list[Artifact]:
        """
        List Artifacts.
        :param repository_id: Repository ID on which to filter the returned artifacts.
        :param region: Region to target. If none is passed will use default region from the config.
        :param page: Page number to return for artifacts, from the paginated results.
        :param page_size: Maximum number of artifacts per page.
        :param order_by: Sort order of returned artifacts, defaults to `created_at_asc`.
        :param tags_filter: Filter on artifacts that are tagged or untagged (sha256 addressed).
        :return: :class:`list[Artifact] <list[Artifact]>`

        Usage:
        ::

            result = await api.list_artifacts_all(
                repository_id="example",
            )
        """

        return await fetch_all_pages_async(
            type=ListArtifactsResponse,
            key="artifacts",
            fetcher=self.list_artifacts,
            args={
                "repository_id": repository_id,
                "region": region,
                "page": page,
                "page_size": page_size,
                "order_by": order_by,
                "tags_filter": tags_filter,
            },
        )

    async def get_artifact(
        self,
        *,
        artifact_id: str,
        region: Optional[ScwRegion] = None,
    ) -> Artifact:
        """
        Retrieve information about a given artifact.
        :param artifact_id: ID of the artifact to get.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`Artifact <Artifact>`

        Usage:
        ::

            result = await api.get_artifact(
                artifact_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_artifact_id = validate_path_param("artifact_id", artifact_id)

        res = self._request(
            "GET",
            f"/artifact-registry/v1alpha1/regions/{param_region}/artifacts/{param_artifact_id}",
        )

        self._throw_on_error(res)
        return unmarshal_Artifact(res.json())

    async def delete_artifacts(
        self,
        *,
        region: Optional[ScwRegion] = None,
        artifact_ids: Optional[list[str]] = None,
    ) -> None:
        """
        Delete one or many artifact(s), all its/their associated tags and all its/their associated blobs.
        :param region: Region to target. If none is passed will use default region from the config.
        :param artifact_ids:

        Usage:
        ::

            result = await api.delete_artifacts()
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "DELETE",
            f"/artifact-registry/v1alpha1/regions/{param_region}/artifacts",
            params={
                "artifact_ids": artifact_ids,
            },
        )

        self._throw_on_error(res)

    async def create_artifact_tag(
        self,
        *,
        name: str,
        artifact_id: str,
        region: Optional[ScwRegion] = None,
    ) -> Artifact:
        """
        Bind a given tag name to an artifact.
        :param name: Name of the tag.
        :param artifact_id: ID of the artifact to attach the tag to.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`Artifact <Artifact>`

        Usage:
        ::

            result = await api.create_artifact_tag(
                name="example",
                artifact_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_artifact_id = validate_path_param("artifact_id", artifact_id)

        res = self._request(
            "POST",
            f"/artifact-registry/v1alpha1/regions/{param_region}/artifacts/{param_artifact_id}/tags",
            body=marshal_CreateArtifactTagRequest(
                CreateArtifactTagRequest(
                    name=name,
                    artifact_id=artifact_id,
                    region=region,
                ),
                self.client,
            ),
        )

        self._throw_on_error(res)
        return unmarshal_Artifact(res.json())

    async def delete_artifact_tags(
        self,
        *,
        names: list[str],
        artifact_id: str,
        region: Optional[ScwRegion] = None,
    ) -> Artifact:
        """
        Remove one or many tag(s) from the artifact.
        The artifact is not deleted.
        :param names: Names of the tags to delete.
        :param artifact_id: ID of the artifact to detach the tag from.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`Artifact <Artifact>`

        Usage:
        ::

            result = await api.delete_artifact_tags(
                names=[],
                artifact_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_artifact_id = validate_path_param("artifact_id", artifact_id)

        res = self._request(
            "DELETE",
            f"/artifact-registry/v1alpha1/regions/{param_region}/artifacts/{param_artifact_id}/tags",
            params={
                "names": names,
            },
        )

        self._throw_on_error(res)
        return unmarshal_Artifact(res.json())
