# Apache Airflow playground

This is a space to play with Apache Airflow.

## Getting started

Create a virtual environment in root of the repository and install the
base requirements:

```bash
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

Install the share code Python package along with the example elt-pipelines package:

```bash
cd elt-common
uv pip install --editable .
cd ../elt-pipelines/elt-warehouse_name
uv pip install --editable .
cd ../../
```

The `--editable` flag is used to allow in-place editing of the local Python code. In production
this would be package up as Python packages and deployed to the server.

Start a local, standalone instance of Airflow (from the repository root):

```bash
mkdir airflow_home
cp airflow.cfg.sample airflow_home
./local-airflow standalone
```

After a brief moment the Airflow UI will be available at <http://localhost:8080>.
The username and password for the local admin user is stored
in `<repository_root>/airflow_home/simple_auth_manager_passwords.json.generated.`
