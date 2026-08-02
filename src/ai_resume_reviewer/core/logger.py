import logging
from ai_resume_reviewer.core.config import settings

def configure_logging() -> None:
    
    log_level = logging.DEBUG if settings.debug else logging.INFO
    
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
 
 