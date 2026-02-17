# -- Variables -----------------------------------------------------------------

script := "analyze.py"

# -- Recipes -------------------------------------------------------------------

# Setup Python environment
[group('setup')]
setup:
	uv venv --allow-existing
	uv pip install -r requirements.txt

# Run script
[default]
run: setup
	uv run python {{script}}
