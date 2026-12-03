from typing import Callable, Any


class MenuOption:
    def __init__(
            self,
            name: str,
            fun: Callable | None = None,
            data: Any | None = None,
            hidden_from_list: bool = False,
            hidden_from_tabs: bool = False,
            selected: bool = False,
            should_rerender: bool = False,
            is_return: bool = False,
            custom_evoke: str | None = None
    ):
        self.name = name
        self.fun = fun
        self.data = data
        self.hidden_from_list = hidden_from_list
        self.hidden_from_tabs = hidden_from_tabs
        self.selected = selected
        self.should_rerender = should_rerender
        self.is_return = is_return
        self.custom_evoke = custom_evoke

    def execute(self):
        return self.fun()