import os
import pandas as pd
from eeg3dvizkit.subject_class import Subject_Class


class Dataset_Analysis_Class:
    """Top-level orchestrator across all subjects in a hierarchical EEG .mat dataset."""

    def __init__(
        self,
        dataset_directory,
        output_directory,
        mat_key="ch",
        f_sampling=200.0,
        overshoot_threshold=1500.0,
    ):
        self.dataset_directory = os.path.abspath(os.path.expanduser(dataset_directory))
        self.output_directory = os.path.abspath(os.path.expanduser(output_directory))
        self.mat_key = mat_key
        self.f_sampling = float(f_sampling)
        self.overshoot_threshold = float(overshoot_threshold)

        if not os.path.isdir(self.dataset_directory):
            raise FileNotFoundError(f"Dataset directory not found: {self.dataset_directory}")

        self.subject_list = self.get_subject_list()

    def get_subject_list(self):
        return sorted(
            s for s in os.listdir(self.dataset_directory)
            if not s.startswith(".")
            and os.path.isdir(os.path.join(self.dataset_directory, s))
        )

    def visualize_raw_data_set(self, cmap_name="cividis", dpi=300):
        all_plots = []
        for subject_name in self.subject_list:
            subj_in = os.path.join(self.dataset_directory, subject_name)
            subj_out = os.path.join(self.output_directory, subject_name)
            subject_obj = Subject_Class(
                subject_dir_location=subj_in,
                subject_output_dir=subj_out,
                mat_key=self.mat_key,
                f_sampling=self.f_sampling,
                overshoot_threshold=self.overshoot_threshold,
            )
            all_plots.extend(subject_obj.visualize_3d_neural_plots_raw(cmap_name=cmap_name, dpi=dpi))
        print(f"\n[EEG-3D-VizKit] Generated {len(all_plots)} 3D EEG surface plot(s) in {self.output_directory}")
        return all_plots

    def make_overshoot_count_raw_data_set(self):
        rows = []
        for subject_name in self.subject_list:
            subj_in = os.path.join(self.dataset_directory, subject_name)
            subj_out = os.path.join(self.output_directory, subject_name)
            subject_obj = Subject_Class(
                subject_dir_location=subj_in,
                subject_output_dir=subj_out,
                mat_key=self.mat_key,
                f_sampling=self.f_sampling,
                overshoot_threshold=self.overshoot_threshold,
            )
            subj_results = subject_obj.make_overshoot_counts_raw()
            for cond_name, stats in subj_results.items():
                rows.append({
                    "Subject": subject_name,
                    "Condition": cond_name,
                    "Total_Trials": stats["total"],
                    "Overshooting_Trials": stats["overshooting"],
                    "Clean_Trials": stats["clean"],
                })

        os.makedirs(self.output_directory, exist_ok=True)
        summary_df = pd.DataFrame(rows)
        summary_csv = os.path.join(self.output_directory, "overshoot_summary.csv")
        summary_df.to_csv(summary_csv, index=False)
        print(f"\n[EEG-3D-VizKit] Overshoot audit complete. Summary saved to {summary_csv}")
        return summary_df
