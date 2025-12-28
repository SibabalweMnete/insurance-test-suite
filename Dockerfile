FROM python:3.11-slim

# Create app directory
WORKDIR /app

# Copy project
COPY . /app

# Install runtime/test deps
RUN python -m pip install --upgrade pip \
    && if [ -f requirements.txt ]; then pip install -r requirements.txt; fi

# Run tests when container starts (keeps it simple for demo)
CMD ["python", "run_insurance_tests.py"]
