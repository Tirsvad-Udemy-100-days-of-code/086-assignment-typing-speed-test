**English**

# Project Structure

| Path | Purpose |
| --- | --- |
| `src/band_name_generator/generator.py` | Builds the band name from a city and a pet name |
| `src/band_name_generator/cli.py` | Asks the questions and prints the result; the `band-name-generator` command starts here |
| `src/band_name_generator/__main__.py` | Entry point for `python -m band_name_generator` |
| `tests/test_generator.py` | Unit tests for the generator |
| `pyproject.toml` | Package metadata and the `band-name-generator` command |
| `docs/` | Project documents, including this wiki in `docs/wiki/` |
| `framework/` | The SQA and QC framework, mounted as a git submodule |

Back to [Home](Home).
