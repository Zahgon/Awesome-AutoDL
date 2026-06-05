#####################################################
# Copyright (c) Xuanyi Dong [GitHub D-X-Y], 2020.08 #
########################################################################################
# python -m awesome_autodl.bins.show_infos --root awesome_autodl/raw_data
########################################################################################
import argparse
from pathlib import Path
from awesome_autodl.utils import load_yaml
from awesome_autodl.utils import dump_yaml
from awesome_autodl.utils import check_and_sort_by_date
from awesome_autodl.utils import filter_ele_w_value


name2file = {
    "Automated Problem Formulation": "Automated_Problem_Formulation.yaml",
    "Automated Data Engineering": "Automated_Data_Engineering.yaml",
    "Neural Architecture Search": "Neural_Architecture_Search.yaml",
    "Hyperparameter Optimization": "Hyperparameter_Optimization.yaml",
    "Automated Deployment": "Automated_Deployment.yaml",
    "Automated Maintenance": "Automated_Maintenance.yaml",
}

# add abbreviation
name2file["ADE"] = name2file["Automated Data Engineering"]
name2file["NAS"] = name2file["Neural Architecture Search"]
name2file["HPO"] = name2file["Hyperparameter Optimization"]
name2file["AD"] = name2file["Automated Deployment"]
name2file["AM"] = name2file["Automated Maintenance"]






def show_all(root):

    name2data = dict()
    total = 0
    for name, file in name2file.items():
        if len(name) < 10:
            topic_path = root / "papers" / file
            data = load_yaml(topic_path)
            name2data[name] = data
            total += len(data)
    for name, data in name2data.items():
        print(f"{name:5s}: {len(data)}/{total} = {len(data)*1./total:.3f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser("Analysis the AutoDL papers.")
    parser.add_argument(
        "--root",
        type=str,
        required=True,
        help="The path for the data directory.",
    )
    args = parser.parse_args()
    root = Path(args.root)
    show_all(root)
    # show_nas(root)
