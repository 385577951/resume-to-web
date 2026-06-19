from pydantic import BaseModel, Field
from typing import List, Optional, Union, Dict, Any

class ComponentProps(BaseModel):
    # Generic props, will be validated specifically in services if needed
    pass

class Section(BaseModel):
    type: str = Field(..., description="The component ID from the manifest")
    props: Dict[str, Any] = Field(..., description="The properties for the component")

class PageConfig(BaseModel):
    theme: str = "modern"
    primary_color: str = "#3b82f6"
    title: str = "Generated Page"

class PageSchema(BaseModel):
    page_config: PageConfig
    sections: List[Section]
