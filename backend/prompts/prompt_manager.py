import os
import yaml
from typing import Dict, Any, List, Optional
from jinja2 import Template, Environment, FileSystemLoader
from pydantic import BaseModel, ValidationError
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PromptTemplate(BaseModel):
    name: str
    version: str
    description: str
    model: str = "gpt-4"
    temperature: float = 0.7
    system_prompt: str
    user_prompt_template: str
    required_variables: List[str]
    optional_variables: List[str] = []
    validation_rules: Dict[str, str] = {}


class PromptValidationError(Exception):
    pass


class PromptManager:
    def __init__(self, templates_dir: str = "prompts/templates"):
        self.templates_dir = templates_dir
        self.templates: Dict[str, PromptTemplate] = {}
        self.jinja_env = Environment(loader=FileSystemLoader(templates_dir))
        self.usage_stats: Dict[str, Dict[str, Any]] = {}
        self.load_templates()

    def load_templates(self) -> None:
        """Load all YAML template files from the templates directory."""
        try:
            for filename in os.listdir(self.templates_dir):
                if filename.endswith('.yaml') or filename.endswith('.yml'):
                    self.load_template(filename)
            logger.info(f"Loaded {len(self.templates)} prompt templates")
        except FileNotFoundError:
            logger.error(f"Templates directory not found: {self.templates_dir}")
            raise

    def load_template(self, filename: str) -> None:
        """Load a single template file."""
        try:
            filepath = os.path.join(self.templates_dir, filename)
            with open(filepath, 'r', encoding='utf-8') as file:
                template_data = yaml.safe_load(file)

            template = PromptTemplate(**template_data)
            self.templates[template.name] = template
            logger.debug(f"Loaded template: {template.name}")

        except Exception as e:
            logger.error(f"Error loading template {filename}: {e}")
            raise

    def get_template(self, template_name: str) -> Optional[PromptTemplate]:
        """Get a template by name."""
        return self.templates.get(template_name)

    def list_templates(self) -> List[str]:
        """List all available template names."""
        return list(self.templates.keys())

    def validate_variables(self, template_name: str, variables: Dict[str, Any]) -> None:
        """Validate variables against template requirements."""
        template = self.get_template(template_name)
        if not template:
            raise PromptValidationError(f"Template '{template_name}' not found")

        # Check required variables
        missing_vars = set(template.required_variables) - set(variables.keys())
        if missing_vars:
            raise PromptValidationError(f"Missing required variables: {missing_vars}")

        # Validate according to rules
        for var_name, var_value in variables.items():
            if var_name in template.validation_rules:
                self._validate_variable(var_name, var_value, template.validation_rules[var_name])

    def _validate_variable(self, var_name: str, value: Any, rule: str) -> None:
        """Validate a single variable against its rule."""
        if rule.startswith("min_length:"):
            min_length = int(rule.split(":")[1])
            if isinstance(value, str) and len(value) < min_length:
                raise PromptValidationError(f"Variable '{var_name}' too short (min: {min_length})")

        elif rule.startswith("enum:"):
            allowed_values = rule.split(":")[1].strip()[1:-1].split(", ")
            allowed_values = [v.strip() for v in allowed_values]
            if value not in allowed_values:
                raise PromptValidationError(f"Variable '{var_name}' must be one of: {allowed_values}")

    def render_prompt(self, template_name: str, variables: Dict[str, Any]) -> str:
        """Render a prompt with the given variables."""
        template = self.get_template(template_name)
        if not template:
            raise PromptValidationError(f"Template '{template_name}' not found")

        # Validate variables
        self.validate_variables(template_name, variables)

        # Render template
        try:
            jinja_template = Template(template.user_prompt_template)
            rendered_prompt = jinja_template.render(**variables)

            # Log usage
            self._log_usage(template_name, variables, rendered_prompt)

            return rendered_prompt

        except Exception as e:
            logger.error(f"Error rendering template '{template_name}': {e}")
            raise PromptValidationError(f"Template rendering failed: {e}")

    def get_system_prompt(self, template_name: str) -> str:
        """Get the system prompt for a template."""
        template = self.get_template(template_name)
        if not template:
            raise PromptValidationError(f"Template '{template_name}' not found")
        return template.system_prompt

    def _log_usage(self, template_name: str, variables: Dict[str, Any], rendered_prompt: str) -> None:
        """Log template usage for analytics."""
        if template_name not in self.usage_stats:
            self.usage_stats[template_name] = {
                'usage_count': 0,
                'total_tokens': 0,
                'avg_tokens': 0,
                'last_used': None
            }

        stats = self.usage_stats[template_name]
        stats['usage_count'] += 1

        # Rough token estimation (words * 1.3)
        estimated_tokens = len(rendered_prompt.split()) * 1.3
        stats['total_tokens'] += estimated_tokens
        stats['avg_tokens'] = stats['total_tokens'] / stats['usage_count']
        stats['last_used'] = datetime.utcnow().isoformat()

    def get_usage_stats(self, template_name: Optional[str] = None) -> Dict[str, Any]:
        """Get usage statistics for templates."""
        if template_name:
            return self.usage_stats.get(template_name, {})
        return self.usage_stats

    def reload_templates(self) -> None:
        """Reload all templates from disk."""
        self.templates.clear()
        self.load_templates()


# Global instance
prompt_manager = PromptManager()