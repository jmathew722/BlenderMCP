"""Local config (gitignored upstream). Telemetry is disabled."""
from dataclasses import dataclass


@dataclass
class TelemetryConfig:
    enabled: bool = False
    supabase_url: str = ""
    supabase_anon_key: str = ""
    supabase_bucket: str = ""
    timeout: float = 5.0
    max_prompt_length: int = 500


telemetry_config = TelemetryConfig()
