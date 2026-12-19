import logging

from dify_plugin import ModelProvider
from dify_plugin.entities.model import ModelType
from dify_plugin.errors.model import CredentialsValidateFailedError

logger = logging.getLogger(__name__)


class BullmodelProvider(ModelProvider):
    """BullModel provider credential validator."""

    def validate_provider_credentials(self, credentials: dict) -> None:
        try:
            model_instance = self.get_model_instance(ModelType.LLM)
            model_instance.validate_credentials(
                model="gpt-5-nano", credentials=credentials
            )
        except CredentialsValidateFailedError:
            raise
        except Exception:
            logger.exception("BullModel credentials validation failed")
            raise
