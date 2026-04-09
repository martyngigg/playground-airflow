#!/bin/bash
# Set AIRFLOW_HOME and pass everything to the airflow command

AIRFLOW_HOME=$PWD/airflow_home AIRFLOW__CORE__LOAD_EXAMPLES=False airflow $*
