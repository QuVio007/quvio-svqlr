import json, os, tempfile, shutil
from quvio_svqlr.cli import main

def test_cli_runs_aer(tmp_path):
    cwd = os.getcwd()
    try:
        os.chdir(tmp_path)
        os.makedirs("outputs", exist_ok=True)
        # Simular args: quvio-svqlr ising --backend aer
        import sys
        sys.argv = ["quvio-svqlr", "ising", "--n","4","--layers","1","--shots","2000","--backend","aer","--output-dir","outputs"]
        main()
        assert os.path.exists("outputs/ising_results.json")
        with open("outputs/ising_results.json") as f:
            data = json.load(f)
        assert "optimum" in data and "zne" in data
    finally:
        os.chdir(cwd)
