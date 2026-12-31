"""YAML with the line of every key and item.

Scalars keep the text the author wrote, so that `version: 1.10` is "1.10" and not the number 1.1.
Only booleans and nulls are converted.
"""

from ruamel.yaml import YAML
from ruamel.yaml.error import MarkedYAMLError, YAMLError
from ruamel.yaml.nodes import MappingNode, ScalarNode, SequenceNode


class YamlError(Exception):
    def __init__(self, message: str, line: int | None = None):
        super().__init__(message)
        self.line = line


class YMap(dict):
    line = 1

    def __init__(self) -> None:
        super().__init__()
        self.lines: dict[object, int] = {}

    def line_of(self, key: object) -> int:
        return self.lines.get(key, self.line)


class YList(list):
    line = 1

    def __init__(self) -> None:
        super().__init__()
        self.lines: list[int] = []


def load(text: str, first_line: int = 1) -> object:
    """Parse one YAML document. `first_line` is the line of the file the text starts at."""
    offset = first_line
    try:
        node = YAML(typ="rt", pure=True).compose(text)
    except MarkedYAMLError as error:
        mark = error.problem_mark or error.context_mark
        raise YamlError(
            error.problem or error.context or "invalid YAML", mark.line + offset if mark else None
        ) from error
    except (YAMLError, ValueError, RecursionError) as error:
        raise YamlError(str(error).splitlines()[0]) from error
    return None if node is None else _convert(node, offset, ())


def _convert(node, offset: int, parents: tuple[int, ...]) -> object:
    line = node.start_mark.line + offset
    if id(node) in parents:
        raise YamlError("an alias refers to a node that contains it", line)
    if len(parents) > 50:
        raise YamlError("nested too deeply", line)
    parents = (*parents, id(node))
    if isinstance(node, MappingNode):
        result = YMap()
        result.line = line
        for key_node, value_node in node.value:
            key_line = key_node.start_mark.line + offset
            key = _convert(key_node, offset, parents)
            if isinstance(key, YMap | YList):
                raise YamlError("a key is not plain text", key_line)
            if key in result:
                raise YamlError(f"the key `{key}` is written twice", key_line)
            result[key] = _convert(value_node, offset, parents)
            result.lines[key] = key_line
        return result
    if isinstance(node, SequenceNode):
        items = YList()
        items.line = line
        for item in node.value:
            items.append(_convert(item, offset, parents))
            items.lines.append(item.start_mark.line + offset)
        return items
    assert isinstance(node, ScalarNode)
    tag = str(node.tag)
    if tag.endswith(":null"):
        return None
    if tag.endswith(":bool"):
        return node.value.lower() == "true"
    return node.value


def empty(value: object) -> bool:
    """Whether a field counts as empty: null, blank text, or a list or map with nothing in it."""
    return value is None or (isinstance(value, str) and not value.strip()) or value in ([], {})
