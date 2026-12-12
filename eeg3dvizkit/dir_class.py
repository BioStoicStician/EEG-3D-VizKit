import os
from eeg3dvizkit.mat_file_class import Mat_File


class Dir_Class:
    """Processes a single condition directory of .mat EEG trial files."""

    def __init__(
        self,
        dir_location,
        output_dir,
        mat_key="ch",
        f_sampling=200.0,
        overshoot_threshold=1500.0,
    ):
        self.dir_location = os.path.abspath(dir_location)
        self.output_dir = os.path.abspath(output_dir)
        self.mat_key = mat_key
        self.f_sampling = float(f_sampling)
        self.overshoot_threshold = float(overshoot_threshold)
        self.data_file_name_list = self.get_data_file_name_list()
        self.variable_name_list = self.get_variable_name_list()

    def get_data_file_name_list(self):
        return sorted(
            f for f in os.listdir(self.dir_location)
            if not f.startswith(".")
            and f.lower().endswith(".mat")
            and os.path.isfile(os.path.join(self.dir_location, f))
        )

    def get_variable_name_list(self):
        return [os.path.splitext(f)[0] for f in self.data_file_name_list]

    def gen_3d_eeg_plots_raw(self, cmap_name="cividis", dpi=300, label_prefix=""):
        os.makedirs(self.output_dir, exist_ok=True)
        saved_paths = []

        for file_name_local, stem_local in zip(self.data_file_name_list, self.variable_name_list):
            file_location_local = os.path.join(self.dir_location, file_name_local)
            save_path = os.path.join(self.output_dir, f"{stem_local}.png")
            title = f"{label_prefix}{file_name_local}" if label_prefix else file_name_local

            mat_obj = Mat_File(
                file_location_local,
                mat_key=self.mat_key,
                f_sampling=self.f_sampling,
            )
            mat_obj.visualize_3d_raw_eeg(
                save_path=save_path,
                title=title,
                cmap_name=cmap_name,
                dpi=dpi,
            )
            saved_paths.append(save_path)

        return saved_paths

    def overshooting_trial_count_raw(self):
        print(f"  [EEG-3D-VizKit] Auditing overshoot (> {self.overshoot_threshold} uV): {self.dir_location}")
        os.makedirs(self.output_dir, exist_ok=True)

        overshoot_trials = []
        clean_trials = []

        for file_name_local, stem_local in zip(self.data_file_name_list, self.variable_name_list):
            file_location_local = os.path.join(self.dir_location, file_name_local)
            mat_obj = Mat_File(
                file_location_local,
                mat_key=self.mat_key,
                f_sampling=self.f_sampling,
            )
            peak_val = mat_obj.max_amplitude()
            if peak_val > self.overshoot_threshold:
                overshoot_trials.append((stem_local, peak_val))
            else:
                clean_trials.append((stem_local, peak_val))

        report_path = os.path.join(self.output_dir, "overshoot_count.txt")
        with open(report_path, "w", encoding="utf-8") as fh:
            fh.write(f"Threshold (uV): {self.overshoot_threshold}\n")
            fh.write(f"Total trials: {len(self.data_file_name_list)}\n")
            fh.write(f"Overshooting trials: {len(overshoot_trials)}\n")
            fh.write(f"Clean trials: {len(clean_trials)}\n\n")
            fh.write("Overshooting trials (name, peak_abs_uV):\n")
            for name, val in overshoot_trials:
                fh.write(f"  {name}: {val:.2f}\n")
            fh.write("\nNon-overshooting trials (name, peak_abs_uV):\n")
            for name, val in clean_trials:
                fh.write(f"  {name}: {val:.2f}\n")

        return {
            "total": len(self.data_file_name_list),
            "overshooting": len(overshoot_trials),
            "clean": len(clean_trials),
            "report_path": report_path,
        }
