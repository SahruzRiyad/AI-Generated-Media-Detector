"""Training entry point.

Usage:
    python -m src.training.train --config configs/base.yaml
"""

import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/base.yaml")
    args = parser.parse_args()

    # TODO: load config, build dataset/model/optimizer, run train+val loop,
    # save best checkpoint to checkpoints/, log metrics to experiments/.
    raise NotImplementedError


if __name__ == "__main__":
    main()
