from ComfyUI import register_node

class StringNode:
    @classmethod
    def INPUT_TYPES(cls):
        return {}

    RETURN_TYPES = ("STRING",)
    FUNCTION = "get_string"
    CATEGORY = "Utils"

    def __init__(self):
        self.value = ""  

    def get_string(self):
        return (self.value,)

register_node(StringNode)
