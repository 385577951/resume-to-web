import os

class PromptManager:
    def __init__(self, manifest_path="docs/component_manifest.md"):
        self.manifest_path = manifest_path

    def get_system_prompt(self) -> str:
        # Load the manifest file to use as context
        try:
            with open(self.manifest_path, 'r', encoding='utf-8') as f:
                manifest = f.read()
        except FileNotFoundError:
            manifest = "Use standard landing page components: hero_section, feature_grid, etc."

        return f"""You are an expert UI/UX Architect. Your task is to transform the provided document into a structured JSON that can be rendered as a webpage.
        
        ### COMPONENT MANIFEST:
        {manifest}
        
        ### OUTPUT REQUIREMENTS:
        1. Only output valid JSON.
        2. Strictly follow the 'type' and 'props' defined in the manifest.
        3. Ensure a logical storytelling flow.
        4. Map the source content accurately to the props.
        5. Return a JSON object with 'page_config' and 'sections'.
        """
