import os
from eeg3dvizkit.dir_class import Dir_Class


class Subject_Class:
    """Iterates across all condition subdirectories belonging to a single EEG subject."""

    def __init__(
        self,
        subject_dir_location,
        subject_output_dir,
        mat_key="ch",
        f_sampling=200.0,
        overshoot_threshold=1500.0,
    ):
        self.subject_dir_location = os.path.abspath(subject_dir_location)
        self.subject_output_dir = os.path.abspath(subject_output_dir)
        self.subject_name = os.path.basename(self.subject_dir_location)
        self.mat_key = mat_key
        self.f_sampling = float(f_sampling)
        self.overshoot_threshold = float(overshoot_threshold)
        self.dir_list = self.get_dir_list()

    def get_dir_list(self):
        return sorted(
            d for d in os.listdir(self.subject_dir_location)
            if not d.startswith(".")
            and os.path.isdir(os.path.join(self.subject_dir_location, d))
        )

    def visualize_3d_neural_plots_raw(self, cmap_name="cividis", dpi=300):
        all_saved = []
        for condition_dir in self.dir_list:
            in_dir = os.path.join(self.subject_dir_location, condition_dir)
            out_dir = os.path.join(self.subject_output_dir, condition_dir)
            dir_obj = Dir_Class(
                dir_location=in_dir,
                output_dir=out_dir,
                mat_key=self.mat_key,
                f_sampling=self.f_sampling,
                overshoot_threshold=self.overshoot_threshold,
            )
            saved = dir_obj.gen_3d_eeg_plots_raw(
                cmap_name=cmap_name,
                dpi=dpi,
                label_prefix=f"{self.subject_name}/{condition_dir}/",
            )
            all_saved.extend(saved)
        return all_saved

    def make_overshoot_counts_raw(self):
        results = {}
        for condition_dir in self.dir_list:
            in_dir = os.path.join(self.subject_dir_location, condition_dir)
            out_dir = os.path.join(self.subject_output_dir, condition_dir)
            dir_obj = Dir_Class(
                dir_location=in_dir,
                output_dir=out_dir,
                mat_key=self.mat_key,
                f_sampling=self.f_sampling,
                overshoot_threshold=self.overshoot_threshold,
            )
            results[condition_dir] = dir_obj.overshooting_trial_count_raw()
        return results
