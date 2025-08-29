"""
Configuration Manager for LogiTrack Linfox DataCore Insights
Handles loading and managing configuration from YAML files
"""

import os
import yaml
from typing import Dict, Any, Optional
from pathlib import Path

class ConfigManager:
    """Manages configuration loading and access for the application"""
    
    def __init__(self, config_dir: str = "config"):
        """
        Initialize ConfigManager
        
        Args:
            config_dir: Directory containing configuration files
        """
        self.config_dir = Path(config_dir)
        self._configs = {}
        self._load_all_configs()
    
    def _load_all_configs(self):
        """Load all configuration files from the config directory"""
        if not self.config_dir.exists():
            raise FileNotFoundError(f"Configuration directory not found: {self.config_dir}")
        
        config_files = list(self.config_dir.glob("*.yaml")) + list(self.config_dir.glob("*.yml"))
        
        for config_file in config_files:
            config_name = config_file.stem
            self._configs[config_name] = self._load_yaml_config(config_file)
    
    def _load_yaml_config(self, config_file: Path) -> Dict[str, Any]:
        """
        Load configuration from a YAML file
        
        Args:
            config_file: Path to the YAML configuration file
            
        Returns:
            Dictionary containing configuration data
        """
        try:
            with open(config_file, 'r', encoding='utf-8') as file:
                config = yaml.safe_load(file)
                return config or {}
        except yaml.YAMLError as e:
            raise ValueError(f"Error parsing YAML file {config_file}: {e}")
        except FileNotFoundError:
            raise FileNotFoundError(f"Configuration file not found: {config_file}")
    
    def get_config(self, config_name: str) -> Dict[str, Any]:
        """
        Get configuration by name
        
        Args:
            config_name: Name of the configuration (without .yaml extension)
            
        Returns:
            Configuration dictionary
        """
        if config_name not in self._configs:
            raise KeyError(f"Configuration '{config_name}' not found. Available: {list(self._configs.keys())}")
        
        return self._configs[config_name]
    
    def get_nested_config(self, config_name: str, *keys, default: Any = None) -> Any:
        """
        Get nested configuration value using dot notation
        
        Args:
            config_name: Name of the configuration
            *keys: Nested keys to traverse
            default: Default value if key not found
            
        Returns:
            Configuration value or default
        """
        config = self.get_config(config_name)
        
        for key in keys:
            if isinstance(config, dict) and key in config:
                config = config[key]
            else:
                return default
        
        return config
    
    def get_all_configs(self) -> Dict[str, Dict[str, Any]]:
        """
        Get all loaded configurations
        
        Returns:
            Dictionary of all configurations
        """
        return self._configs.copy()
    
    def reload_config(self, config_name: Optional[str] = None):
        """
        Reload configuration file(s)
        
        Args:
            config_name: Specific configuration to reload, or None for all
        """
        if config_name:
            config_file = self.config_dir / f"{config_name}.yaml"
            if not config_file.exists():
                config_file = self.config_dir / f"{config_name}.yml"
            
            if config_file.exists():
                self._configs[config_name] = self._load_yaml_config(config_file)
        else:
            self._load_all_configs()
    
    def get_spark_config(self) -> Dict[str, str]:
        """
        Get Spark configuration as a dictionary of key-value pairs
        
        Returns:
            Dictionary suitable for Spark configuration
        """
        spark_config = self.get_config('spark')
        config_dict = {}
        
        def flatten_dict(d, prefix=''):
            for key, value in d.items():
                if isinstance(value, dict):
                    flatten_dict(value, f"{prefix}{key}.")
                else:
                    config_dict[f"spark.{prefix}{key}"] = str(value)
        
        flatten_dict(spark_config)
        return config_dict
    
    def get_environment_config(self) -> Dict[str, str]:
        """
        Get environment-specific configuration
        
        Returns:
            Environment configuration dictionary
        """
        env = os.getenv('ENVIRONMENT', 'development')
        return self.get_nested_config('aws', 'environments', env, default={})
    
    def validate_config(self, config_name: str, required_keys: list) -> bool:
        """
        Validate that a configuration contains required keys
        
        Args:
            config_name: Name of the configuration to validate
            required_keys: List of required keys
            
        Returns:
            True if validation passes, False otherwise
        """
        config = self.get_config(config_name)
        
        for key in required_keys:
            if key not in config:
                return False
        
        return True

