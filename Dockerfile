FROM python:3.12-slim
WORKDIR /app
COPY --chmod=0644 requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && groupadd --gid 10001 ipasen \
    && useradd --uid 10001 --gid 10001 --create-home ipasen
COPY --chmod=0644 server.py run_http.py configure.py ACTIONS.md ./
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 \
    IPASEN_HOST=0.0.0.0 \
    IPASEN_STATE_FILE=/state/session.json \
    IPASEN_CREDENTIALS_FILE=/state/credentials.env
RUN chmod 0755 /app \
    && install -d -m 700 -o ipasen -g ipasen /state
USER 10001:10001
EXPOSE 8000
CMD ["python", "run_http.py"]
