FROM python:3.12-slim-bookworm@sha256:139b4d7d7a59d354cc889099e972f4b3e1652b71ee03209024e74c76660d8ac7
# Pin the renderer's system packages and transitive dependencies to a dated archive.
RUN sed -i \
      -e 's|^URIs: http://deb.debian.org/debian$|URIs: https://snapshot.debian.org/archive/debian/20261226T000000Z/|' \
      -e 's|^URIs: http://deb.debian.org/debian-security$|URIs: https://snapshot.debian.org/archive/debian-security/20261226T000000Z/|' \
      -e '/^Signed-By:/a Check-Valid-Until: no' /etc/apt/sources.list.d/debian.sources \
    && apt-get -o Acquire::Retries=2 -o Acquire::https::Timeout=30 update \
    && apt-get install -y --no-install-recommends \
    fonts-dejavu-core fonts-liberation2 git libpango-1.0-0 libpangoft2-1.0-0 \
    && rm -rf /var/lib/apt/lists/*
COPY scripts/requirements.txt scripts/requirements-slides.txt /tmp/
RUN pip install --no-cache-dir -r /tmp/requirements-slides.txt
# FontTools otherwise timestamps embedded font subsets at export time.
ENV HOME=/tmp SOURCE_DATE_EPOCH=1767225600
WORKDIR /repo
ENTRYPOINT ["python"]
