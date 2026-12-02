# GitHub 專案 03：isaacOnline/ships

- 日期：2026-11-25
- URL：https://github.com/isaacOnline/ships
- 描述：Official implementation of the paper "Vessel trajectory prediction with recurrent neural networks: An evaluation of datasets, features, and architectures"
- Stars：25  |  Forks：7  |  Language：Python
- License：
- Topics：
- 更新時間：2026-11-22T15:00:34+00:00
- 論文層級：未對應論文（海事）
- 配對論文：https://doi.org/10.1016/j.joes.2024.01.002
- 品質分數：8/10 [paper_paired, implementation_signals]

## 在做什麼
Official implementation of the paper "Vessel trajectory prediction with recurrent neural networks: An evaluation of datasets, features, and architectures"
This repository repository contains code for downloading and processing AIS and weather data, as well as for fitting
vessel trajectory predictions models.

主要語言：Python；Stars：25

## 技術
Official implementation of the Journal of Ocean Engineering and Science paper. Please create an issue and tag me (@isaacOnline) if you have any questions.

## 架構
Official implementation of the Journal of Ocean Engineering and Science paper. Please create an issue and tag me (@isaacOnline) if you have any questions.

相關論文/文件：https://doi.org/10.1016/j.joes.2024.01.002
https://doi.org/10.1145/3068335

## README 摘錄（節選）
```text
# Vessel trajectory prediction with recurrent neural networks: An evaluation of datasets, features, and architectures
Official implementation of the Journal of Ocean Engineering and Science paper. Please create an issue and tag me (@isaacOnline) if you have any questions.
## Repository Overview
This repository repository contains code for downloading and processing AIS and weather data, as well as for fitting
vessel trajectory predictions models.
### Organization
* The processing (processing) directory contains all python files used for creating a dataset of AIS messages, as well as
a script for doing so. See Creating a New Dataset (#creating-a-new-dataset) below for instructions.
* The tests (tests) directory contains all Python files used for fitting models. See Fitting and Evaluating
Models (#fitting-and-evaluating-models) below for more details.
* The experiment_scripts (experiment_scripts) directory contains shell scripts that can serve as examples for fitting models.
* The resources_and_information (resources_and_information) directory contains documents with extra information about the datasets we used.
### Python Environments
There are two distinct python environments to use with this repository, one for processing (processing_environment.yml),
and one for fitting models (model_fitting_environment.yml).
The yaml specification files for these environments are provided at the root level. It will be necessary to create the
processing environment from the yaml file yourself if you want to run anything in the processing directory, but if you
use the below instructions to train models, mlflow will create the model fitting environment for you.
## Fitting and Evaluating Models
Before fitting any models, make sure that you have set the paths in the config file (tests/config/config.py) to point
to where the data is stored on your machine.
This project uses mlflow (https://www.mlflow.org) for model training, saving model artifacts, and storing data
about their performance. The mlflow library can be installed using conda, and can then be run from the command line.
The first time you train a model, mlflow will recreate the conda environment that we have been using for model fitting,
which it will then reload when you run models in the future. (If you'd like to recreate this environment
without mlflow, you can use the model_fitting_environment.yml specifications file).
The script for training and evaluating models can be kicked off using the 'test_time_gaps' mlflow entry point. This is
done by running the following from the command line. **Other command line arguments will need to be passed in for the
entry point to work properly. Please use the shell scripts in experiment_scripts/examples (
experiment_scripts/examples) as templates.**
> mlflow run . -e test_time_gaps
Mlflow must be kicked off from the project's root directory. Running the command will have mlflow run the
fit_and_evaluate_model.py script. Provided that the correct preprocesing has been run beforehand, all of the features of
the experiment can be controlled using command line arguments. Mlflow uses the syntax -P argname=argvalue, for example
'-P weather=ignore'. For a full list of possible arguments and values, see the
TestArgParser (tests/utils/test_arg_parser.py) object in tests/utils, or run the following command from the root
directory:
> python fit_and_evaluate_model.py -h
Some arguments are dependent on one another, but the script should warn you if you enter an invalid combination.
## Creating a New Dataset
The first step in creating a new dataset is to add specifications to the
configuration files found in processing/config/dataset_config.py (processing/config/dataset_config.py) and
tests/config/dataset_config.py (tests/config/dataset_config.py). You will need
to specify a name for the dataset, the latitude/longitude boundaries, the desired amount of time to move
the window forward when performing sliding window calculations, and an initial set of min_pts val
```
