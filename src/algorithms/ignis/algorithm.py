import edge_sim_py as esp
from loguru import logger

from src.algorithms.ignis.ignis_agent import IgnisAgent
from src.schemas.algorith_parameters import AlgorithmInputParameters


def ignis_runner(parameters: AlgorithmInputParameters):
    """ """
    _validate_simulation_agents_are_set()

    parameters = AlgorithmInputParameters.model_validate(parameters)
    logger.info(f"[IGNIS] [STEP {parameters.current_step}]")

    _let_agents_think()


def _let_agents_think():
    [agent.step() for agent in IgnisAgent.all()]


def _validate_simulation_agents_are_set():
    if hasattr(esp.Simulator, "has_agents_set_up"):
        return

    logger.info("[IGNIS] Setting up agents")

    services: list[esp.Service] = esp.Service.all()
    for service in services:
        service.agent = IgnisAgent(service)

    esp.Simulator.has_agents_set_up = True
