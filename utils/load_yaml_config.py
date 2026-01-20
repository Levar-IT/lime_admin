from pathlib import Path
from typing import Type, Any
import yaml
import importlib
from collections import defaultdict


class LoadYamlConfig:
    @staticmethod
    def load_config(path: Path):
            return yaml.safe_load(path.read_text())

    @staticmethod
    def load_tasks_from_yaml(path: Path):
        data = yaml.safe_load(path.read_text())
        task_list = []
        for package, tasks in data.items():
            for item in tasks:
                module_name = f"""{package}.{item["module"]}"""
                feature_name = item["name"]
                pause = item["pause"]
                module = importlib.import_module(module_name)
                task = getattr(module, feature_name)
                task_list.append({"feature": task, "pause": pause})
            return task_list

    @staticmethod
    def load_template_routes(path: Path) -> dict[str, Type[Any]]:
        data = yaml.safe_load(Path(path).read_text())
        template_routes = {}
        for package, routes in data.items():
            for template_id, route in routes.items():
                module_name = f"""{package}.{route["module"]}"""
                class_name = route["class"]
                module = importlib.import_module(module_name)
                route_cls = getattr(module, class_name)
                template_routes[template_id] = route_cls
            return template_routes

    @staticmethod
    def load_api_routers_from_yaml(path: Path):
        data = yaml.safe_load(path.read_text())
        routers = []
        for key, items in data.items():
            for router in items:
                module_name = router["module"]
                router_name = router["name"]
                module = importlib.import_module(module_name)
                routers.append(getattr(module, router_name))
            return routers

    @staticmethod
    def load_transitions_from_yaml(path: Path | str) -> dict[str, list[tuple[str, str]]]:
        data = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
        result: dict[str, list[tuple[str, str]]] = defaultdict(list)
        for map in data:
            transitions = data[map]
            for index, transition in enumerate(transitions):
                frm, action, to = transition["from"], transition["action"], transition["to"]
                result[frm].append((action, to))
            return dict(result)
