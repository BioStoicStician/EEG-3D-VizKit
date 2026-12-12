import os
import numpy as np
import pandas as pd
import scipy.io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


class Mat_File:
    """Loads a single multi-channel EEG .mat recording and renders 3D spatiotemporal surfaces."""

    def __init__(self, file_location, mat_key="ch", f_sampling=200.0):
        self.file_location = os.path.abspath(file_location)
        self.mat_key = mat_key
        self.np_mat_file = self.read_mat_file()

        self.signal_length, self.channel_numbers = self.get_length_channel_nums()
        self.channel_list = self.gen_channel_list()

        self.f_sampling = float(f_sampling)
        self.t_sampling = 1.0 / self.f_sampling
        self.time_series = self.get_time()
        self.signal_data_frame = self.gen_data_frame()

    def read_mat_file(self):
        mat_file_local = scipy.io.loadmat(self.file_location)
        if self.mat_key not in mat_file_local:
            available = [k for k in mat_file_local.keys() if not k.startswith("__")]
            raise KeyError(
                f"Key '{self.mat_key}' not found in {self.file_location}. Available keys: {available}"
            )
        return np.transpose(mat_file_local[self.mat_key])

    def get_length_channel_nums(self):
        return int(self.np_mat_file.shape[0]), int(self.np_mat_file.shape[1])

    def get_time(self):
        return np.arange(self.signal_length, dtype=float) * self.t_sampling

    def gen_channel_list(self):
        return list(range(1, self.channel_numbers + 1))

    def gen_data_frame(self):
        return pd.DataFrame(self.np_mat_file)

    def max_amplitude(self):
        return float(np.amax(np.abs(self.np_mat_file)))

    def visualize_3d_raw_eeg(
        self,
        save_path,
        title=None,
        cmap_name="cividis",
        dpi=300,
    ):
        os.makedirs(os.path.dirname(os.path.abspath(save_path)), exist_ok=True)
        display_title = title or os.path.basename(self.file_location)
        print(f"  [EEG-3D-VizKit] Rendering 3D surface: {display_title}")

        x_axis, y_axis = np.meshgrid(self.channel_list, self.time_series)
        z_axis = self.np_mat_file

        fig = plt.figure(figsize=(8, 6))
        ax = fig.add_subplot(111, projection="3d")
        cmap_obj = plt.get_cmap(cmap_name)
        surf = ax.plot_surface(
            x_axis, y_axis, z_axis,
            cmap=cmap_obj, linewidth=0, antialiased=False
        )
        fig.colorbar(surf, shrink=0.55, aspect=10, pad=0.1)

        ax.set_title(display_title, fontsize=10, pad=12)
        ax.set_xlabel("Channel Index", fontsize=8, labelpad=8)
        ax.set_ylabel("Time (s)", fontsize=8, labelpad=8)
        ax.set_zlabel("Amplitude (uV)", fontsize=8, labelpad=8)

        plt.tight_layout()
        plt.savefig(save_path, dpi=dpi)
        plt.close(fig)
        return save_path
