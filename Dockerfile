FROM python:3.10

WORKDIR /lime_ai_admin

# Create logs directory
RUN mkdir -p /lime_ai_admin/logs

# Copy application files
COPY . .

# Install dependencies
RUN pip install poetry
RUN poetry lock
# RUN make all
#RUN pip install --no-cache-dir -r requirements.txt


