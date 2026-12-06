FROM arm64v8/ubuntu:24.04

COPY debs/*.deb /tmp/debs/
RUN apt-get -o Dir::Etc::sourcelist=/dev/null -o Dir::Etc::sourceparts=- install -y --no-install-recommends /tmp/debs/*.deb \
    && rm -r /tmp/debs
RUN python3.12 -m venv /opt/booster-venv
ENV PATH="/opt/booster-venv/bin:${PATH}"

COPY wheels/ /tmp/wheels/
RUN python -m pip install --no-index --find-links=/tmp/wheels \
        booster_robotics_sdk_python==1.6.5 mujoco==3.10.0 \
    && rm -r /tmp/wheels

ADD booster_robotics_sdk.tar.gz /tmp/sdk/
RUN dpkg -i /tmp/debs/libssl3t64_3.0.13-0ubuntu3.18_arm64.deb \
    && apt-get -o Dir::Etc::sourcelist=/dev/null -o Dir::Etc::sourceparts=- install -y --no-install-recommends /tmp/debs/*.deb \
    && rm -r /tmp/debs