import argparse
import sys
from eeg3dvizkit import __version__
from eeg3dvizkit.dataset_class import Dataset_Analysis_Class


def build_parser():
    parser = argparse.ArgumentParser(
        prog="eeg3dvizkit",
        description="EEG-3D-VizKit: 3D multi-channel EEG surface plotter and amplitude overshoot auditor.",
    )
    parser.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")

    subparsers = parser.add_subparsers(dest="command", required=True)

    for cmd_name, help_text in [
        ("visualize", "Render 3D spatiotemporal EEG surface plots (.png) for all .mat trials."),
        ("audit", "Count trials exceeding an amplitude overshoot threshold and export CSV/TXT logs."),
        ("all", "Run both 3D surface visualization and amplitude overshoot auditing."),
    ]:
        sp = subparsers.add_parser(cmd_name, help=help_text)
        sp.add_argument("-i", "--input-dir", required=True, help="Root EEG dataset directory (<subject>/<condition>/*.mat).")
        sp.add_argument("-o", "--output-dir", required=True, help="Output directory for PNG plots and/or audit reports.")
        sp.add_argument("--mat-key", default="ch", help="Variable key inside each .mat file (default: 'ch').")
        sp.add_argument("--fs", type=float, default=200.0, help="Sampling frequency in Hz (default: 200).")
        sp.add_argument("--threshold", type=float, default=1500.0, help="Overshoot threshold in uV (default: 1500).")
        if cmd_name in {"visualize", "all"}:
            sp.add_argument("--cmap", default="cividis", help="Matplotlib colormap name (default: cividis).")
            sp.add_argument("--dpi", type=int, default=300, help="Output figure DPI (default: 300).")

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    dataset_obj = Dataset_Analysis_Class(
        dataset_directory=args.input_dir,
        output_directory=args.output_dir,
        mat_key=args.mat_key,
        f_sampling=args.fs,
        overshoot_threshold=args.threshold,
    )
    if args.command in {"visualize", "all"}:
        dataset_obj.visualize_raw_data_set(cmap_name=args.cmap, dpi=args.dpi)
    if args.command in {"audit", "all"}:
        dataset_obj.make_overshoot_count_raw_data_set()
    sys.exit(0)


if __name__ == "__main__":
    main()
