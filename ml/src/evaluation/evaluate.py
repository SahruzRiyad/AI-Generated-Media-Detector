"""Evaluate a trained checkpoint, including cross-generator (OOD) generalization.

Usage:
    python -m src.evaluation.evaluate --checkpoint checkpoints/best.pth --config configs/base.yaml
"""

import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--config", default="configs/base.yaml")
    args = parser.parse_args()

    # TODO: load model + data, compute metrics on in-distribution and ood_datasets,
    # print/save a comparison table to measure generalization.
    raise NotImplementedError


if __name__ == "__main__":
    main()
