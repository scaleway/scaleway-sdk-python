# This file was automatically generated. DO NOT EDIT.
# If you have any remark or suggestion do not hesitate to open an issue.

from typing import Optional

from scaleway_core.api import API
from scaleway_core.bridge import (
    Region as ScwRegion,
)
from scaleway_core.utils import (
    random_name,
    validate_path_param,
    fetch_all_pages_async,
)
from .types import (
    JobRunReason,
    JobRunState,
    ListJobDefinitionsRequestOrderBy,
    ListJobRunsRequestOrderBy,
    ListTriggersRequestOrderBy,
    CreateJobDefinitionRequest,
    CreateJobDefinitionRequestCronScheduleConfig,
    CreateSecretsRequest,
    CreateSecretsRequestSecretConfig,
    CreateSecretsResponse,
    CreateTriggerRequest,
    CreateTriggerRequestCronConfig,
    JobDefinition,
    JobLimits,
    JobRun,
    ListJobDefinitionsResponse,
    ListJobResourcesResponse,
    ListJobRunsResponse,
    ListSecretsResponse,
    ListTriggersResponse,
    RetryPolicy,
    Secret,
    StartJobDefinitionRequest,
    StartJobDefinitionResponse,
    Trigger,
    UpdateJobDefinitionRequest,
    UpdateJobDefinitionRequestCronScheduleConfig,
    UpdateJobDefinitionRequestUpdateRetryPolicy,
    UpdateSecretRequest,
    UpdateTriggerRequest,
    UpdateTriggerRequestCronConfig,
)
from .marshalling import (
    unmarshal_Secret,
    unmarshal_JobDefinition,
    unmarshal_JobRun,
    unmarshal_Trigger,
    unmarshal_CreateSecretsResponse,
    unmarshal_JobLimits,
    unmarshal_ListJobDefinitionsResponse,
    unmarshal_ListJobResourcesResponse,
    unmarshal_ListJobRunsResponse,
    unmarshal_ListSecretsResponse,
    unmarshal_ListTriggersResponse,
    unmarshal_StartJobDefinitionResponse,
    marshal_CreateJobDefinitionRequest,
    marshal_CreateSecretsRequest,
    marshal_CreateTriggerRequest,
    marshal_StartJobDefinitionRequest,
    marshal_UpdateJobDefinitionRequest,
    marshal_UpdateSecretRequest,
    marshal_UpdateTriggerRequest,
)


class JobsV1Alpha2API(API):
    """
    This API allows you to manage your Serverless Jobs.
    """

    async def create_job_definition(
        self,
        *,
        region: Optional[ScwRegion] = None,
        cpu_limit: int,
        memory_limit: int,
        local_storage_capacity: int,
        image_uri: str,
        name: Optional[str] = None,
        command: Optional[str] = None,
        startup_command: Optional[list[str]] = None,
        description: str,
        args: Optional[list[str]] = None,
        project_id: Optional[str] = None,
        environment_variables: Optional[dict[str, str]] = None,
        job_timeout: Optional[str] = None,
        cron_schedule: Optional[CreateJobDefinitionRequestCronScheduleConfig] = None,
        retry_policy: Optional[RetryPolicy] = None,
        private_network_id: Optional[str] = None,
    ) -> JobDefinition:
        """
        Create a new job definition in a specified Project.
        :param region: Region to target. If none is passed will use default region from the config.
        :param cpu_limit: CPU limit of the job (in mvCPU).
        :param memory_limit: Memory limit of the job (in MiB).
        :param local_storage_capacity: Local storage capacity of the job (in MiB).
        :param image_uri: Image to use for the job.
        :param name: Name of the job definition.
        :param command: Deprecated: please use startup_command instead.
        :param startup_command: The main executable or entrypoint script to run.
        If both command and startup_command are provided, only startup_command will be used.
        :param description: Description of the job.
        :param args: Passed to the startup command at runtime.
        Environment variables and secrets can be included, and will be expanded before the arguments are used.
        :param project_id: UUID of the Scaleway Project containing the job.
        :param environment_variables: Environment variables of the job.
        :param job_timeout: Timeout of the job in seconds.
        :param cron_schedule: Configure a cron for the job.
        :param retry_policy: Retry policy upon a job failure.
        :param private_network_id: The Private Network must belong to the same Project and region as the job.
        :return: :class:`JobDefinition <JobDefinition>`

        Usage:
        ::

            result = await api.create_job_definition(
                cpu_limit=1,
                memory_limit=1,
                local_storage_capacity=1,
                image_uri="example",
                description="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "POST",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/job-definitions",
            body=marshal_CreateJobDefinitionRequest(
                CreateJobDefinitionRequest(
                    region=region,
                    cpu_limit=cpu_limit,
                    memory_limit=memory_limit,
                    local_storage_capacity=local_storage_capacity,
                    image_uri=image_uri,
                    name=name or random_name(prefix="job"),
                    command=command,
                    startup_command=startup_command,
                    description=description,
                    args=args,
                    project_id=project_id,
                    environment_variables=environment_variables,
                    job_timeout=job_timeout,
                    cron_schedule=cron_schedule,
                    retry_policy=retry_policy,
                    private_network_id=private_network_id,
                ),
                self.client,
            ),
        )

        self._throw_on_error(res)
        return unmarshal_JobDefinition(res.json())

    async def get_job_definition(
        self,
        *,
        job_definition_id: str,
        region: Optional[ScwRegion] = None,
    ) -> JobDefinition:
        """
        Get a job definition by its unique identifier.
        :param job_definition_id: UUID of the job definition to get.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`JobDefinition <JobDefinition>`

        Usage:
        ::

            result = await api.get_job_definition(
                job_definition_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_job_definition_id = validate_path_param(
            "job_definition_id", job_definition_id
        )

        res = self._request(
            "GET",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/job-definitions/{param_job_definition_id}",
        )

        self._throw_on_error(res)
        return unmarshal_JobDefinition(res.json())

    async def list_job_definitions(
        self,
        *,
        region: Optional[ScwRegion] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListJobDefinitionsRequestOrderBy] = None,
        project_id: Optional[str] = None,
        organization_id: Optional[str] = None,
    ) -> ListJobDefinitionsResponse:
        """
        List all your job definitions with filters.
        :param region: Region to target. If none is passed will use default region from the config.
        :param page:
        :param page_size:
        :param order_by:
        :param project_id:
        :param organization_id:
        :return: :class:`ListJobDefinitionsResponse <ListJobDefinitionsResponse>`

        Usage:
        ::

            result = await api.list_job_definitions()
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "GET",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/job-definitions",
            params={
                "order_by": order_by,
                "organization_id": organization_id
                or self.client.default_organization_id,
                "page": page,
                "page_size": page_size or self.client.default_page_size,
                "project_id": project_id or self.client.default_project_id,
            },
        )

        self._throw_on_error(res)
        return unmarshal_ListJobDefinitionsResponse(res.json())

    async def list_job_definitions_all(
        self,
        *,
        region: Optional[ScwRegion] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListJobDefinitionsRequestOrderBy] = None,
        project_id: Optional[str] = None,
        organization_id: Optional[str] = None,
    ) -> list[JobDefinition]:
        """
        List all your job definitions with filters.
        :param region: Region to target. If none is passed will use default region from the config.
        :param page:
        :param page_size:
        :param order_by:
        :param project_id:
        :param organization_id:
        :return: :class:`list[JobDefinition] <list[JobDefinition]>`

        Usage:
        ::

            result = await api.list_job_definitions_all()
        """

        return await fetch_all_pages_async(
            type=ListJobDefinitionsResponse,
            key="job_definitions",
            fetcher=self.list_job_definitions,
            args={
                "region": region,
                "page": page,
                "page_size": page_size,
                "order_by": order_by,
                "project_id": project_id,
                "organization_id": organization_id,
            },
        )

    async def update_job_definition(
        self,
        *,
        job_definition_id: str,
        region: Optional[ScwRegion] = None,
        name: Optional[str] = None,
        cpu_limit: Optional[int] = None,
        memory_limit: Optional[int] = None,
        local_storage_capacity: Optional[int] = None,
        image_uri: Optional[str] = None,
        command: Optional[str] = None,
        startup_command: Optional[list[str]] = None,
        args: Optional[list[str]] = None,
        environment_variables: Optional[dict[str, str]] = None,
        description: Optional[str] = None,
        job_timeout: Optional[str] = None,
        cron_schedule: Optional[UpdateJobDefinitionRequestCronScheduleConfig] = None,
        retry_policy: Optional[UpdateJobDefinitionRequestUpdateRetryPolicy] = None,
        private_network_id: Optional[str] = None,
    ) -> JobDefinition:
        """
        Update an existing job definition associated with the specified unique identifier.
        :param job_definition_id: UUID of the job definition to update.
        :param region: Region to target. If none is passed will use default region from the config.
        :param name: Name of the job definition.
        :param cpu_limit: CPU limit of the job (in mvCPU).
        :param memory_limit: Memory limit of the job (in MiB).
        :param local_storage_capacity: Local storage capacity of the job (in MiB).
        :param image_uri: Image to use for the job.
        :param command: Deprecated: please use startup_command instead.
        :param startup_command: The main executable or entrypoint script to run.
        If both command and startup_command are provided, only startup_command will be used.
        :param args: Passed to the startup command at runtime.
        Environment variables and secrets can be included, and will be expanded before the arguments are used.
        :param environment_variables: Environment variables of the job.
        :param description: Description of the job.
        :param job_timeout: Timeout of the job in seconds.
        :param cron_schedule: Configure a cron for the job.
        :param retry_policy: Retry policy upon a job failure.
        :param private_network_id: The Private Network must belong to the same Project and region as the job. Set to an empty string to disconnect the job.
        :return: :class:`JobDefinition <JobDefinition>`

        Usage:
        ::

            result = await api.update_job_definition(
                job_definition_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_job_definition_id = validate_path_param(
            "job_definition_id", job_definition_id
        )

        res = self._request(
            "PATCH",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/job-definitions/{param_job_definition_id}",
            body=marshal_UpdateJobDefinitionRequest(
                UpdateJobDefinitionRequest(
                    job_definition_id=job_definition_id,
                    region=region,
                    name=name,
                    cpu_limit=cpu_limit,
                    memory_limit=memory_limit,
                    local_storage_capacity=local_storage_capacity,
                    image_uri=image_uri,
                    command=command,
                    startup_command=startup_command,
                    args=args,
                    environment_variables=environment_variables,
                    description=description,
                    job_timeout=job_timeout,
                    cron_schedule=cron_schedule,
                    retry_policy=retry_policy,
                    private_network_id=private_network_id,
                ),
                self.client,
            ),
        )

        self._throw_on_error(res)
        return unmarshal_JobDefinition(res.json())

    async def delete_job_definition(
        self,
        *,
        job_definition_id: str,
        region: Optional[ScwRegion] = None,
    ) -> None:
        """
        Delete an existing job definition by its unique identifier.
        :param job_definition_id: UUID of the job definition to delete.
        :param region: Region to target. If none is passed will use default region from the config.

        Usage:
        ::

            result = await api.delete_job_definition(
                job_definition_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_job_definition_id = validate_path_param(
            "job_definition_id", job_definition_id
        )

        res = self._request(
            "DELETE",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/job-definitions/{param_job_definition_id}",
        )

        self._throw_on_error(res)

    async def start_job_definition(
        self,
        *,
        job_definition_id: str,
        region: Optional[ScwRegion] = None,
        command: Optional[str] = None,
        startup_command: Optional[list[str]] = None,
        args: Optional[list[str]] = None,
        environment_variables: Optional[dict[str, str]] = None,
        replicas: Optional[int] = None,
    ) -> StartJobDefinitionResponse:
        """
        Run an existing job definition using its unique identifier and create a new job run.
        :param job_definition_id: UUID of the job definition to start.
        :param region: Region to target. If none is passed will use default region from the config.
        :param command: If empty or not defined, the image's default command is used.
        Deprecated: please use startup_command instead.
        :param startup_command: Overrides the default defined in the job image.
        The main executable or entrypoint script to run.
        If both command and startup_command are provided, only startup_command will be used.
        :param args: Overrides the default arguments defined in the job image.
        Passed to the contextual startup command at runtime.
        Environment variables and secrets can be included, and will be expanded before the arguments are used.
        :param environment_variables: Contextual environment variables for this specific job run.
        :param replicas: Number of jobs to run.
        :return: :class:`StartJobDefinitionResponse <StartJobDefinitionResponse>`

        Usage:
        ::

            result = await api.start_job_definition(
                job_definition_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_job_definition_id = validate_path_param(
            "job_definition_id", job_definition_id
        )

        res = self._request(
            "POST",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/job-definitions/{param_job_definition_id}/start",
            body=marshal_StartJobDefinitionRequest(
                StartJobDefinitionRequest(
                    job_definition_id=job_definition_id,
                    region=region,
                    command=command,
                    startup_command=startup_command,
                    args=args,
                    environment_variables=environment_variables,
                    replicas=replicas,
                ),
                self.client,
            ),
        )

        self._throw_on_error(res)
        return unmarshal_StartJobDefinitionResponse(res.json())

    async def get_job_run(
        self,
        *,
        job_run_id: str,
        region: Optional[ScwRegion] = None,
    ) -> JobRun:
        """
        Get a job run by its unique identifier.
        :param job_run_id: UUID of the job run to get.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`JobRun <JobRun>`

        Usage:
        ::

            result = await api.get_job_run(
                job_run_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_job_run_id = validate_path_param("job_run_id", job_run_id)

        res = self._request(
            "GET",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/job-runs/{param_job_run_id}",
        )

        self._throw_on_error(res)
        return unmarshal_JobRun(res.json())

    async def list_job_runs(
        self,
        *,
        region: Optional[ScwRegion] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListJobRunsRequestOrderBy] = None,
        job_definition_id: Optional[str] = None,
        project_id: Optional[str] = None,
        organization_id: Optional[str] = None,
        state: Optional[JobRunState] = None,
        states: Optional[list[JobRunState]] = None,
        reasons: Optional[list[JobRunReason]] = None,
    ) -> ListJobRunsResponse:
        """
        List all job runs with filters.
        :param region: Region to target. If none is passed will use default region from the config.
        :param page:
        :param page_size:
        :param order_by:
        :param job_definition_id:
        :param project_id:
        :param organization_id:
        :param state:
        :param states:
        :param reasons:
        :return: :class:`ListJobRunsResponse <ListJobRunsResponse>`

        Usage:
        ::

            result = await api.list_job_runs()
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "GET",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/job-runs",
            params={
                "job_definition_id": job_definition_id,
                "order_by": order_by,
                "organization_id": organization_id
                or self.client.default_organization_id,
                "page": page,
                "page_size": page_size or self.client.default_page_size,
                "project_id": project_id or self.client.default_project_id,
                "reasons": reasons,
                "state": state,
                "states": states,
            },
        )

        self._throw_on_error(res)
        return unmarshal_ListJobRunsResponse(res.json())

    async def list_job_runs_all(
        self,
        *,
        region: Optional[ScwRegion] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListJobRunsRequestOrderBy] = None,
        job_definition_id: Optional[str] = None,
        project_id: Optional[str] = None,
        organization_id: Optional[str] = None,
        state: Optional[JobRunState] = None,
        states: Optional[list[JobRunState]] = None,
        reasons: Optional[list[JobRunReason]] = None,
    ) -> list[JobRun]:
        """
        List all job runs with filters.
        :param region: Region to target. If none is passed will use default region from the config.
        :param page:
        :param page_size:
        :param order_by:
        :param job_definition_id:
        :param project_id:
        :param organization_id:
        :param state:
        :param states:
        :param reasons:
        :return: :class:`list[JobRun] <list[JobRun]>`

        Usage:
        ::

            result = await api.list_job_runs_all()
        """

        return await fetch_all_pages_async(
            type=ListJobRunsResponse,
            key="job_runs",
            fetcher=self.list_job_runs,
            args={
                "region": region,
                "page": page,
                "page_size": page_size,
                "order_by": order_by,
                "job_definition_id": job_definition_id,
                "project_id": project_id,
                "organization_id": organization_id,
                "state": state,
                "states": states,
                "reasons": reasons,
            },
        )

    async def stop_job_run(
        self,
        *,
        job_run_id: str,
        region: Optional[ScwRegion] = None,
    ) -> JobRun:
        """
        Stop a job run using its unique identifier.
        :param job_run_id: UUID of the job run to stop.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`JobRun <JobRun>`

        Usage:
        ::

            result = await api.stop_job_run(
                job_run_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_job_run_id = validate_path_param("job_run_id", job_run_id)

        res = self._request(
            "POST",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/job-runs/{param_job_run_id}/stop",
            body={},
        )

        self._throw_on_error(res)
        return unmarshal_JobRun(res.json())

    async def create_secrets(
        self,
        *,
        job_definition_id: str,
        secrets: list[CreateSecretsRequestSecretConfig],
        region: Optional[ScwRegion] = None,
    ) -> CreateSecretsResponse:
        """
        Create a secret reference within a job definition.
        :param job_definition_id: UUID of the job definition.
        :param secrets: List of secrets to inject into the job.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`CreateSecretsResponse <CreateSecretsResponse>`

        Usage:
        ::

            result = await api.create_secrets(
                job_definition_id="example",
                secrets=[],
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "POST",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/secrets",
            body=marshal_CreateSecretsRequest(
                CreateSecretsRequest(
                    job_definition_id=job_definition_id,
                    secrets=secrets,
                    region=region,
                ),
                self.client,
            ),
        )

        self._throw_on_error(res)
        return unmarshal_CreateSecretsResponse(res.json())

    async def get_secret(
        self,
        *,
        secret_id: str,
        region: Optional[ScwRegion] = None,
    ) -> Secret:
        """
        Get a secret references within a job definition.
        :param secret_id: UUID of the secret reference within the job.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`Secret <Secret>`

        Usage:
        ::

            result = await api.get_secret(
                secret_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_secret_id = validate_path_param("secret_id", secret_id)

        res = self._request(
            "GET",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/secrets/{param_secret_id}",
        )

        self._throw_on_error(res)
        return unmarshal_Secret(res.json())

    async def list_secrets(
        self,
        *,
        job_definition_id: str,
        region: Optional[ScwRegion] = None,
    ) -> ListSecretsResponse:
        """
        List secrets references within a job definition.
        :param job_definition_id: UUID of the job definition.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`ListSecretsResponse <ListSecretsResponse>`

        Usage:
        ::

            result = await api.list_secrets(
                job_definition_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "GET",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/secrets",
            params={
                "job_definition_id": job_definition_id,
            },
        )

        self._throw_on_error(res)
        return unmarshal_ListSecretsResponse(res.json())

    async def update_secret(
        self,
        *,
        secret_id: str,
        region: Optional[ScwRegion] = None,
        secret_manager_version: Optional[str] = None,
        path: Optional[str] = None,
        env_var_name: Optional[str] = None,
    ) -> Secret:
        """
        Update a secret reference within a job definition.
        :param secret_id: UUID of the secret reference within the job.
        :param region: Region to target. If none is passed will use default region from the config.
        :param secret_manager_version: Version of the secret in Secret Manager.
        :param path: Path of the secret to mount inside the job (either `path` or `env_var_name` must be set).
        One-Of ('secret_config'): at most one of 'path', 'env_var_name' could be set.
        :param env_var_name: Environment variable name used to expose the secret inside the job (either `path` or `env_var_name` must be set).
        One-Of ('secret_config'): at most one of 'path', 'env_var_name' could be set.
        :return: :class:`Secret <Secret>`

        Usage:
        ::

            result = await api.update_secret(
                secret_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_secret_id = validate_path_param("secret_id", secret_id)

        res = self._request(
            "PATCH",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/secrets/{param_secret_id}",
            body=marshal_UpdateSecretRequest(
                UpdateSecretRequest(
                    secret_id=secret_id,
                    region=region,
                    secret_manager_version=secret_manager_version,
                    path=path,
                    env_var_name=env_var_name,
                ),
                self.client,
            ),
        )

        self._throw_on_error(res)
        return unmarshal_Secret(res.json())

    async def delete_secret(
        self,
        *,
        secret_id: str,
        region: Optional[ScwRegion] = None,
    ) -> None:
        """
        Delete a secret reference within a job definition.
        :param secret_id: UUID of the secret reference within the job.
        :param region: Region to target. If none is passed will use default region from the config.

        Usage:
        ::

            result = await api.delete_secret(
                secret_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_secret_id = validate_path_param("secret_id", secret_id)

        res = self._request(
            "DELETE",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/secrets/{param_secret_id}",
        )

        self._throw_on_error(res)

    async def create_trigger(
        self,
        *,
        job_definition_id: str,
        name: str,
        region: Optional[ScwRegion] = None,
        cron_config: Optional[CreateTriggerRequestCronConfig] = None,
    ) -> Trigger:
        """
        Create a trigger.
        :param job_definition_id: UUID of the job definition.
        :param name: Name of the trigger.
        :param region: Region to target. If none is passed will use default region from the config.
        :param cron_config: Configuration of the CRON trigger.
        One-Of ('config'): at most one of 'cron_config' could be set.
        :return: :class:`Trigger <Trigger>`

        Usage:
        ::

            result = await api.create_trigger(
                job_definition_id="example",
                name="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "POST",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/triggers",
            body=marshal_CreateTriggerRequest(
                CreateTriggerRequest(
                    job_definition_id=job_definition_id,
                    name=name,
                    region=region,
                    cron_config=cron_config,
                ),
                self.client,
            ),
        )

        self._throw_on_error(res)
        return unmarshal_Trigger(res.json())

    async def get_trigger(
        self,
        *,
        trigger_id: str,
        region: Optional[ScwRegion] = None,
    ) -> Trigger:
        """
        Get a trigger.
        :param trigger_id: UUID of the trigger.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`Trigger <Trigger>`

        Usage:
        ::

            result = await api.get_trigger(
                trigger_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_trigger_id = validate_path_param("trigger_id", trigger_id)

        res = self._request(
            "GET",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/triggers/{param_trigger_id}",
        )

        self._throw_on_error(res)
        return unmarshal_Trigger(res.json())

    async def list_triggers(
        self,
        *,
        job_definition_id: str,
        region: Optional[ScwRegion] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListTriggersRequestOrderBy] = None,
    ) -> ListTriggersResponse:
        """
        List triggers of a job definition.
        :param job_definition_id: UUID of the job definition.
        :param region: Region to target. If none is passed will use default region from the config.
        :param page: Page number from paginated list of triggers.
        :param page_size: Number of triggers per page.
        :param order_by: Sorting order of triggers.
        :return: :class:`ListTriggersResponse <ListTriggersResponse>`

        Usage:
        ::

            result = await api.list_triggers(
                job_definition_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "GET",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/triggers",
            params={
                "job_definition_id": job_definition_id,
                "order_by": order_by,
                "page": page,
                "page_size": page_size or self.client.default_page_size,
            },
        )

        self._throw_on_error(res)
        return unmarshal_ListTriggersResponse(res.json())

    async def list_triggers_all(
        self,
        *,
        job_definition_id: str,
        region: Optional[ScwRegion] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListTriggersRequestOrderBy] = None,
    ) -> list[Trigger]:
        """
        List triggers of a job definition.
        :param job_definition_id: UUID of the job definition.
        :param region: Region to target. If none is passed will use default region from the config.
        :param page: Page number from paginated list of triggers.
        :param page_size: Number of triggers per page.
        :param order_by: Sorting order of triggers.
        :return: :class:`list[Trigger] <list[Trigger]>`

        Usage:
        ::

            result = await api.list_triggers_all(
                job_definition_id="example",
            )
        """

        return await fetch_all_pages_async(
            type=ListTriggersResponse,
            key="triggers",
            fetcher=self.list_triggers,
            args={
                "job_definition_id": job_definition_id,
                "region": region,
                "page": page,
                "page_size": page_size,
                "order_by": order_by,
            },
        )

    async def update_trigger(
        self,
        *,
        trigger_id: str,
        region: Optional[ScwRegion] = None,
        name: Optional[str] = None,
        cron_config: Optional[UpdateTriggerRequestCronConfig] = None,
    ) -> Trigger:
        """
        Update a trigger.
        :param trigger_id: UUID of the trigger.
        :param region: Region to target. If none is passed will use default region from the config.
        :param name: Name of the trigger.
        :param cron_config: Configuration of the CRON trigger.
        One-Of ('config'): at most one of 'cron_config' could be set.
        :return: :class:`Trigger <Trigger>`

        Usage:
        ::

            result = await api.update_trigger(
                trigger_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_trigger_id = validate_path_param("trigger_id", trigger_id)

        res = self._request(
            "PATCH",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/triggers/{param_trigger_id}",
            body=marshal_UpdateTriggerRequest(
                UpdateTriggerRequest(
                    trigger_id=trigger_id,
                    region=region,
                    name=name,
                    cron_config=cron_config,
                ),
                self.client,
            ),
        )

        self._throw_on_error(res)
        return unmarshal_Trigger(res.json())

    async def delete_trigger(
        self,
        *,
        trigger_id: str,
        region: Optional[ScwRegion] = None,
    ) -> None:
        """
        Delete a trigger.
        :param trigger_id: UUID of the trigger.
        :param region: Region to target. If none is passed will use default region from the config.

        Usage:
        ::

            result = await api.delete_trigger(
                trigger_id="example",
            )
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )
        param_trigger_id = validate_path_param("trigger_id", trigger_id)

        res = self._request(
            "DELETE",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/triggers/{param_trigger_id}",
        )

        self._throw_on_error(res)

    async def list_job_resources(
        self,
        *,
        region: Optional[ScwRegion] = None,
    ) -> ListJobResourcesResponse:
        """
        List job resources for the console.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`ListJobResourcesResponse <ListJobResourcesResponse>`

        Usage:
        ::

            result = await api.list_job_resources()
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "GET",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/job-resources",
        )

        self._throw_on_error(res)
        return unmarshal_ListJobResourcesResponse(res.json())

    async def get_job_limits(
        self,
        *,
        region: Optional[ScwRegion] = None,
    ) -> JobLimits:
        """
        Get job limits for the console.
        :param region: Region to target. If none is passed will use default region from the config.
        :return: :class:`JobLimits <JobLimits>`

        Usage:
        ::

            result = await api.get_job_limits()
        """

        param_region = validate_path_param(
            "region", region or self.client.default_region
        )

        res = self._request(
            "GET",
            f"/serverless-jobs/v1alpha2/regions/{param_region}/job-limits",
        )

        self._throw_on_error(res)
        return unmarshal_JobLimits(res.json())
