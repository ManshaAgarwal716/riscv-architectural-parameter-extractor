from src.experiment import Experiment


def main():
    experiment = Experiment()
    experiment.run("final_prompt.txt", "final")


if __name__ == "__main__":
    main()