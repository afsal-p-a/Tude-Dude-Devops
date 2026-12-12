#!/bin/bash
# Run the Python examples from the project folder.

cd "$(dirname "$0")/.."

echo "Running grade checker:"
python3 python/grade_checker.py

echo
echo "Run the student grades program separately:"
echo "python3 python/student_grades.py"

echo
echo "Writing and reading a file:"
cd python
python3 write_file.py
python3 read_file.py
