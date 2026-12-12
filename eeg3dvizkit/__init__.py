"""EEG-3D-VizKit: 3D multi-channel EEG surface visualization and amplitude overshoot auditing."""

from eeg3dvizkit.dataset_class import Dataset_Analysis_Class
from eeg3dvizkit.dir_class import Dir_Class
from eeg3dvizkit.mat_file_class import Mat_File
from eeg3dvizkit.subject_class import Subject_Class

__all__ = [
    "Dataset_Analysis_Class",
    "Subject_Class",
    "Dir_Class",
    "Mat_File",
]

__version__ = "1.0.0"
