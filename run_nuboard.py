# Useful imports
import os
from pathlib import Path
import tempfile
import hydra
import sys

RESULT_FOLDER = "/root/autodl-tmp/Diffusion-Planner/nuplan/dataset/exp/exp/simulation/closed_loop_nonreactive_agents/diffusion_planner/test14-random/diffusion_planner_release/model_2026-02-26-14-18-02" 
# simulation result absolute path (e.g., "/data/nuplan-v1.1/exp/exp/simulation/closed_loop_nonreactive_agents/diffusion_planner/val14/diffusion_planner_release/model_2025-01-25-18-29-09")
env_variables = {
    "NUPLAN_DEVKIT_ROOT": "/root/autodl-tmp/Diffusion-Planner/nuplan_devkit",  # nuplan-devkit absolute path (e.g., "/home/user/nuplan-devkit")
    "NUPLAN_DATA_ROOT": "/root/autodl-tmp/Diffusion-Planner/nuplan/dataset", # nuplan dataset absolute path (e.g. "/data")
    "NUPLAN_MAPS_ROOT": "/root/autodl-tmp/Diffusion-Planner/nuplan/dataset/maps", # nuplan maps absolute path (e.g. "/data/nuplan-v1.1/maps")
    "NUPLAN_EXP_ROOT": "/root/autodl-tmp/Diffusion-Planner/nuplan/dataset/exp", # nuplan experiment absolute path (e.g. "/data/nuplan-v1.1/exp")
    "NUPLAN_SIMULATION_ALLOW_ANY_BUILDER":"1"
}

for k, v in env_variables.items():
    os.environ[k] = v

# Location of path with all nuBoard configs
CONFIG_PATH = 'nuplan_devkit/nuplan/planning/script/config/nuboard' # relative path to nuplan-devkit

CONFIG_NAME = 'default_nuboard'

# Initialize configuration management system
hydra.core.global_hydra.GlobalHydra.instance().clear()  # reinitialize hydra if already initialized
hydra.initialize(config_path=CONFIG_PATH)

ml_planner_simulation_folder = RESULT_FOLDER
ml_planner_simulation_folder = [dp for dp, _, fn in os.walk(ml_planner_simulation_folder) if True in ['.nuboard' in x for x in fn]]

# Compose the configuration
cfg = hydra.compose(config_name=CONFIG_NAME, overrides=[
    'scenario_builder=nuplan',  # set the database (same as simulation) used to fetch data for visualization
    f'simulation_path={ml_planner_simulation_folder}',  # nuboard file path(s), if left empty the user can open the file inside nuBoard
    'hydra.searchpath=[pkg://diffusion_planner.config.scenario_filter, pkg://diffusion_planner.config, pkg://nuplan.planning.script.config.common, pkg://nuplan.planning.script.experiments]',
    'port_number=6599'
])

from nuplan_devkit.nuplan.planning.script.run_nuboard import main as main_nuboard
# Run nuBoard
main_nuboard(cfg)
