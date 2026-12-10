# WSL package inventory

Captured 2026-12-09 (America/Los_Angeles) on Ubuntu 24.04.5 LTS (amd64).
WSL kernel `6.18.33.2-microsoft-standard-WSL2`. System Python 3.12.3.

The Debian inventory comes from the local dpkg database. The Python inventory comes from installed distribution metadata. It includes Python packages supplied by Debian and ROS as well as wheel installations. A wheel is marked when its installed metadata contains a `WHEEL` record. The installer column reports the recorded installer or the owning Debian package when available.

The three virtual environments inherit system site-packages. Their tables show packages installed directly into each environment. Sourcing Kilted adds the ROS Python packages shown separately.

| Inventory | Installed entries | Wheel metadata without Debian ownership |
| --- | ---: | ---: |
| Debian packages | 1881 | — |
| System Python | 174 | 0 |
| ROS 2 Kilted Python packages | 148 | 0 |
| booster_t2_ocr_venv | 71 | 71 |
| booster_t2_venv | 20 | 20 |
| booster_t2_yolo_venv | 55 | 55 |

## System Python

Interpreter `/usr/bin/python3`.

| Distribution | Version | Installer or Debian owner | Wheel metadata |
| --- | --- | --- | --- |
| appdirs | 1.4.4 | dpkg (`python3-appdirs`) | — |
| argcomplete | 3.1.4 | dpkg (`python3-argcomplete`) | Yes |
| attrs | 23.2.0 | dpkg (`python3-attr`) | Yes |
| Automat | 22.10.0 | dpkg (`python3-automat`) | — |
| Babel | 2.10.3 | dpkg (`python3-babel`) | — |
| bcrypt | 3.2.2 | dpkg (`python3-bcrypt`) | — |
| beautifulsoup4 | 4.12.3 | dpkg (`python3-bs4`) | Yes |
| blinker | 1.7.0 | dpkg (`python3-blinker`) | Yes |
| bloom | 0.14.4 | dpkg (`python3-bloom`) | — |
| breezy | 3.3.5 | dpkg (`python3-breezy`) | — |
| Brotli | 1.1.0 | dpkg (`python3-brotli`) | — |
| catkin-pkg | 1.1.1 | dpkg (`python3-catkin-pkg`) | — |
| catkin-pkg-modules | 1.1.1 | dpkg (`python3-catkin-pkg-modules`) | — |
| certifi | 2023.11.17 | dpkg (`python3-certifi`) | — |
| chardet | 5.2.0 | dpkg (`python3-chardet`) | Yes |
| click | 8.1.6 | dpkg (`python3-click`) | — |
| cloud-init | 26.1 | dpkg (`cloud-init`) | — |
| colcon-argcomplete | 0.3.3 | dpkg (`python3-colcon-argcomplete`) | — |
| colcon-bash | 0.5.0 | dpkg (`python3-colcon-bash`) | — |
| colcon-cd | 0.2.1 | dpkg (`python3-colcon-cd`) | — |
| colcon-cmake | 0.2.30 | dpkg (`python3-colcon-cmake`) | — |
| colcon-common-extensions | 0.3.0 | dpkg (`python3-colcon-common-extensions`) | — |
| colcon-core | 0.21.3 | dpkg (`python3-colcon-core`) | — |
| colcon-defaults | 0.2.9 | dpkg (`python3-colcon-defaults`) | — |
| colcon-devtools | 0.3.0 | dpkg (`python3-colcon-devtools`) | — |
| colcon-installed-package-information | 0.2.1 | dpkg (`python3-colcon-installed-package-information`) | — |
| colcon-library-path | 0.2.1 | dpkg (`python3-colcon-library-path`) | — |
| colcon-metadata | 0.3.1 | dpkg (`python3-colcon-metadata`) | — |
| colcon-mixin | 0.3.2 | dpkg (`python3-colcon-mixin`) | — |
| colcon-notification | 0.3.3 | dpkg (`python3-colcon-notification`) | — |
| colcon-output | 0.2.15 | dpkg (`python3-colcon-output`) | — |
| colcon-override-check | 0.0.1 | dpkg (`python3-colcon-override-check`) | — |
| colcon-package-information | 0.4.1 | dpkg (`python3-colcon-package-information`) | — |
| colcon-package-selection | 0.2.10 | dpkg (`python3-colcon-package-selection`) | — |
| colcon-parallel-executor | 0.3.0 | dpkg (`python3-colcon-parallel-executor`) | — |
| colcon-pkg-config | 0.1.0 | dpkg (`python3-colcon-pkg-config`) | — |
| colcon-powershell | 0.5.0 | dpkg (`python3-colcon-powershell`) | — |
| colcon-python-setup-py | 0.2.9 | dpkg (`python3-colcon-python-setup-py`) | — |
| colcon-recursive-crawl | 0.2.3 | dpkg (`python3-colcon-recursive-crawl`) | — |
| colcon-ros | 0.5.0 | dpkg (`python3-colcon-ros`) | — |
| colcon-test-result | 0.3.8 | dpkg (`python3-colcon-test-result`) | — |
| colcon-zsh | 0.5.0 | dpkg (`python3-colcon-zsh`) | — |
| colorama | 0.4.6 | dpkg (`python3-colorama`) | Yes |
| command-not-found | 0.3 | dpkg (`python3-commandnotfound`) | — |
| configobj | 5.0.8 | dpkg (`python3-configobj`) | Yes |
| constantly | 23.10.4 | dpkg (`python3-constantly`) | — |
| contourpy | 1.0.7 | dpkg (`python3-contourpy`) | Yes |
| coverage | 7.4.4 | dpkg (`python3-coverage`) | — |
| cryptography | 41.0.7 | dpkg (`python3-cryptography`) | Yes |
| cryptography | 41.0.7 | dpkg (`python3-cryptography`) | — |
| cssselect | 1.2.0 | dpkg (`python3-cssselect`) | — |
| cycler | 0.11.0 | dpkg (`python3-cycler`) | — |
| dbus-python | 1.3.2 | dpkg (`python3-dbus`) | — |
| decorator | 5.1.1 | dpkg (`python3-decorator`) | — |
| Deprecated | 1.2.14 | dpkg (`python3-deprecated`) | Yes |
| distlib | 0.3.8 | dpkg (`python3-distlib`) | — |
| distro | 1.9.0 | dpkg (`python3-distro`) | Yes |
| distro-info | 1.7+build1 | dpkg (`python3-distro-info`) | — |
| docutils | 0.20.1 | dpkg (`python3-docutils`) | — |
| dulwich | 0.21.6 | dpkg (`python3-dulwich`) | — |
| empy | 3.3.4 | dpkg (`python3-empy`) | — |
| fastbencode | 0.2 | dpkg (`python3-fastbencode`) | — |
| fastimport | 0.9.14 | dpkg (`python3-fastimport`) | — |
| flake8 | 7.0.0 | dpkg (`python3-flake8`) | — |
| flake8-blind-except | 0.2.1 | dpkg (`python3-flake8-blind-except`) | — |
| flake8-builtins | 2.1.0 | dpkg (`python3-flake8-builtins`) | — |
| flake8-class-newline | 1.6.0 | dpkg (`python3-flake8-class-newline`) | — |
| flake8-comprehensions | 3.14.0 | dpkg (`python3-flake8-comprehensions`) | Yes |
| flake8-deprecated | 2.2.1 | dpkg (`python3-flake8-deprecated`) | Yes |
| flake8-docstrings | 1.6.0 | dpkg (`python3-flake8-docstrings`) | — |
| flake8-import-order | 0.18.2 | dpkg (`python3-flake8-import-order`) | — |
| flake8-quotes | 3.4.0 | dpkg (`python3-flake8-quotes`) | — |
| fonttools | 4.46.0 | dpkg (`python3-fonttools`) | — |
| fs | 2.4.16 | dpkg (`python3-fs`) | — |
| gpg | 1.18.0 | dpkg (`python3-gpg`) | — |
| html5lib | 1.1 | dpkg (`python3-html5lib`) | — |
| httplib2 | 0.20.4 | dpkg (`python3-httplib2`) | Yes |
| hyperlink | 21.0.0 | dpkg (`python3-hyperlink`) | — |
| idna | 3.6 | dpkg (`python3-idna`) | Yes |
| importlib-metadata | 4.12.0 | dpkg (`python3-importlib-metadata`) | Yes |
| incremental | 22.10.0 | dpkg (`python3-incremental`) | Yes |
| iniconfig | 1.1.1 | dpkg (`python3-iniconfig`) | — |
| Jinja2 | 3.1.2 | dpkg (`python3-jinja2`) | — |
| jsonpatch | 1.32 | dpkg (`python3-jsonpatch`) | — |
| jsonpointer | 2.0 | dpkg (`python3-json-pointer`) | — |
| jsonschema | 4.10.3 | dpkg (`python3-jsonschema`) | Yes |
| kiwisolver | 0.0.0 | dpkg (`python3-kiwisolver`) | Yes |
| lark | 1.1.9 | dpkg (`python3-lark`) | Yes |
| launchpadlib | 1.11.0 | dpkg (`python3-launchpadlib`) | — |
| lazr.restfulclient | 0.14.6 | dpkg (`python3-lazr.restfulclient`) | — |
| lazr.uri | 1.0.6 | dpkg (`python3-lazr.uri`) | — |
| lxml | 5.2.1 | dpkg (`python3-lxml:amd64`) | — |
| lz4 | 4.0.2+dfsg | dpkg (`python3-lz4`) | — |
| markdown-it-py | 3.0.0 | dpkg (`python3-markdown-it`) | Yes |
| MarkupSafe | 2.1.5 | dpkg (`python3-markupsafe`) | — |
| matplotlib | 3.6.3 | dpkg (`python3-matplotlib`) | — |
| mccabe | 0.7.0 | dpkg (`python3-mccabe`) | — |
| mdurl | 0.1.2 | dpkg (`python3-mdurl`) | Yes |
| mercurial | 6.7.2 | dpkg (`mercurial-common`) | — |
| merge3 | 0.0.8 | dpkg (`python3-merge3`) | — |
| more-itertools | 10.2.0 | dpkg (`python3-more-itertools`) | Yes |
| mpi4py | 3.1.5 | dpkg (`python3-mpi4py`) | — |
| mpmath | 0.0.0 | dpkg (`python3-mpmath`) | — |
| netifaces | 0.11.0 | dpkg (`python3-netifaces:amd64`) | — |
| notify2 | 0.3 | dpkg (`python3-notify2`) | — |
| numpy | 1.26.4 | dpkg (`python3-numpy`) | Yes |
| oauthlib | 3.2.2 | dpkg (`python3-oauthlib`) | — |
| olefile | 0.46 | dpkg (`python3-olefile`) | — |
| packaging | 24.0 | dpkg (`python3-packaging`) | Yes |
| patiencediff | 0.2.13 | dpkg (`python3-patiencediff`) | — |
| pillow | 10.2.0 | dpkg (`python3-pil:amd64`) | — |
| pip | 24.0 | dpkg (`python3-pip`) | Yes |
| pluggy | 1.4.0 | dpkg (`python3-pluggy`) | Yes |
| psutil | 5.9.8 | dpkg (`python3-psutil`) | Yes |
| pyasn1 | 0.4.8 | dpkg (`python3-pyasn1`) | — |
| pyasn1-modules | 0.2.8 | dpkg (`python3-pyasn1-modules`) | — |
| pycairo | 1.25.1 | dpkg (`python3-cairo`) | — |
| pycodestyle | 2.11.1 | dpkg (`python3-pycodestyle`) | — |
| pycurl | 7.45.3 | dpkg (`python3-pycurl`) | — |
| pydocstyle | 6.3.0 | dpkg (`python3-pydocstyle`) | Yes |
| pydot | 1.4.2 | dpkg (`python3-pydot`) | — |
| pyflakes | 3.2.0 | dpkg (`python3-pyflakes`) | — |
| PyGithub | 2.2.0 | dpkg (`python3-github`) | Yes |
| Pygments | 2.17.2 | dpkg (`python3-pygments`) | Yes |
| PyGObject | 3.48.2 | dpkg (`python3-gi`) | — |
| pygraphviz | 1.7 | dpkg (`python3-pygraphviz`) | — |
| PyHamcrest | 2.1.0 | dpkg (`python3-hamcrest`) | Yes |
| PyJWT | 2.7.0 | dpkg (`python3-jwt`) | Yes |
| PyNaCl | 1.5.0 | dpkg (`python3-nacl`) | Yes |
| pyOpenSSL | 23.2.0 | dpkg (`python3-openssl`) | — |
| pyparsing | 3.1.1 | dpkg (`python3-pyparsing`) | Yes |
| PyQt5 | 5.15.10 | dpkg (`python3-pyqt5`) | — |
| PyQt5-sip | 12.13.0 | dpkg (`python3-pyqt5.sip`) | — |
| pyrsistent | 0.20.0 | dpkg (`python3-pyrsistent:amd64`) | — |
| pyserial | 3.5 | dpkg (`python3-serial`) | — |
| pytest | 7.4.4 | dpkg (`python3-pytest`) | Yes |
| pytest-cov | 4.1.0 | dpkg (`python3-pytest-cov`) | — |
| python-apt | 2.7.7+ubuntu5.3 | dpkg (`python3-apt`) | — |
| python-dateutil | 2.8.2 | dpkg (`python3-dateutil`) | — |
| pytz | 2024.1 | dpkg (`python3-tz`) | — |
| PyYAML | 6.0.1 | dpkg (`python3-yaml`) | Yes |
| requests | 2.31.0 | dpkg (`python3-requests`) | — |
| rich | 13.7.1 | dpkg (`python3-rich`) | Yes |
| roman | 3.3 | dpkg (`python3-roman`) | — |
| rosdep | 0.27.0 | dpkg (`python3-rosdep`) | — |
| rosdep-modules | 0.27.0 | dpkg (`python3-rosdep-modules`) | — |
| rosdistro | 1.1.0 | dpkg (`python3-rosdistro`) | — |
| rosdistro-modules | 1.1.0 | dpkg (`python3-rosdistro-modules`) | — |
| rospkg-modules | 1.6.3 | dpkg (`python3-rospkg-modules`) | — |
| SciPy | 1.11.4 | dpkg (`python3-scipy`) | Yes |
| service-identity | 24.1.0 | dpkg (`python3-service-identity`) | Yes |
| setuptools | 68.1.2 | dpkg (`python3-setuptools`) | — |
| six | 1.16.0 | dpkg (`python3-six`) | — |
| snowballstemmer | 2.2.0 | dpkg (`python3-snowballstemmer`) | — |
| soupsieve | 2.5 | dpkg (`python3-soupsieve`) | Yes |
| sympy | 1.12 | dpkg (`python3-sympy`) | — |
| systemd-python | 235 | dpkg (`python3-systemd`) | — |
| tomli_w | 1.0.0 | dpkg (`python3-tomli-w`) | Yes |
| Twisted | 24.3.0 | dpkg (`python3-twisted`) | Yes |
| typing_extensions | 4.10.0 | dpkg (`python3-typing-extensions`) | Yes |
| tzlocal | 5.2 | dpkg (`python3-tzlocal`) | Yes |
| ubuntu-pro-client | 8001 | dpkg (`ubuntu-pro-client`) | — |
| ufoLib2 | 0.16.0 | dpkg (`python3-ufolib2`) | Yes |
| unattended-upgrades | 0.1 | dpkg (`unattended-upgrades`) | — |
| unicodedata2 | 15.1.0 | dpkg (`python3-unicodedata2`) | — |
| urllib3 | 2.0.7 | dpkg (`python3-urllib3`) | Yes |
| vcstool | 0.3.0 | dpkg (`python3-vcstool`) | — |
| vcstools | 0.1.42 | dpkg (`python3-vcstools`) | — |
| wadllib | 1.3.6 | dpkg (`python3-wadllib`) | — |
| webencodings | 0.5.1 | dpkg (`python3-webencodings`) | — |
| wheel | 0.42.0 | dpkg (`python3-wheel`) | Yes |
| wrapt | 1.15.0 | dpkg (`python3-wrapt`) | — |
| zipp | 1.0.0 | dpkg (`python3-zipp`) | Yes |
| zope.interface | 6.1 | dpkg (`python3-zope.interface`) | — |

## ROS 2 Kilted Python packages

Distributions provided through `/opt/ros/kilted/setup.bash`.

| Distribution | Version | Installer or Debian owner | Wheel metadata |
| --- | --- | --- | --- |
| action-msgs | 2.3.2 | dpkg (`ros-kilted-action-msgs`) | — |
| action-tutorials-py | 0.36.6 | dpkg (`ros-kilted-action-tutorials-py`) | — |
| actionlib-msgs | 5.5.3 | dpkg (`ros-kilted-actionlib-msgs`) | — |
| ament-cmake-test | 2.7.6 | dpkg (`ros-kilted-ament-cmake-test`) | — |
| ament-copyright | 0.19.3 | dpkg (`ros-kilted-ament-copyright`) | — |
| ament-cppcheck | 0.19.3 | dpkg (`ros-kilted-ament-cppcheck`) | — |
| ament-cpplint | 0.19.3 | dpkg (`ros-kilted-ament-cpplint`) | — |
| ament-flake8 | 0.19.3 | dpkg (`ros-kilted-ament-flake8`) | — |
| ament-index-python | 1.11.4 | dpkg (`ros-kilted-ament-index-python`) | — |
| ament-lint | 0.19.3 | dpkg (`ros-kilted-ament-lint`) | — |
| ament-lint-cmake | 0.19.3 | dpkg (`ros-kilted-ament-lint-cmake`) | — |
| ament-package | 0.17.3 | dpkg (`ros-kilted-ament-package`) | — |
| ament-pep257 | 0.19.3 | dpkg (`ros-kilted-ament-pep257`) | — |
| ament-uncrustify | 0.19.3 | dpkg (`ros-kilted-ament-uncrustify`) | — |
| ament-xmllint | 0.19.3 | dpkg (`ros-kilted-ament-xmllint`) | — |
| angles | 1.16.1 | dpkg (`ros-kilted-angles`) | — |
| apriltag-msgs | 2.0.1 | dpkg (`ros-kilted-apriltag-msgs`) | — |
| aruco-msgs | 5.0.6 | dpkg (`ros-kilted-aruco-msgs`) | — |
| aruco-opencv-msgs | 6.1.2 | dpkg (`ros-kilted-aruco-opencv-msgs`) | — |
| builtin-interfaces | 2.3.2 | dpkg (`ros-kilted-builtin-interfaces`) | — |
| composition-interfaces | 2.3.2 | dpkg (`ros-kilted-composition-interfaces`) | — |
| cv-bridge | 4.1.0 | dpkg (`ros-kilted-cv-bridge`) | — |
| demo-nodes-py | 0.36.6 | dpkg (`ros-kilted-demo-nodes-py`) | — |
| diagnostic-msgs | 5.5.3 | dpkg (`ros-kilted-diagnostic-msgs`) | — |
| diagnostic-updater | 4.3.7 | dpkg (`ros-kilted-diagnostic-updater`) | — |
| example-interfaces | 0.13.1 | dpkg (`ros-kilted-example-interfaces`) | — |
| examples-rclpy-executors | 0.20.7 | dpkg (`ros-kilted-examples-rclpy-executors`) | — |
| examples-rclpy-minimal-action-client | 0.20.7 | dpkg (`ros-kilted-examples-rclpy-minimal-action-client`) | — |
| examples-rclpy-minimal-action-server | 0.20.7 | dpkg (`ros-kilted-examples-rclpy-minimal-action-server`) | — |
| examples-rclpy-minimal-client | 0.20.7 | dpkg (`ros-kilted-examples-rclpy-minimal-client`) | — |
| examples-rclpy-minimal-publisher | 0.20.7 | dpkg (`ros-kilted-examples-rclpy-minimal-publisher`) | — |
| examples-rclpy-minimal-service | 0.20.7 | dpkg (`ros-kilted-examples-rclpy-minimal-service`) | — |
| examples-rclpy-minimal-subscriber | 0.20.7 | dpkg (`ros-kilted-examples-rclpy-minimal-subscriber`) | — |
| geographic-msgs | 1.0.6 | dpkg (`ros-kilted-geographic-msgs`) | — |
| geometry-msgs | 5.5.3 | dpkg (`ros-kilted-geometry-msgs`) | — |
| grid-map-msgs | 2.4.0 | dpkg (`ros-kilted-grid-map-msgs`) | — |
| image-geometry | 4.1.0 | dpkg (`ros-kilted-image-geometry`) | — |
| interactive-markers | 2.7.1 | dpkg (`ros-kilted-interactive-markers`) | — |
| laser-geometry | 2.10.2 | dpkg (`ros-kilted-laser-geometry`) | — |
| launch | 3.8.10 | dpkg (`ros-kilted-launch`) | — |
| launch-ros | 0.28.7 | dpkg (`ros-kilted-launch-ros`) | — |
| launch-testing | 3.8.10 | dpkg (`ros-kilted-launch-testing`) | — |
| launch-testing-ros | 0.28.7 | dpkg (`ros-kilted-launch-testing-ros`) | — |
| launch-xml | 3.8.10 | dpkg (`ros-kilted-launch-xml`) | — |
| launch-yaml | 3.8.10 | dpkg (`ros-kilted-launch-yaml`) | — |
| lifecycle-msgs | 2.3.2 | dpkg (`ros-kilted-lifecycle-msgs`) | — |
| logging-demo | 0.36.6 | dpkg (`ros-kilted-logging-demo`) | — |
| map-msgs | 2.5.0 | dpkg (`ros-kilted-map-msgs`) | — |
| message-filters | 7.1.12 | dpkg (`ros-kilted-message-filters`) | — |
| nav-msgs | 5.5.3 | dpkg (`ros-kilted-nav-msgs`) | — |
| nav2-msgs | 1.4.2 | dpkg (`ros-kilted-nav2-msgs`) | — |
| octomap-msgs | 2.0.1 | dpkg (`ros-kilted-octomap-msgs`) | — |
| osrf-pycommon | 2.1.6 | dpkg (`ros-kilted-osrf-pycommon`) | — |
| pcl-msgs | 1.0.0 | dpkg (`ros-kilted-pcl-msgs`) | — |
| pendulum-msgs | 0.36.6 | dpkg (`ros-kilted-pendulum-msgs`) | — |
| python-qt-binding | 2.3.2 | dpkg (`ros-kilted-python-qt-binding`) | — |
| qt-dotgraph | 2.9.3 | dpkg (`ros-kilted-qt-dotgraph`) | — |
| qt-gui | 2.9.3 | dpkg (`ros-kilted-qt-gui`) | — |
| qt-gui-cpp | 2.9.3 | dpkg (`ros-kilted-qt-gui-cpp`) | — |
| qt-gui-py-common | 2.9.3 | dpkg (`ros-kilted-qt-gui-py-common`) | — |
| quality-of-service-demo-py | 0.36.6 | dpkg (`ros-kilted-quality-of-service-demo-py`) | — |
| rcl-interfaces | 2.3.2 | dpkg (`ros-kilted-rcl-interfaces`) | — |
| rclpy | 9.1.8 | dpkg (`ros-kilted-rclpy`) | — |
| rcutils | 6.9.12 | dpkg (`ros-kilted-rcutils`) | — |
| resource-retriever | 3.7.1 | dpkg (`ros-kilted-resource-retriever`) | — |
| rmw-dds-common | 5.0.0 | dpkg (`ros-kilted-rmw-dds-common`) | — |
| rmw-test-fixture-implementation | 0.14.8 | dpkg (`ros-kilted-rmw-test-fixture-implementation`) | — |
| ros2action | 0.38.6 | dpkg (`ros-kilted-ros2action`) | — |
| ros2bag | 0.32.0 | dpkg (`ros-kilted-ros2bag`) | — |
| ros2bag-mcap-cli | 0.32.0 | dpkg (`ros-kilted-rosbag2-storage-mcap`) | — |
| ros2bag-sqlite3-cli | 0.32.0 | dpkg (`ros-kilted-rosbag2-storage-sqlite3`) | — |
| ros2cli | 0.38.6 | dpkg (`ros-kilted-ros2cli`) | — |
| ros2component | 0.38.6 | dpkg (`ros-kilted-ros2component`) | — |
| ros2doctor | 0.38.6 | dpkg (`ros-kilted-ros2doctor`) | — |
| ros2interface | 0.38.6 | dpkg (`ros-kilted-ros2interface`) | — |
| ros2launch | 0.28.7 | dpkg (`ros-kilted-ros2launch`) | — |
| ros2lifecycle | 0.38.6 | dpkg (`ros-kilted-ros2lifecycle`) | — |
| ros2multicast | 0.38.6 | dpkg (`ros-kilted-ros2multicast`) | — |
| ros2node | 0.38.6 | dpkg (`ros-kilted-ros2node`) | — |
| ros2param | 0.38.6 | dpkg (`ros-kilted-ros2param`) | — |
| ros2pkg | 0.38.6 | dpkg (`ros-kilted-ros2pkg`) | — |
| ros2plugin | 5.6.4 | dpkg (`ros-kilted-ros2plugin`) | — |
| ros2run | 0.38.6 | dpkg (`ros-kilted-ros2run`) | — |
| ros2service | 0.38.6 | dpkg (`ros-kilted-ros2service`) | — |
| ros2topic | 0.38.6 | dpkg (`ros-kilted-ros2topic`) | — |
| rosbag2-interfaces | 0.32.0 | dpkg (`ros-kilted-rosbag2-interfaces`) | — |
| rosbag2-py | 0.32.0 | dpkg (`ros-kilted-rosbag2-py`) | — |
| rosgraph-msgs | 2.3.2 | dpkg (`ros-kilted-rosgraph-msgs`) | — |
| rosidl-adapter | 4.9.9 | dpkg (`ros-kilted-rosidl-adapter`) | — |
| rosidl-cli | 4.9.9 | dpkg (`ros-kilted-rosidl-cli`) | — |
| rosidl-cmake | 4.9.9 | dpkg (`ros-kilted-rosidl-cmake`) | — |
| rosidl-generator-c | 4.9.9 | dpkg (`ros-kilted-rosidl-generator-c`) | — |
| rosidl-generator-cpp | 4.9.9 | dpkg (`ros-kilted-rosidl-generator-cpp`) | — |
| rosidl-generator-py | 0.24.2 | dpkg (`ros-kilted-rosidl-generator-py`) | — |
| rosidl-generator-rs | 0.5.0 | dpkg (`ros-kilted-rosidl-generator-rs`) | — |
| rosidl-generator-type-description | 4.9.9 | dpkg (`ros-kilted-rosidl-generator-type-description`) | — |
| rosidl-parser | 4.9.9 | dpkg (`ros-kilted-rosidl-parser`) | — |
| rosidl-pycommon | 4.9.9 | dpkg (`ros-kilted-rosidl-pycommon`) | — |
| rosidl-runtime-py | 0.14.3 | dpkg (`ros-kilted-rosidl-runtime-py`) | — |
| rosidl-typesupport-c | 3.3.3 | dpkg (`ros-kilted-rosidl-typesupport-c`) | — |
| rosidl-typesupport-cpp | 3.3.3 | dpkg (`ros-kilted-rosidl-typesupport-cpp`) | — |
| rosidl-typesupport-fastrtps-c | 3.8.3 | dpkg (`ros-kilted-rosidl-typesupport-fastrtps-c`) | — |
| rosidl-typesupport-fastrtps-cpp | 3.8.3 | dpkg (`ros-kilted-rosidl-typesupport-fastrtps-cpp`) | — |
| rosidl-typesupport-introspection-c | 4.9.9 | dpkg (`ros-kilted-rosidl-typesupport-introspection-c`) | — |
| rosidl-typesupport-introspection-cpp | 4.9.9 | dpkg (`ros-kilted-rosidl-typesupport-introspection-cpp`) | — |
| rpyutils | 0.6.3 | dpkg (`ros-kilted-rpyutils`) | — |
| rqt-action | 2.3.0 | dpkg (`ros-kilted-rqt-action`) | — |
| rqt-bag | 2.0.4 | dpkg (`ros-kilted-rqt-bag`) | — |
| rqt-bag-plugins | 2.0.4 | dpkg (`ros-kilted-rqt-bag-plugins`) | — |
| rqt-console | 2.3.2 | dpkg (`ros-kilted-rqt-console`) | — |
| rqt-graph | 1.7.1 | dpkg (`ros-kilted-rqt-graph`) | — |
| rqt-gui | 1.9.3 | dpkg (`ros-kilted-rqt-gui`) | — |
| rqt-gui-py | 1.9.3 | dpkg (`ros-kilted-rqt-gui-py`) | — |
| rqt-msg | 1.6.2 | dpkg (`ros-kilted-rqt-msg`) | — |
| rqt-plot | 1.6.4 | dpkg (`ros-kilted-rqt-plot`) | — |
| rqt-publisher | 1.9.1 | dpkg (`ros-kilted-rqt-publisher`) | — |
| rqt-py-common | 1.9.3 | dpkg (`ros-kilted-rqt-py-common`) | — |
| rqt-py-console | 1.4.1 | dpkg (`ros-kilted-rqt-py-console`) | — |
| rqt-reconfigure | 1.7.1 | dpkg (`ros-kilted-rqt-reconfigure`) | — |
| rqt-service-caller | 1.4.1 | dpkg (`ros-kilted-rqt-service-caller`) | — |
| rqt-shell | 1.3.1 | dpkg (`ros-kilted-rqt-shell`) | — |
| rqt-srv | 1.3.0 | dpkg (`ros-kilted-rqt-srv`) | — |
| rqt-topic | 1.8.2 | dpkg (`ros-kilted-rqt-topic`) | — |
| rtabmap-msgs | 0.23.13 | dpkg (`ros-kilted-rtabmap-msgs`) | — |
| rviz-resource-interfaces | 15.0.17 | dpkg (`ros-kilted-rviz-resource-interfaces`) | — |
| sensor-msgs | 5.5.3 | dpkg (`ros-kilted-sensor-msgs`) | — |
| sensor-msgs-py | 5.5.3 | dpkg (`ros-kilted-sensor-msgs-py`) | — |
| service-msgs | 2.3.2 | dpkg (`ros-kilted-service-msgs`) | — |
| shape-msgs | 5.5.3 | dpkg (`ros-kilted-shape-msgs`) | — |
| sros2 | 0.15.5 | dpkg (`ros-kilted-sros2`) | — |
| statistics-msgs | 2.3.2 | dpkg (`ros-kilted-statistics-msgs`) | — |
| std-msgs | 5.5.3 | dpkg (`ros-kilted-std-msgs`) | — |
| std-srvs | 5.5.3 | dpkg (`ros-kilted-std-srvs`) | — |
| stereo-msgs | 5.5.3 | dpkg (`ros-kilted-stereo-msgs`) | — |
| teleop-twist-keyboard | 2.4.1 | dpkg (`ros-kilted-teleop-twist-keyboard`) | — |
| tf2-geometry-msgs | 0.41.10 | dpkg (`ros-kilted-tf2-geometry-msgs`) | — |
| tf2-kdl | 0.41.10 | dpkg (`ros-kilted-tf2-kdl`) | — |
| tf2-msgs | 0.41.10 | dpkg (`ros-kilted-tf2-msgs`) | — |
| tf2-py | 0.41.10 | dpkg (`ros-kilted-tf2-py`) | — |
| tf2-ros-py | 0.41.10 | dpkg (`ros-kilted-tf2-ros-py`) | — |
| tf2-sensor-msgs | 0.41.10 | dpkg (`ros-kilted-tf2-sensor-msgs`) | — |
| tf2-tools | 0.41.10 | dpkg (`ros-kilted-tf2-tools`) | — |
| topic-monitor | 0.36.6 | dpkg (`ros-kilted-topic-monitor`) | — |
| trajectory-msgs | 5.5.3 | dpkg (`ros-kilted-trajectory-msgs`) | — |
| turtlesim-msgs | 1.9.4 | dpkg (`ros-kilted-turtlesim-msgs`) | — |
| type-description-interfaces | 2.3.2 | dpkg (`ros-kilted-type-description-interfaces`) | — |
| unique-identifier-msgs | 2.7.1 | dpkg (`ros-kilted-unique-identifier-msgs`) | — |
| visualization-msgs | 5.5.3 | dpkg (`ros-kilted-visualization-msgs`) | — |

## booster_t2_ocr_venv

Interpreter `/home/goshawk/booster_t2_ocr_venv/bin/python`.

| Distribution | Version | Installer or Debian owner | Wheel metadata |
| --- | --- | --- | --- |
| aiohappyeyeballs | 2.7.1 | pip | Yes |
| aiohttp | 3.14.5 | pip | Yes |
| aiosignal | 1.4.0 | pip | Yes |
| aistudio_sdk | 0.3.9 | pip | Yes |
| annotated-types | 0.8.0 | pip | Yes |
| anyio | 4.16.0 | pip | Yes |
| attrs | 26.1.0 | pip | Yes |
| bce-python-sdk | 0.9.84 | pip | Yes |
| certifi | 2026.11.20 | pip | Yes |
| cffi | 2.1.1 | pip | Yes |
| chardet | 7.7.0 | pip | Yes |
| charset-normalizer | 3.5.3 | pip | Yes |
| click | 8.5.1 | pip | Yes |
| colorlog | 6.12.0 | pip | Yes |
| crc32c | 2.9.post0 | pip | Yes |
| cryptography | 51.0.1 | pip | Yes |
| filelock | 4.4.1 | pip | Yes |
| frozenlist | 1.8.0 | pip | Yes |
| fsspec | 2026.9.0 | pip | Yes |
| future | 1.0.0 | pip | Yes |
| h11 | 0.16.0 | pip | Yes |
| hf-xet | 1.8.2 | pip | Yes |
| httpcore | 1.0.9 | pip | Yes |
| httpcore2 | 2.18.1 | pip | Yes |
| httpx | 0.29.0 | pip | Yes |
| httpx2 | 2.18.1 | pip | Yes |
| huggingface_hub | 2.6.0 | pip | Yes |
| idna | 3.21 | pip | Yes |
| imagesize | 2.0.1 | pip | Yes |
| modelscope | 1.40.3 | pip | Yes |
| modelscope-hub | 0.7.3 | pip | Yes |
| multidict | 7.2.1 | pip | Yes |
| networkx | 3.7 | pip | Yes |
| opencv-contrib-python | 4.10.0.84 | pip | Yes |
| opt-einsum | 3.3.0 | pip | Yes |
| packaging | 26.4 | pip | Yes |
| paddleocr | 3.7.0 | pip | Yes |
| paddlepaddle | 3.3.1 | pip | Yes |
| paddlex | 3.7.2 | pip | Yes |
| pandas | 2.3.3 | pip | Yes |
| pillow | 13.0.0 | pip | Yes |
| pip | 24.0 | pip | Yes |
| prettytable | 3.19.0 | pip | Yes |
| propcache | 0.5.4 | pip | Yes |
| protobuf | 7.36.2 | pip | Yes |
| psutil | 7.2.2 | pip | Yes |
| py-cpuinfo | 9.0.0 | pip | Yes |
| pyclipper | 1.4.0 | pip | Yes |
| pycparser | 3.12 | pip | Yes |
| pycryptodome | 4.7.0 | pip | Yes |
| pydantic | 2.14.4 | pip | Yes |
| pydantic_core | 2.50.5 | pip | Yes |
| pypdfium2 | 5.15.2 | pip | Yes |
| python-bidi | 0.6.12 | pip | Yes |
| python-dateutil | 4.0.0 | pip | Yes |
| pytz | 2026.6 | pip | Yes |
| PyYAML | 6.0.2 | pip | Yes |
| requests | 2.34.2 | pip | Yes |
| ruamel.yaml | 0.19.1 | pip | Yes |
| safetensors | 0.8.0 | pip | Yes |
| shapely | 2.2.0 | pip | Yes |
| six | 1.17.0 | pip | Yes |
| tqdm | 4.70.1 | pip | Yes |
| truststore | 0.10.5 | pip | Yes |
| typing-inspection | 0.4.5 | pip | Yes |
| typing_extensions | 4.16.0 | pip | Yes |
| tzdata | 2026.6 | pip | Yes |
| ujson | 6.1.0 | pip | Yes |
| urllib3 | 2.8.0 | pip | Yes |
| wcwidth | 0.9.6 | pip | Yes |
| yarl | 1.25.1 | pip | Yes |

## booster_t2_venv

Interpreter `/home/goshawk/booster_t2_venv/bin/python`.

| Distribution | Version | Installer or Debian owner | Wheel metadata |
| --- | --- | --- | --- |
| absl-py | 2.5.1 | pip | Yes |
| booster_robotics_sdk_python | 1.6.5 | pip | Yes |
| certifi | 2026.11.20 | pip | Yes |
| cffi | 2.1.1 | pip | Yes |
| charset-normalizer | 3.5.3 | pip | Yes |
| etils | 1.15.0 | pip | Yes |
| fsspec | 2026.9.0 | pip | Yes |
| glfw | 2.11.0 | pip | Yes |
| idna | 3.21 | pip | Yes |
| mujoco | 3.10.0 | pip | Yes |
| pillow | 13.0.0 | pip | Yes |
| pip | 24.0 | pip | Yes |
| psutil | 7.2.2 | pip | Yes |
| pycparser | 3.12 | pip | Yes |
| PyOpenGL | 3.1.10 | pip | Yes |
| PyYAML | 6.0.2 | pip | Yes |
| requests | 2.34.2 | pip | Yes |
| typing_extensions | 4.16.0 | pip | Yes |
| urllib3 | 2.8.0 | pip | Yes |
| zipp | 4.1.2 | pip | Yes |

## booster_t2_yolo_venv

Interpreter `/home/goshawk/booster_t2_yolo_venv/bin/python`.

| Distribution | Version | Installer or Debian owner | Wheel metadata |
| --- | --- | --- | --- |
| certifi | 2026.11.20 | pip | Yes |
| cffi | 2.1.1 | pip | Yes |
| charset-normalizer | 3.5.3 | pip | Yes |
| contourpy | 1.3.3 | pip | Yes |
| cuda-bindings | 13.5.1 | pip | Yes |
| cuda-pathfinder | 1.9.1 | pip | Yes |
| cuda-toolkit | 13.0.2 | pip | Yes |
| cycler | 0.12.1 | pip | Yes |
| filelock | 4.4.1 | pip | Yes |
| fonttools | 4.69.1 | pip | Yes |
| fsspec | 2026.9.0 | pip | Yes |
| idna | 3.21 | pip | Yes |
| Jinja2 | 3.1.6 | pip | Yes |
| kiwisolver | 1.5.1 | pip | Yes |
| MarkupSafe | 3.0.4 | pip | Yes |
| matplotlib | 3.11.2 | pip | Yes |
| mpmath | 1.3.0 | pip | Yes |
| networkx | 3.7 | pip | Yes |
| nvidia-cublas | 13.1.1.3 | pip | Yes |
| nvidia-cuda-cupti | 13.0.85 | pip | Yes |
| nvidia-cuda-nvrtc | 13.0.88 | pip | Yes |
| nvidia-cuda-runtime | 13.0.96 | pip | Yes |
| nvidia-cudnn-cu13 | 9.20.0.48 | pip | Yes |
| nvidia-cufft | 12.0.0.61 | pip | Yes |
| nvidia-cufile | 1.15.1.6 | pip | Yes |
| nvidia-curand | 10.4.0.35 | pip | Yes |
| nvidia-cusolver | 12.0.4.66 | pip | Yes |
| nvidia-cusparse | 12.6.3.3 | pip | Yes |
| nvidia-cusparselt-cu13 | 0.8.1 | pip | Yes |
| nvidia-ml-py | 13.615.71 | pip | Yes |
| nvidia-nccl-cu13 | 2.29.7 | pip | Yes |
| nvidia-nvjitlink | 13.0.88 | pip | Yes |
| nvidia-nvshmem-cu13 | 3.4.5 | pip | Yes |
| nvidia-nvtx | 13.0.85 | pip | Yes |
| opencv-python | 4.10.0.84 | pip | Yes |
| packaging | 26.4 | pip | Yes |
| pillow | 13.0.0 | pip | Yes |
| pip | 24.0 | pip | Yes |
| polars | 2.2.0 | pip | Yes |
| polars-runtime-32 | 2.2.0 | pip | Yes |
| psutil | 7.2.2 | pip | Yes |
| pycparser | 3.12 | pip | Yes |
| pyparsing | 3.3.3 | pip | Yes |
| python-dateutil | 4.0.0 | pip | Yes |
| PyYAML | 6.0.2 | pip | Yes |
| requests | 2.34.2 | pip | Yes |
| sympy | 1.14.0 | pip | Yes |
| torch | 2.12.0+cu130 | pip | Yes |
| torchvision | 0.27.0+cu130 | pip | Yes |
| triton | 3.7.0 | pip | Yes |
| typing_extensions | 4.16.0 | pip | Yes |
| tzdata | 2026.6 | pip | Yes |
| ultralytics | 8.4.68 | pip | Yes |
| ultralytics-thop | 2.2.5 | pip | Yes |
| urllib3 | 2.8.0 | pip | Yes |

## Debian packages

| Package | Version | Architecture |
| --- | --- | --- |
| acl | 2.3.2-1build1.1 | amd64 |
| adduser | 3.137ubuntu1 | all |
| adwaita-icon-theme | 46.0-1 | all |
| alsa-topology-conf | 1.2.5.1-2 | all |
| alsa-ucm-conf | 1.2.10-1ubuntu5.16 | all |
| apparmor | 4.0.1really4.0.1-0ubuntu0.24.04.7 | amd64 |
| apport | 2.28.3-0ubuntu0.1 | all |
| apport-core-dump-handler | 2.28.3-0ubuntu0.1 | all |
| apport-symptoms | 0.25 | all |
| appstream | 1.0.2-1build6 | amd64 |
| apt | 2.8.4ubuntu0.1 | amd64 |
| apt-utils | 2.8.4ubuntu0.1 | amd64 |
| at-spi2-common | 2.52.0-1build1 | all |
| at-spi2-core | 2.52.0-1build1 | amd64 |
| autoconf | 2.71-3 | all |
| automake | 1:1.16.5-1.3ubuntu1 | all |
| autotools-dev | 20220109.1 | all |
| avahi-daemon | 0.8-13ubuntu6.2 | amd64 |
| babeltrace | 1.5.11-3build3 | amd64 |
| base-files | 13ubuntu10.5 | amd64 |
| base-passwd | 3.6.3build1 | amd64 |
| bash | 5.2.21-2ubuntu4 | amd64 |
| bash-completion | 1:2.11-8 | all |
| bc | 1.07.1-3ubuntu4 | amd64 |
| binutils | 2.42-4ubuntu2.11 | amd64 |
| binutils-common | 2.42-4ubuntu2.11 | amd64 |
| binutils-x86-64-linux-gnu | 2.42-4ubuntu2.11 | amd64 |
| blt | 2.5.3+dfsg-7build1 | amd64 |
| brz | 3.3.5-6build2 | amd64 |
| bsdextrautils | 2.39.3-9ubuntu6.7 | amd64 |
| bsdutils | 1:2.39.3-9ubuntu6.7 | amd64 |
| build-essential | 12.10ubuntu1 | amd64 |
| byobu | 6.11-0ubuntu1.1 | all |
| bzip2 | 1.0.8-5.1ubuntu0.1 | amd64 |
| bzip2-doc | 1.0.8-5.1ubuntu0.1 | all |
| bzr | 2.7.0+bzr6622+brz | all |
| ca-certificates | 20261130ubuntu0.24.04.1 | all |
| ca-certificates-java | 20240118ubuntu0.24.04.2 | all |
| catch2 | 3.4.0-1build1 | amd64 |
| cloud-guest-utils | 0.33-1 | all |
| cloud-init | 26.1-0ubuntu1~24.04.1 | all |
| cmake | 3.28.3-1build7 | amd64 |
| cmake-data | 3.28.3-1build7 | all |
| command-not-found | 23.04.0 | all |
| console-setup | 1.226ubuntu1.1 | all |
| console-setup-linux | 1.226ubuntu1.1 | all |
| coreutils | 9.4-3ubuntu6.3 | amd64 |
| cpp | 4:13.2.0-7ubuntu1 | amd64 |
| cpp-13 | 13.3.0-6ubuntu2~24.04.1 | amd64 |
| cpp-13-x86-64-linux-gnu | 13.3.0-6ubuntu2~24.04.1 | amd64 |
| cpp-x86-64-linux-gnu | 4:13.2.0-7ubuntu1 | amd64 |
| cppcheck | 2.13.0-2ubuntu3 | amd64 |
| cron | 3.0pl1-184ubuntu2 | amd64 |
| cron-daemon-common | 3.0pl1-184ubuntu2 | all |
| curl | 8.5.0-2ubuntu10.16 | amd64 |
| dash | 0.5.12-6ubuntu5 | amd64 |
| dbus | 1.14.10-4ubuntu4.1 | amd64 |
| dbus-bin | 1.14.10-4ubuntu4.1 | amd64 |
| dbus-daemon | 1.14.10-4ubuntu4.1 | amd64 |
| dbus-session-bus-common | 1.14.10-4ubuntu4.1 | all |
| dbus-system-bus-common | 1.14.10-4ubuntu4.1 | all |
| dbus-user-session | 1.14.10-4ubuntu4.1 | amd64 |
| dbus-x11 | 1.14.10-4ubuntu4.1 | amd64 |
| dconf-gsettings-backend | 0.40.0-4ubuntu0.1 | amd64 |
| dconf-service | 0.40.0-4ubuntu0.1 | amd64 |
| debconf | 1.5.86ubuntu1 | all |
| debconf-i18n | 1.5.86ubuntu1 | all |
| debianutils | 5.17build1 | amd64 |
| default-jdk | 2:1.21-75+exp1 | amd64 |
| default-jdk-headless | 2:1.21-75+exp1 | amd64 |
| default-jre | 2:1.21-75+exp1 | amd64 |
| default-jre-headless | 2:1.21-75+exp1 | amd64 |
| default-libmysqlclient-dev | 1.1.0build1 | amd64 |
| dhcpcd-base | 1:10.0.6-1ubuntu3.2 | amd64 |
| diffutils | 1:3.10-1ubuntu0.1 | amd64 |
| dirmngr | 2.4.4-2ubuntu17.6 | amd64 |
| distro-info | 1.7build1 | amd64 |
| distro-info-data | 2026.10.12-0ubuntu0.24.04.1 | all |
| dmsetup | 2:1.02.185-3ubuntu3.2 | amd64 |
| docutils-common | 0.20.1+dfsg-3 | all |
| dpkg | 1.22.6ubuntu6.6 | amd64 |
| dpkg-dev | 1.22.6ubuntu6.6 | all |
| e2fsprogs | 1.47.0-2.4~exp1ubuntu4.1 | amd64 |
| e2fsprogs-l10n | 1.47.0-2.4~exp1ubuntu4.1 | all |
| eatmydata | 131-1ubuntu1 | all |
| ed | 1.20.1-1 | amd64 |
| eject | 2.39.3-9ubuntu6.7 | amd64 |
| ethtool | 1:6.7-1build1 | amd64 |
| fakeroot | 1.33-1 | amd64 |
| fdisk | 2.39.3-9ubuntu6.7 | amd64 |
| file | 1:5.45-3build1 | amd64 |
| findutils | 4.9.0-5build1 | amd64 |
| fontconfig | 2.15.0-1.1ubuntu2 | amd64 |
| fontconfig-config | 2.15.0-1.1ubuntu2 | amd64 |
| fonts-dejavu-core | 2.37-8 | all |
| fonts-dejavu-extra | 2.37-8 | all |
| fonts-dejavu-mono | 2.37-8 | all |
| fonts-liberation | 1:2.1.5-3 | all |
| fonts-liberation-sans-narrow | 1:1.07.6-4 | all |
| fonts-liberation2 | 1:2.1.5-3 | all |
| fonts-lyx | 2.4.0~RC3-1build4 | all |
| fonts-ubuntu | 0.869+git20240321-0ubuntu1 | all |
| fuse3 | 3.14.0-5build1 | amd64 |
| g++ | 4:13.2.0-7ubuntu1 | amd64 |
| g++-13 | 13.3.0-6ubuntu2~24.04.1 | amd64 |
| g++-13-x86-64-linux-gnu | 13.3.0-6ubuntu2~24.04.1 | amd64 |
| g++-x86-64-linux-gnu | 4:13.2.0-7ubuntu1 | amd64 |
| gawk | 1:5.2.1-2ubuntu0.1 | amd64 |
| gcc | 4:13.2.0-7ubuntu1 | amd64 |
| gcc-13 | 13.3.0-6ubuntu2~24.04.1 | amd64 |
| gcc-13-base | 13.3.0-6ubuntu2~24.04.1 | amd64 |
| gcc-13-x86-64-linux-gnu | 13.3.0-6ubuntu2~24.04.1 | amd64 |
| gcc-14-base | 14.2.0-4ubuntu2~24.04.1 | amd64 |
| gcc-x86-64-linux-gnu | 4:13.2.0-7ubuntu1 | amd64 |
| gdal-data | 3.8.4+dfsg-3ubuntu3 | all |
| gdal-plugins | 3.8.4+dfsg-3ubuntu3 | amd64 |
| gdisk | 1.0.10-1build1 | amd64 |
| geoclue-2.0 | 2.7.0-3ubuntu7 | amd64 |
| gettext-base | 0.21-14ubuntu2 | amd64 |
| gfortran | 4:13.2.0-7ubuntu1 | amd64 |
| gfortran-13 | 13.3.0-6ubuntu2~24.04.1 | amd64 |
| gfortran-13-x86-64-linux-gnu | 13.3.0-6ubuntu2~24.04.1 | amd64 |
| gfortran-x86-64-linux-gnu | 4:13.2.0-7ubuntu1 | amd64 |
| gir1.2-girepository-2.0 | 1.80.1-1 | amd64 |
| gir1.2-glib-2.0 | 2.80.0-6ubuntu3.10 | amd64 |
| gir1.2-ibus-1.0 | 1.5.29-2 | amd64 |
| gir1.2-packagekitglib-1.0 | 1.2.8-2ubuntu1.5 | amd64 |
| git | 1:2.43.0-1ubuntu7.5 | amd64 |
| git-man | 1:2.43.0-1ubuntu7.5 | all |
| glib-networking | 2.80.0-1build1 | amd64 |
| glib-networking-common | 2.80.0-1build1 | all |
| glib-networking-services | 2.80.0-1build1 | amd64 |
| gnupg | 2.4.4-2ubuntu17.6 | all |
| gnupg-l10n | 2.4.4-2ubuntu17.6 | all |
| gnupg-utils | 2.4.4-2ubuntu17.6 | amd64 |
| google-mock | 1.14.0-1 | amd64 |
| googletest | 1.14.0-1 | all |
| gpg | 2.4.4-2ubuntu17.6 | amd64 |
| gpg-agent | 2.4.4-2ubuntu17.6 | amd64 |
| gpg-wks-client | 2.4.4-2ubuntu17.6 | amd64 |
| gpgconf | 2.4.4-2ubuntu17.6 | amd64 |
| gpgsm | 2.4.4-2ubuntu17.6 | amd64 |
| gpgv | 2.4.4-2ubuntu17.6 | amd64 |
| graphviz | 2.42.2-9ubuntu0.1 | amd64 |
| grep | 3.11-4build1 | amd64 |
| groff-base | 1.23.0-3build2 | amd64 |
| gsettings-desktop-schemas | 46.1-0ubuntu1 | all |
| gstreamer1.0-plugins-base | 1.24.2-1ubuntu0.7 | amd64 |
| gtk-update-icon-cache | 3.24.41-4ubuntu1.3 | amd64 |
| gzip | 1.12-1ubuntu3.2 | amd64 |
| hdf5-helpers | 1.10.10+repack-3.1ubuntu4 | amd64 |
| hicolor-icon-theme | 0.17-2 | all |
| hostname | 3.23+nmu2ubuntu2 | amd64 |
| humanity-icon-theme | 0.6.16 | all |
| i965-va-driver | 2.4.1+dfsg1-1ubuntu0.2 | amd64 |
| ibverbs-providers | 50.0-2ubuntu0.2 | amd64 |
| icu-devtools | 74.2-1ubuntu3.3 | amd64 |
| iio-sensor-proxy | 3.5-1build2 | amd64 |
| info | 7.1-3build2 | amd64 |
| init | 1.66ubuntu1 | amd64 |
| init-system-helpers | 1.66ubuntu1 | all |
| install-info | 7.1-3build2 | amd64 |
| intel-media-va-driver | 24.1.0+dfsg1-1ubuntu0.2 | amd64 |
| iproute2 | 6.1.0-1ubuntu6.4 | amd64 |
| iputils-ping | 3:20240117-1ubuntu0.1 | amd64 |
| iso-codes | 4.16.0-1 | all |
| isympy-common | 1.12-7 | all |
| isympy3 | 1.12-7 | all |
| java-common | 0.75+exp1 | all |
| javascript-common | 11+nmu1 | all |
| kbd | 2.6.4-2ubuntu2 | amd64 |
| keyboard-configuration | 1.226ubuntu1.1 | all |
| keyboxd | 2.4.4-2ubuntu17.6 | amd64 |
| kmod | 31+20240202-2ubuntu7.2 | amd64 |
| krb5-locales | 1.20.1-6ubuntu2.12 | all |
| landscape-client | 24.02-0ubuntu5.7 | amd64 |
| landscape-common | 24.02-0ubuntu5.7 | amd64 |
| less | 590-2ubuntu2.1 | amd64 |
| libaacs0 | 0.11.1-2build1 | amd64 |
| libacl1 | 2.3.2-1build1.1 | amd64 |
| libacl1-dev | 2.3.2-1build1.1 | amd64 |
| libaec-dev | 1.1.2-1build1 | amd64 |
| libaec0 | 1.1.2-1build1 | amd64 |
| libalgorithm-diff-perl | 1.201-1 | all |
| libalgorithm-diff-xs-perl | 0.04-8build3 | amd64 |
| libalgorithm-merge-perl | 0.08-5 | all |
| libamd-comgr2 | 6.0+git20231212.4510c28+dfsg-3build2 | amd64 |
| libamd3 | 1:7.6.1+dfsg-1build1 | amd64 |
| libamdhip64-5 | 5.7.1-3 | amd64 |
| libann0 | 1.1.2+doc-9build1 | amd64 |
| libaom-dev | 3.8.2-2ubuntu0.2 | amd64 |
| libaom3 | 3.8.2-2ubuntu0.2 | amd64 |
| libapparmor1 | 4.0.1really4.0.1-0ubuntu0.24.04.7 | amd64 |
| libappstream5 | 1.0.2-1build6 | amd64 |
| libapr1t64 | 1.7.2-3.1ubuntu0.1 | amd64 |
| libaprutil1t64 | 1.6.3-1.1ubuntu7.1 | amd64 |
| libapt-pkg6.0t64 | 2.8.4ubuntu0.1 | amd64 |
| libarchive13t64 | 3.7.2-2ubuntu0.9 | amd64 |
| libargon2-1 | 0~20190702+dfsg-4build1 | amd64 |
| libarmadillo-dev | 1:12.6.7+dfsg-1build2 | amd64 |
| libarmadillo12 | 1:12.6.7+dfsg-1build2 | amd64 |
| libarpack2-dev | 3.9.1-1.1build2 | amd64 |
| libarpack2t64 | 3.9.1-1.1build2 | amd64 |
| libasan8 | 14.2.0-4ubuntu2~24.04.1 | amd64 |
| libasound2-data | 1.2.11-1ubuntu0.6 | all |
| libasound2-dev | 1.2.11-1ubuntu0.6 | amd64 |
| libasound2t64 | 1.2.11-1ubuntu0.6 | amd64 |
| libassimp-dev | 5.3.1+ds-2build1 | amd64 |
| libassimp5 | 5.3.1+ds-2build1 | amd64 |
| libassuan0 | 2.5.6-1build1 | amd64 |
| libasyncns0 | 0.8-6build4 | amd64 |
| libatk-bridge2.0-0t64 | 2.52.0-1build1 | amd64 |
| libatk-wrapper-java | 0.40.0-3build2 | all |
| libatk-wrapper-java-jni | 0.40.0-3build2 | amd64 |
| libatk1.0-0t64 | 2.52.0-1build1 | amd64 |
| libatm1t64 | 1:2.5.1-5.1build1 | amd64 |
| libatomic1 | 14.2.0-4ubuntu2~24.04.1 | amd64 |
| libatspi2.0-0t64 | 2.52.0-1build1 | amd64 |
| libattr1 | 1:2.5.2-1ubuntu0.1 | amd64 |
| libattr1-dev | 1:2.5.2-1ubuntu0.1 | amd64 |
| libaudit-common | 1:3.1.2-2.1build1.1 | all |
| libaudit1 | 1:3.1.2-2.1build1.1 | amd64 |
| libavahi-client3 | 0.8-13ubuntu6.2 | amd64 |
| libavahi-common-data | 0.8-13ubuntu6.2 | amd64 |
| libavahi-common3 | 0.8-13ubuntu6.2 | amd64 |
| libavahi-core7 | 0.8-13ubuntu6.2 | amd64 |
| libavahi-glib1 | 0.8-13ubuntu6.2 | amd64 |
| libavcodec-dev | 7:6.1.1-3ubuntu5 | amd64 |
| libavcodec60 | 7:6.1.1-3ubuntu5 | amd64 |
| libavformat-dev | 7:6.1.1-3ubuntu5 | amd64 |
| libavformat60 | 7:6.1.1-3ubuntu5 | amd64 |
| libavutil-dev | 7:6.1.1-3ubuntu5 | amd64 |
| libavutil58 | 7:6.1.1-3ubuntu5 | amd64 |
| libbabeltrace1 | 1.5.11-3build3 | amd64 |
| libbdplus0 | 0.2.0-3build1 | amd64 |
| libbinutils | 2.42-4ubuntu2.11 | amd64 |
| libblas-dev | 3.12.0-3build1.1 | amd64 |
| libblas3 | 3.12.0-3build1.1 | amd64 |
| libblkid-dev | 2.39.3-9ubuntu6.7 | amd64 |
| libblkid1 | 2.39.3-9ubuntu6.7 | amd64 |
| libblosc-dev | 1.21.5+ds-1build1 | amd64 |
| libblosc1 | 1.21.5+ds-1build1 | amd64 |
| libbluray2 | 1:1.3.4-1build1 | amd64 |
| libboost-all-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-atomic-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-atomic1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-atomic1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-chrono-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-chrono1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-chrono1.83.0t64 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-container-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-container1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-container1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-context-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-context1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-context1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-coroutine-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-coroutine1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-coroutine1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-date-time-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-date-time1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-date-time1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-exception-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-exception1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-fiber-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-fiber1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-fiber1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-filesystem-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-filesystem1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-filesystem1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-graph-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-graph-parallel-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-graph-parallel1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-graph-parallel1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-graph1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-graph1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-iostreams-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-iostreams1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-iostreams1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-json-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-json1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-json1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-locale-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-locale1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-locale1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-log-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-log1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-log1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-math-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-math1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-math1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-mpi-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-mpi-python-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-mpi-python1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-mpi-python1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-mpi1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-mpi1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-nowide-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-nowide1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-nowide1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-numpy-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-numpy1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-numpy1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-program-options-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-program-options1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-program-options1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-python-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-python1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-python1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-random-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-random1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-random1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-regex-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-regex1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-regex1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-serialization-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-serialization1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-serialization1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-stacktrace-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-stacktrace1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-stacktrace1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-system-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-system1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-system1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-test-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-test1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-test1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-thread-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-thread1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-thread1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-timer-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-timer1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-timer1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-tools-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-type-erasure-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-type-erasure1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-type-erasure1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-url-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-url1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-url1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-wave-dev | 1.83.0.1ubuntu2 | amd64 |
| libboost-wave1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost-wave1.83.0 | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost1.83-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libboost1.83-tools-dev | 1.83.0-2.1ubuntu3.3 | amd64 |
| libbpf1 | 1:1.3.0-2build2 | amd64 |
| libbrotli-dev | 1.1.0-2ubuntu0.1 | amd64 |
| libbrotli1 | 1.1.0-2ubuntu0.1 | amd64 |
| libbsd0 | 0.12.1-1build1.1 | amd64 |
| libbtf2 | 1:7.6.1+dfsg-1build1 | amd64 |
| libbullet-dev | 3.24+dfsg-2.1build1 | amd64 |
| libbullet3.24t64 | 3.24+dfsg-2.1build1 | amd64 |
| libbz2-1.0 | 1.0.8-5.1ubuntu0.1 | amd64 |
| libbz2-dev | 1.0.8-5.1ubuntu0.1 | amd64 |
| libc-bin | 2.39-0ubuntu8.12 | amd64 |
| libc-dev-bin | 2.39-0ubuntu8.12 | amd64 |
| libc-devtools | 2.39-0ubuntu8.12 | amd64 |
| libc6 | 2.39-0ubuntu8.12 | amd64 |
| libc6-dev | 2.39-0ubuntu8.12 | amd64 |
| libcaf-openmpi-3t64 | 2.10.2+ds-2.1build2 | amd64 |
| libcairo-gobject2 | 1.18.0-3build1 | amd64 |
| libcairo2 | 1.18.0-3build1 | amd64 |
| libcamd3 | 1:7.6.1+dfsg-1build1 | amd64 |
| libcap-ng0 | 0.8.4-2build2 | amd64 |
| libcap2 | 1:2.66-5ubuntu2.4 | amd64 |
| libcap2-bin | 1:2.66-5ubuntu2.4 | amd64 |
| libcbor0.10 | 0.10.2-1.2ubuntu2 | amd64 |
| libcc1-0 | 14.2.0-4ubuntu2~24.04.1 | amd64 |
| libccolamd3 | 1:7.6.1+dfsg-1build1 | amd64 |
| libcdparanoia0 | 3.10.2+debian-14build3 | amd64 |
| libcdt5 | 2.42.2-9ubuntu0.1 | amd64 |
| libcfitsio-dev | 4.3.1-1.1build2 | amd64 |
| libcfitsio-doc | 4.3.1-1.1build2 | all |
| libcfitsio10t64 | 4.3.1-1.1build2 | amd64 |
| libcgraph6 | 2.42.2-9ubuntu0.1 | amd64 |
| libcharls2 | 2.4.2-2build2 | amd64 |
| libcholmod5 | 1:7.6.1+dfsg-1build1 | amd64 |
| libchromaprint1 | 1.5.1-5 | amd64 |
| libcjson1 | 1.7.17-1 | amd64 |
| libclang1-15t64 | 1:15.0.7-14build3 | amd64 |
| libclang1-18 | 1:18.1.3-1ubuntu1 | amd64 |
| libcoarrays-dev | 2.10.2+ds-2.1build2 | amd64 |
| libcoarrays-openmpi-dev | 2.10.2+ds-2.1build2 | amd64 |
| libcodec2-1.2 | 1.2.0-2build1 | amd64 |
| libcolamd3 | 1:7.6.1+dfsg-1build1 | amd64 |
| libcolord2 | 1.4.7-1build2 | amd64 |
| libcom-err2 | 1.47.0-2.4~exp1ubuntu4.1 | amd64 |
| libconsole-bridge-dev | 1.0.1+dfsg2-3build1 | amd64 |
| libconsole-bridge1.0 | 1.0.1+dfsg2-3build1 | amd64 |
| libcrypt-dev | 1:4.4.36-4build1 | amd64 |
| libcrypt1 | 1:4.4.36-4build1 | amd64 |
| libcryptsetup12 | 2:2.7.0-1ubuntu4.2 | amd64 |
| libctf-nobfd0 | 2.42-4ubuntu2.11 | amd64 |
| libctf0 | 2.42-4ubuntu2.11 | amd64 |
| libcups2t64 | 2.4.7-1.2ubuntu7.14 | amd64 |
| libcurl3t64-gnutls | 8.5.0-2ubuntu10.16 | amd64 |
| libcurl4-openssl-dev | 8.5.0-2ubuntu10.16 | amd64 |
| libcurl4t64 | 8.5.0-2ubuntu10.16 | amd64 |
| libcxsparse4 | 1:7.6.1+dfsg-1build1 | amd64 |
| libdaemon0 | 0.14-7.1ubuntu4 | amd64 |
| libdatrie1 | 0.2.13-3build1 | amd64 |
| libdav1d-dev | 1.4.1-1build1 | amd64 |
| libdav1d7 | 1.4.1-1build1 | amd64 |
| libdb5.3t64 | 5.3.28+dfsg2-7 | amd64 |
| libdbus-1-3 | 1.14.10-4ubuntu4.1 | amd64 |
| libdbus-1-dev | 1.14.10-4ubuntu4.1 | amd64 |
| libdc1394-25 | 2.2.6-4build1 | amd64 |
| libdc1394-dev | 2.2.6-4build1 | amd64 |
| libdconf1 | 0.40.0-4ubuntu0.1 | amd64 |
| libde265-0 | 1.0.15-1ubuntu0.2 | amd64 |
| libde265-dev | 1.0.15-1ubuntu0.2 | amd64 |
| libdebconfclient0 | 0.271ubuntu3 | amd64 |
| libdecor-0-0 | 0.2.2-1build2 | amd64 |
| libdecor-0-dev | 0.2.2-1build2 | amd64 |
| libdecor-0-plugin-1-gtk | 0.2.2-1build2 | amd64 |
| libdeflate-dev | 1.19-1build1.1 | amd64 |
| libdeflate0 | 1.19-1build1.1 | amd64 |
| libdevmapper1.02.1 | 2:1.02.185-3ubuntu3.2 | amd64 |
| libdouble-conversion-dev | 3.3.0-1build1 | amd64 |
| libdouble-conversion3 | 3.3.0-1build1 | amd64 |
| libdpkg-perl | 1.22.6ubuntu6.6 | all |
| libdraco8 | 1.5.6+dfsg-3build1 | amd64 |
| libdrm-amdgpu1 | 2.4.125-1ubuntu0.1~24.04.2 | amd64 |
| libdrm-common | 2.4.125-1ubuntu0.1~24.04.2 | all |
| libdrm-dev | 2.4.125-1ubuntu0.1~24.04.2 | amd64 |
| libdrm-intel1 | 2.4.125-1ubuntu0.1~24.04.2 | amd64 |
| libdrm-nouveau2 | 2.4.125-1ubuntu0.1~24.04.2 | amd64 |
| libdrm-radeon1 | 2.4.125-1ubuntu0.1~24.04.2 | amd64 |
| libdrm2 | 2.4.125-1ubuntu0.1~24.04.2 | amd64 |
| libduktape207 | 2.7.0+tests-0ubuntu3 | amd64 |
| libdw1t64 | 0.190-1.1ubuntu0.2 | amd64 |
| libeatmydata1 | 131-1ubuntu1 | amd64 |
| libedit2 | 3.1-20230828-1build1 | amd64 |
| libegl-dev | 1.7.0-1build1 | amd64 |
| libegl-mesa0 | 25.2.8-0ubuntu0.24.04.5 | amd64 |
| libegl1 | 1.7.0-1build1 | amd64 |
| libeigen3-dev | 3.4.0-4build0.1 | all |
| libelf1t64 | 0.190-1.1ubuntu0.2 | amd64 |
| libepoxy0 | 1.5.10-1build1 | amd64 |
| liberror-perl | 0.17029-2 | all |
| libestr0 | 0.1.11-1build1 | amd64 |
| libevdev2 | 1.13.1+dfsg-1build1 | amd64 |
| libevent-2.1-7t64 | 2.1.12-stable-9ubuntu2.3 | amd64 |
| libevent-core-2.1-7t64 | 2.1.12-stable-9ubuntu2.3 | amd64 |
| libevent-dev | 2.1.12-stable-9ubuntu2.3 | amd64 |
| libevent-extra-2.1-7t64 | 2.1.12-stable-9ubuntu2.3 | amd64 |
| libevent-openssl-2.1-7t64 | 2.1.12-stable-9ubuntu2.3 | amd64 |
| libevent-pthreads-2.1-7t64 | 2.1.12-stable-9ubuntu2.3 | amd64 |
| libexif-dev | 0.6.24-1ubuntu0.24.04.1 | amd64 |
| libexif-doc | 0.6.24-1ubuntu0.24.04.1 | all |
| libexif12 | 0.6.24-1ubuntu0.24.04.1 | amd64 |
| libexpat1 | 2.6.1-2ubuntu0.9 | amd64 |
| libexpat1-dev | 2.6.1-2ubuntu0.9 | amd64 |
| libext2fs2t64 | 1.47.0-2.4~exp1ubuntu4.1 | amd64 |
| libfabric1 | 1.17.0-3build2 | amd64 |
| libfakeroot | 1.33-1 | amd64 |
| libfastjson4 | 1.2304.0-1build1 | amd64 |
| libfdisk1 | 2.39.3-9ubuntu6.7 | amd64 |
| libffi-dev | 3.4.6-1build1 | amd64 |
| libffi8 | 3.4.6-1build1 | amd64 |
| libfido2-1 | 1.14.0-1build3 | amd64 |
| libfile-fcntllock-perl | 0.22-4ubuntu5 | amd64 |
| libflac12t64 | 1.4.3+ds-2.1ubuntu2 | amd64 |
| libflann-dev | 1.9.2+dfsg-2build1 | amd64 |
| libflann1.9 | 1.9.2+dfsg-2build1 | amd64 |
| libfmt-dev | 9.1.0+ds1-2 | amd64 |
| libfmt9 | 9.1.0+ds1-2 | amd64 |
| libfontconfig-dev | 2.15.0-1.1ubuntu2 | amd64 |
| libfontconfig1 | 2.15.0-1.1ubuntu2 | amd64 |
| libfontconfig1-dev | 2.15.0-1.1ubuntu2 | amd64 |
| libfreetype-dev | 2.13.2+dfsg-1ubuntu0.2 | amd64 |
| libfreetype6 | 2.13.2+dfsg-1ubuntu0.2 | amd64 |
| libfreexl-dev | 2.0.0-1build2 | amd64 |
| libfreexl1 | 2.0.0-1build2 | amd64 |
| libfribidi0 | 1.0.13-3build1 | amd64 |
| libfuse3-3 | 3.14.0-5build1 | amd64 |
| libfyba-dev | 4.1.1-11build1 | amd64 |
| libfyba0t64 | 4.1.1-11build1 | amd64 |
| libgbm-dev | 25.2.8-0ubuntu0.24.04.5 | amd64 |
| libgbm1 | 25.2.8-0ubuntu0.24.04.5 | amd64 |
| libgcc-13-dev | 13.3.0-6ubuntu2~24.04.1 | amd64 |
| libgcc-s1 | 14.2.0-4ubuntu2~24.04.1 | amd64 |
| libgcrypt20 | 1.10.3-2ubuntu0.2 | amd64 |
| libgd3 | 2.3.3-9ubuntu5 | amd64 |
| libgdal-dev | 3.8.4+dfsg-3ubuntu3 | amd64 |
| libgdal34t64 | 3.8.4+dfsg-3ubuntu3 | amd64 |
| libgdbm-compat4t64 | 1.23-5.1build1 | amd64 |
| libgdbm6t64 | 1.23-5.1build1 | amd64 |
| libgdcm-dev | 3.0.22-2.1ubuntu1 | amd64 |
| libgdcm3.0t64 | 3.0.22-2.1ubuntu1 | amd64 |
| libgdk-pixbuf-2.0-0 | 2.42.10+dfsg-3ubuntu3.3 | amd64 |
| libgdk-pixbuf2.0-bin | 2.42.10+dfsg-3ubuntu3.3 | amd64 |
| libgdk-pixbuf2.0-common | 2.42.10+dfsg-3ubuntu3.3 | all |
| libgeos-c1t64 | 3.12.1-3build1 | amd64 |
| libgeos-dev | 3.12.1-3build1 | amd64 |
| libgeos3.12.1t64 | 3.12.1-3build1 | amd64 |
| libgeotiff-dev | 1.7.1-5build1 | amd64 |
| libgeotiff5 | 1.7.1-5build1 | amd64 |
| libgfortran-13-dev | 13.3.0-6ubuntu2~24.04.1 | amd64 |
| libgfortran5 | 14.2.0-4ubuntu2~24.04.1 | amd64 |
| libgif-dev | 5.2.2-1ubuntu1.2 | amd64 |
| libgif7 | 5.2.2-1ubuntu1.2 | amd64 |
| libgirepository-1.0-1 | 1.80.1-1 | amd64 |
| libgirepository-2.0-0 | 2.80.0-6ubuntu3.10 | amd64 |
| libgl-dev | 1.7.0-1build1 | amd64 |
| libgl1 | 1.7.0-1build1 | amd64 |
| libgl1-mesa-dev | 25.2.8-0ubuntu0.24.04.5 | amd64 |
| libgl1-mesa-dri | 25.2.8-0ubuntu0.24.04.5 | amd64 |
| libgl2ps-dev | 1.4.2+dfsg1-2build1 | amd64 |
| libgl2ps1.4 | 1.4.2+dfsg1-2build1 | amd64 |
| libgles-dev | 1.7.0-1build1 | amd64 |
| libgles1 | 1.7.0-1build1 | amd64 |
| libgles2 | 1.7.0-1build1 | amd64 |
| libglew-dev | 2.2.0-4build1 | amd64 |
| libglew2.2 | 2.2.0-4build1 | amd64 |
| libglib2.0-0t64 | 2.80.0-6ubuntu3.10 | amd64 |
| libglib2.0-bin | 2.80.0-6ubuntu3.10 | amd64 |
| libglib2.0-data | 2.80.0-6ubuntu3.10 | all |
| libglib2.0-dev | 2.80.0-6ubuntu3.10 | amd64 |
| libglib2.0-dev-bin | 2.80.0-6ubuntu3.10 | amd64 |
| libglu1-mesa | 9.0.2-1.1build1 | amd64 |
| libglu1-mesa-dev | 9.0.2-1.1build1 | amd64 |
| libglut3.12 | 3.4.0-1build1 | amd64 |
| libglvnd-core-dev | 1.7.0-1build1 | amd64 |
| libglvnd-dev | 1.7.0-1build1 | amd64 |
| libglvnd0 | 1.7.0-1build1 | amd64 |
| libglx-dev | 1.7.0-1build1 | amd64 |
| libglx-mesa0 | 25.2.8-0ubuntu0.24.04.5 | amd64 |
| libglx0 | 1.7.0-1build1 | amd64 |
| libgme0 | 0.6.3-7build1 | amd64 |
| libgmp10 | 2:6.3.0+dfsg-2ubuntu6.1 | amd64 |
| libgnutls30t64 | 3.8.3-1.1ubuntu3.6 | amd64 |
| libgomp1 | 14.2.0-4ubuntu2~24.04.1 | amd64 |
| libgpg-error-l10n | 1.47-3build2.1 | all |
| libgpg-error0 | 1.47-3build2.1 | amd64 |
| libgpgme11t64 | 1.18.0-4.1ubuntu4.1 | amd64 |
| libgphoto2-6t64 | 2.5.31-2.1ubuntu1.2 | amd64 |
| libgphoto2-dev | 2.5.31-2.1ubuntu1.2 | amd64 |
| libgphoto2-l10n | 2.5.31-2.1ubuntu1.2 | all |
| libgphoto2-port12t64 | 2.5.31-2.1ubuntu1.2 | amd64 |
| libgpm2 | 1.20.7-11 | amd64 |
| libgprofng0 | 2.42-4ubuntu2.11 | amd64 |
| libgraphblas-dev | 7.4.0+dfsg-1build1 | amd64 |
| libgraphblas7 | 7.4.0+dfsg-1build1 | amd64 |
| libgraphite2-3 | 1.3.14-2ubuntu0.24.04.1 | amd64 |
| libgsm1 | 1.0.22-1build1 | amd64 |
| libgssapi-krb5-2 | 1.20.1-6ubuntu2.12 | amd64 |
| libgstreamer-plugins-base1.0-0 | 1.24.2-1ubuntu0.7 | amd64 |
| libgstreamer1.0-0 | 1.24.2-1ubuntu0.2 | amd64 |
| libgtest-dev | 1.14.0-1 | amd64 |
| libgtk-3-0t64 | 3.24.41-4ubuntu1.3 | amd64 |
| libgtk-3-bin | 3.24.41-4ubuntu1.3 | amd64 |
| libgtk-3-common | 3.24.41-4ubuntu1.3 | all |
| libgts-0.7-5t64 | 0.7.6+darcs121130-5.2build1 | amd64 |
| libgts-bin | 0.7.6+darcs121130-5.2build1 | amd64 |
| libgudev-1.0-0 | 1:238-5ubuntu1 | amd64 |
| libgvc6 | 2.42.2-9ubuntu0.1 | amd64 |
| libgvpr2 | 2.42.2-9ubuntu0.1 | amd64 |
| libharfbuzz0b | 8.3.0-2ubuntu0.1 | amd64 |
| libhdf4-0-alt | 4.2.16-4build1 | amd64 |
| libhdf4-alt-dev | 4.2.16-4build1 | amd64 |
| libhdf5-103-1t64 | 1.10.10+repack-3.1ubuntu4 | amd64 |
| libhdf5-cpp-103-1t64 | 1.10.10+repack-3.1ubuntu4 | amd64 |
| libhdf5-dev | 1.10.10+repack-3.1ubuntu4 | amd64 |
| libhdf5-fortran-102t64 | 1.10.10+repack-3.1ubuntu4 | amd64 |
| libhdf5-hl-100t64 | 1.10.10+repack-3.1ubuntu4 | amd64 |
| libhdf5-hl-cpp-100t64 | 1.10.10+repack-3.1ubuntu4 | amd64 |
| libhdf5-hl-fortran-100t64 | 1.10.10+repack-3.1ubuntu4 | amd64 |
| libhdf5-mpi-dev | 1.10.10+repack-3.1ubuntu4 | amd64 |
| libhdf5-openmpi-103-1t64 | 1.10.10+repack-3.1ubuntu4 | amd64 |
| libhdf5-openmpi-cpp-103-1t64 | 1.10.10+repack-3.1ubuntu4 | amd64 |
| libhdf5-openmpi-dev | 1.10.10+repack-3.1ubuntu4 | amd64 |
| libhdf5-openmpi-fortran-102t64 | 1.10.10+repack-3.1ubuntu4 | amd64 |
| libhdf5-openmpi-hl-100t64 | 1.10.10+repack-3.1ubuntu4 | amd64 |
| libhdf5-openmpi-hl-cpp-100t64 | 1.10.10+repack-3.1ubuntu4 | amd64 |
| libhdf5-openmpi-hl-fortran-100t64 | 1.10.10+repack-3.1ubuntu4 | amd64 |
| libheif-dev | 1.17.6-1ubuntu4.10 | amd64 |
| libheif-plugin-aomdec | 1.17.6-1ubuntu4.10 | amd64 |
| libheif-plugin-aomenc | 1.17.6-1ubuntu4.10 | amd64 |
| libheif1 | 1.17.6-1ubuntu4.10 | amd64 |
| libhogweed6t64 | 3.9.1-2.2build1.1 | amd64 |
| libhsa-runtime64-1 | 5.7.1-2build1 | amd64 |
| libhsakmt1 | 5.7.0-1build1 | amd64 |
| libhwasan0 | 14.2.0-4ubuntu2~24.04.1 | amd64 |
| libhwloc-dev | 2.10.0-1build1 | amd64 |
| libhwloc-plugins | 2.10.0-1build1 | amd64 |
| libhwloc15 | 2.10.0-1build1 | amd64 |
| libhwy1t64 | 1.0.7-8.1build1 | amd64 |
| libhyphen0 | 2.8.8-7build3 | amd64 |
| libibus-1.0-5 | 1.5.29-2 | amd64 |
| libibus-1.0-dev | 1.5.29-2 | amd64 |
| libibverbs-dev | 50.0-2ubuntu0.2 | amd64 |
| libibverbs1 | 50.0-2ubuntu0.2 | amd64 |
| libice-dev | 2:1.0.10-1build3 | amd64 |
| libice6 | 2:1.0.10-1build3 | amd64 |
| libicu-dev | 74.2-1ubuntu3.3 | amd64 |
| libicu74 | 74.2-1ubuntu3.3 | amd64 |
| libidn2-0 | 2.3.7-2build1.1 | amd64 |
| libigdgmm12 | 22.3.17+ds1-1ubuntu1 | amd64 |
| libimagequant0 | 2.18.0-1build1 | amd64 |
| libimath-3-1-29t64 | 3.1.9-3.1ubuntu2 | amd64 |
| libimath-dev | 3.1.9-3.1ubuntu2 | amd64 |
| libinput-bin | 1.25.0-1ubuntu3.7 | amd64 |
| libinput10 | 1.25.0-1ubuntu3.7 | amd64 |
| libisl23 | 0.26-3build1.1 | amd64 |
| libitm1 | 14.2.0-4ubuntu2~24.04.1 | amd64 |
| libjansson4 | 2.14-2build2 | amd64 |
| libjbig-dev | 2.1-6.1ubuntu2 | amd64 |
| libjbig0 | 2.1-6.1ubuntu2 | amd64 |
| libjpeg-dev | 8c-2ubuntu11 | amd64 |
| libjpeg-turbo8 | 2.1.5-2ubuntu2 | amd64 |
| libjpeg-turbo8-dev | 2.1.5-2ubuntu2 | amd64 |
| libjpeg8 | 8c-2ubuntu11 | amd64 |
| libjpeg8-dev | 8c-2ubuntu11 | amd64 |
| libjs-jquery | 3.6.1+dfsg+~3.5.14-1 | all |
| libjs-jquery-hotkeys | 0~20130707+git2d51e3a9+dfsg-2ubuntu2 | all |
| libjs-jquery-isonscreen | 1.2.0-1.1 | all |
| libjs-jquery-metadata | 12-4 | all |
| libjs-jquery-tablesorter | 1:2.31.3+dfsg1-3 | all |
| libjs-jquery-throttle-debounce | 1.1+dfsg.1-2 | all |
| libjs-jquery-ui | 1.13.2+dfsg-1 | all |
| libjs-sphinxdoc | 7.2.6-6 | all |
| libjs-underscore | 1.13.4~dfsg+~1.11.4-3 | all |
| libjson-c-dev | 0.17-1build1 | amd64 |
| libjson-c5 | 0.17-1build1 | amd64 |
| libjson-glib-1.0-0 | 1.8.0-2build2 | amd64 |
| libjson-glib-1.0-common | 1.8.0-2build2 | all |
| libjsoncpp-dev | 1.9.5-6build1 | amd64 |
| libjsoncpp25 | 1.9.5-6build1 | amd64 |
| libjxl0.7 | 0.7.0-10.2ubuntu6.1 | amd64 |
| libk5crypto3 | 1.20.1-6ubuntu2.12 | amd64 |
| libkeyutils1 | 1.6.3-3build1 | amd64 |
| libklu2 | 1:7.6.1+dfsg-1build1 | amd64 |
| libkml-dev | 1.3.0-12build1 | amd64 |
| libkmlbase1t64 | 1.3.0-12build1 | amd64 |
| libkmlconvenience1t64 | 1.3.0-12build1 | amd64 |
| libkmldom1t64 | 1.3.0-12build1 | amd64 |
| libkmlengine1t64 | 1.3.0-12build1 | amd64 |
| libkmlregionator1t64 | 1.3.0-12build1 | amd64 |
| libkmlxsd1t64 | 1.3.0-12build1 | amd64 |
| libkmod2 | 31+20240202-2ubuntu7.2 | amd64 |
| libkrb5-3 | 1.20.1-6ubuntu2.12 | amd64 |
| libkrb5support0 | 1.20.1-6ubuntu2.12 | amd64 |
| libksba8 | 1.6.6-1build1 | amd64 |
| liblab-gamut1 | 2.42.2-9ubuntu0.1 | amd64 |
| liblapack-dev | 3.12.0-3build1.1 | amd64 |
| liblapack3 | 3.12.0-3build1.1 | amd64 |
| liblbfgsb0 | 3.0+dfsg.4-1build1 | amd64 |
| liblcms2-2 | 2.14-2ubuntu0.1 | amd64 |
| libldap-common | 2.6.10+dfsg-0ubuntu0.24.04.1 | all |
| libldap2 | 2.6.10+dfsg-0ubuntu0.24.04.1 | amd64 |
| libldl3 | 1:7.6.1+dfsg-1build1 | amd64 |
| liblept5 | 1.82.0-3build4 | amd64 |
| liblerc-dev | 4.0.0+ds-4ubuntu2 | amd64 |
| liblerc4 | 4.0.0+ds-4ubuntu2 | amd64 |
| libllvm15t64 | 1:15.0.7-14build3 | amd64 |
| libllvm17t64 | 1:17.0.6-9ubuntu1 | amd64 |
| libllvm18 | 1:18.1.3-1ubuntu1 | amd64 |
| libllvm20 | 1:20.1.2-0ubuntu1~24.04.3 | amd64 |
| liblocale-gettext-perl | 1.07-6ubuntu5 | amd64 |
| liblsan0 | 14.2.0-4ubuntu2~24.04.1 | amd64 |
| libltdl-dev | 2.4.7-7build1 | amd64 |
| libltdl7 | 2.4.7-7build1 | amd64 |
| liblttng-ctl0t64 | 2.13.11-2.1build4 | amd64 |
| liblttng-ust-common1t64 | 2.13.7-1.1ubuntu2 | amd64 |
| liblttng-ust-ctl5t64 | 2.13.7-1.1ubuntu2 | amd64 |
| liblttng-ust-dev | 2.13.7-1.1ubuntu2 | amd64 |
| liblttng-ust-python-agent1t64 | 2.13.7-1.1ubuntu2 | amd64 |
| liblttng-ust1t64 | 2.13.7-1.1ubuntu2 | amd64 |
| liblz4-1 | 1.9.4-1build1.1 | amd64 |
| liblz4-dev | 1.9.4-1build1.1 | amd64 |
| liblzma-dev | 5.6.1+really5.4.5-1ubuntu0.4 | amd64 |
| liblzma5 | 5.6.1+really5.4.5-1ubuntu0.4 | amd64 |
| liblzo2-2 | 2.10-2build4 | amd64 |
| libmagic-mgc | 1:5.45-3build1 | amd64 |
| libmagic1t64 | 1:5.45-3build1 | amd64 |
| libmbedcrypto7t64 | 2.28.8-1 | amd64 |
| libmbim-glib4 | 1.31.2-0ubuntu3.1 | amd64 |
| libmbim-proxy | 1.31.2-0ubuntu3.1 | amd64 |
| libmbim-utils | 1.31.2-0ubuntu3.1 | amd64 |
| libmd0 | 1.1.0-2build1.1 | amd64 |
| libmd4c0 | 0.4.8-1build1 | amd64 |
| libminizip-dev | 1:1.3.dfsg-3.1ubuntu2.3 | amd64 |
| libminizip1t64 | 1:1.3.dfsg-3.1ubuntu2.3 | amd64 |
| libmm-glib0 | 1.23.4-0ubuntu2 | amd64 |
| libmnl0 | 1.0.5-2build1 | amd64 |
| libmount-dev | 2.39.3-9ubuntu6.7 | amd64 |
| libmount1 | 2.39.3-9ubuntu6.7 | amd64 |
| libmp3lame0 | 3.100-6build1 | amd64 |
| libmpc3 | 1.3.1-1build1.1 | amd64 |
| libmpfr6 | 4.2.1-1build1.1 | amd64 |
| libmpg123-0t64 | 1.32.5-1ubuntu1.1 | amd64 |
| libmtdev1t64 | 1.1.6-1.1build1 | amd64 |
| libmunge2 | 0.5.15-4ubuntu0.1 | amd64 |
| libmysqlclient-dev | 8.0.46-0ubuntu0.24.04.6 | amd64 |
| libmysqlclient21 | 8.0.46-0ubuntu0.24.04.6 | amd64 |
| libncursesw6 | 6.4+20240113-1ubuntu2.2 | amd64 |
| libnetcdf-dev | 1:4.9.2-5ubuntu4 | amd64 |
| libnetcdf19t64 | 1:4.9.2-5ubuntu4 | amd64 |
| libnetplan1 | 1.1.2-8ubuntu1~24.04.2 | amd64 |
| libnettle8t64 | 3.9.1-2.2build1.1 | amd64 |
| libnewt0.52 | 0.52.24-2ubuntu2 | amd64 |
| libnghttp2-14 | 1.59.0-1ubuntu0.5 | amd64 |
| libnl-3-200 | 3.7.0-0.3build1.1 | amd64 |
| libnl-3-dev | 3.7.0-0.3build1.1 | amd64 |
| libnl-genl-3-200 | 3.7.0-0.3build1.1 | amd64 |
| libnl-route-3-200 | 3.7.0-0.3build1.1 | amd64 |
| libnl-route-3-dev | 3.7.0-0.3build1.1 | amd64 |
| libnorm1t64 | 1.5.9+dfsg-3.1build1 | amd64 |
| libnotify4 | 0.8.3-1build2 | amd64 |
| libnpth0t64 | 1.6-3.1build1 | amd64 |
| libnspr4 | 2:4.35-1.1build1 | amd64 |
| libnss-mdns | 0.15.1-4build1 | amd64 |
| libnss-systemd | 255.4-1ubuntu8.19 | amd64 |
| libnss3 | 2:3.98-1ubuntu0.3 | amd64 |
| libnuma-dev | 2.0.18-1ubuntu0.24.04.1 | amd64 |
| libnuma1 | 2.0.18-1ubuntu0.24.04.1 | amd64 |
| liboctomap-dev | 1.9.7+dfsg-3.1build3 | amd64 |
| liboctomap1.9t64 | 1.9.7+dfsg-3.1build3 | amd64 |
| libodbc2 | 2.3.12-1ubuntu0.24.04.1 | amd64 |
| libodbccr2 | 2.3.12-1ubuntu0.24.04.1 | amd64 |
| libodbcinst2 | 2.3.12-1ubuntu0.24.04.1 | amd64 |
| libogdi-dev | 4.1.1+ds-3build1 | amd64 |
| libogdi4.1 | 4.1.1+ds-3build1 | amd64 |
| libogg-dev | 1.3.5-3build1 | amd64 |
| libogg0 | 1.3.5-3build1 | amd64 |
| libopencv-calib3d-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-calib3d406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-contrib-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-contrib406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-core-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-core406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-dnn-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-dnn406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-features2d-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-features2d406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-flann-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-flann406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-highgui-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-highgui406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-imgcodecs-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-imgcodecs406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-imgproc-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-imgproc406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-java | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-ml-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-ml406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-objdetect-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-objdetect406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-photo-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-photo406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-shape-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-shape406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-stitching-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-stitching406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-superres-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-superres406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-video-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-video406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-videoio-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-videoio406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-videostab-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-videostab406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-viz-dev | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv-viz406t64 | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopencv406-jni | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| libopenexr-3-1-30 | 3.1.5-5.1build3 | amd64 |
| libopenexr-dev | 3.1.5-5.1build3 | amd64 |
| libopengl-dev | 1.7.0-1build1 | amd64 |
| libopengl0 | 1.7.0-1build1 | amd64 |
| libopenjp2-7 | 2.5.0-2ubuntu0.6 | amd64 |
| libopenjp2-7-dev | 2.5.0-2ubuntu0.6 | amd64 |
| libopenmpi-dev | 4.1.6-7ubuntu2 | amd64 |
| libopenmpi3t64 | 4.1.6-7ubuntu2 | amd64 |
| libopenmpt0t64 | 0.7.3-1.1build3 | amd64 |
| libopenni-dev | 1.5.4.0+dfsg-7.1build1 | amd64 |
| libopenni-sensor-pointclouds0 | 5.1.0.41.11-1build2 | amd64 |
| libopenni0t64 | 1.5.4.0+dfsg-7.1build1 | amd64 |
| libopenni2-0 | 2.2.0.33+dfsg-18 | amd64 |
| libopenni2-dev | 2.2.0.33+dfsg-18 | amd64 |
| libopus0 | 1.4-1build1 | amd64 |
| liborc-0.4-0t64 | 1:0.4.38-1ubuntu0.1 | amd64 |
| liborocos-kdl-dev | 1.5.1-4build1 | amd64 |
| liborocos-kdl1.5 | 1.5.1-4build1 | amd64 |
| libp11-kit0 | 0.25.3-4ubuntu2.2 | amd64 |
| libpackagekit-glib2-18 | 1.2.8-2ubuntu1.5 | amd64 |
| libpam-cap | 1:2.66-5ubuntu2.4 | amd64 |
| libpam-modules | 1.5.3-5ubuntu5.7 | amd64 |
| libpam-modules-bin | 1.5.3-5ubuntu5.7 | amd64 |
| libpam-runtime | 1.5.3-5ubuntu5.7 | all |
| libpam-systemd | 255.4-1ubuntu8.19 | amd64 |
| libpam0g | 1.5.3-5ubuntu5.7 | amd64 |
| libpango-1.0-0 | 1.52.1+ds-1build1 | amd64 |
| libpangocairo-1.0-0 | 1.52.1+ds-1build1 | amd64 |
| libpangoft2-1.0-0 | 1.52.1+ds-1build1 | amd64 |
| libpaper-utils | 1.1.29build1 | amd64 |
| libpaper1 | 1.1.29build1 | amd64 |
| libparu0 | 1:7.6.1+dfsg-1build1 | amd64 |
| libpathplan4 | 2.42.2-9ubuntu0.1 | amd64 |
| libpcap0.8t64 | 1.10.4-4.1ubuntu3.2 | amd64 |
| libpciaccess-dev | 0.17-3ubuntu0.24.04.3 | amd64 |
| libpciaccess0 | 0.17-3ubuntu0.24.04.3 | amd64 |
| libpcl-apps1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-common1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-dev | 1.14.0+dfsg-1 | amd64 |
| libpcl-features1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-filters1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-io1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-kdtree1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-keypoints1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-ml1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-octree1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-outofcore1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-people1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-recognition1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-registration1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-sample-consensus1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-search1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-segmentation1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-stereo1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-surface1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-tracking1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcl-visualization1.14 | 1.14.0+dfsg-1 | amd64 |
| libpcre2-16-0 | 10.42-4ubuntu2.2 | amd64 |
| libpcre2-32-0 | 10.42-4ubuntu2.2 | amd64 |
| libpcre2-8-0 | 10.42-4ubuntu2.2 | amd64 |
| libpcre2-dev | 10.42-4ubuntu2.2 | amd64 |
| libpcre2-posix3 | 10.42-4ubuntu2.2 | amd64 |
| libpcsclite1 | 2.0.3-1build1 | amd64 |
| libperl5.38t64 | 5.38.2-3.2ubuntu0.7 | amd64 |
| libpgm-5.3-0t64 | 5.3.128~dfsg-2.1build1 | amd64 |
| libpipeline1 | 1.5.7-2 | amd64 |
| libpixman-1-0 | 0.42.2-1build1 | amd64 |
| libpkgconf3 | 1.8.1-2build1 | amd64 |
| libpmix-dev | 5.0.1-4.1build1 | amd64 |
| libpmix2t64 | 5.0.1-4.1build1 | amd64 |
| libpng-dev | 1.6.43-5ubuntu0.7 | amd64 |
| libpng-tools | 1.6.43-5ubuntu0.7 | amd64 |
| libpng16-16t64 | 1.6.43-5ubuntu0.7 | amd64 |
| libpolkit-agent-1-0 | 124-2ubuntu1.24.04.4 | amd64 |
| libpolkit-gobject-1-0 | 124-2ubuntu1.24.04.4 | amd64 |
| libpoppler-dev | 24.02.0-1ubuntu9.11 | amd64 |
| libpoppler-private-dev | 24.02.0-1ubuntu9.11 | amd64 |
| libpoppler134 | 24.02.0-1ubuntu9.11 | amd64 |
| libpopt0 | 1.19+dfsg-1build1 | amd64 |
| libpq-dev | 16.16-0ubuntu0.24.04.1 | amd64 |
| libpq5 | 16.16-0ubuntu0.24.04.1 | amd64 |
| libproc2-0 | 2:4.0.4-4ubuntu3.3 | amd64 |
| libproj-dev | 9.4.0-1build2 | amd64 |
| libproj25 | 9.4.0-1build2 | amd64 |
| libprotobuf32t64 | 3.21.12-8.2ubuntu0.4 | amd64 |
| libproxy1v5 | 0.5.4-4build1 | amd64 |
| libpsl5t64 | 0.21.2-1.1build1 | amd64 |
| libpsm-infinipath1 | 3.3+20.604758e7-6.3build1 | amd64 |
| libpsm2-2 | 11.2.185-2build1 | amd64 |
| libpthread-stubs0-dev | 0.4-1build3 | amd64 |
| libpugixml-dev | 1.14-0.1build1 | amd64 |
| libpugixml1v5 | 1.14-0.1build1 | amd64 |
| libpulse-dev | 1:16.1+dfsg1-2ubuntu10.1 | amd64 |
| libpulse-mainloop-glib0 | 1:16.1+dfsg1-2ubuntu10.1 | amd64 |
| libpulse0 | 1:16.1+dfsg1-2ubuntu10.1 | amd64 |
| libpyside2-dev | 5.15.13-1 | amd64 |
| libpyside2-py3-5.15t64 | 5.15.13-1 | amd64 |
| libpython3-dev | 3.12.3-0ubuntu2.1 | amd64 |
| libpython3-stdlib | 3.12.3-0ubuntu2.1 | amd64 |
| libpython3.12-dev | 3.12.3-1ubuntu0.18 | amd64 |
| libpython3.12-minimal | 3.12.3-1ubuntu0.18 | amd64 |
| libpython3.12-stdlib | 3.12.3-1ubuntu0.18 | amd64 |
| libpython3.12t64 | 3.12.3-1ubuntu0.18 | amd64 |
| libqhull-dev | 2020.2-6build1 | amd64 |
| libqhull-r8.0 | 2020.2-6build1 | amd64 |
| libqhull8.0 | 2020.2-6build1 | amd64 |
| libqhullcpp8.0 | 2020.2-6build1 | amd64 |
| libqmi-glib5 | 1.35.2-0ubuntu2 | amd64 |
| libqmi-proxy | 1.35.2-0ubuntu2 | amd64 |
| libqmi-utils | 1.35.2-0ubuntu2 | amd64 |
| libqrtr-glib0 | 1.2.2-1ubuntu4 | amd64 |
| libqt5concurrent5t64 | 5.15.13+dfsg-1ubuntu1 | amd64 |
| libqt5core5t64 | 5.15.13+dfsg-1ubuntu1 | amd64 |
| libqt5dbus5t64 | 5.15.13+dfsg-1ubuntu1 | amd64 |
| libqt5designer5 | 5.15.13-1 | amd64 |
| libqt5designercomponents5 | 5.15.13-1 | amd64 |
| libqt5gui5t64 | 5.15.13+dfsg-1ubuntu1 | amd64 |
| libqt5help5 | 5.15.13-1 | amd64 |
| libqt5network5t64 | 5.15.13+dfsg-1ubuntu1 | amd64 |
| libqt5opengl5-dev | 5.15.13+dfsg-1ubuntu1 | amd64 |
| libqt5opengl5t64 | 5.15.13+dfsg-1ubuntu1 | amd64 |
| libqt5positioning5 | 5.15.13+dfsg-1 | amd64 |
| libqt5printsupport5t64 | 5.15.13+dfsg-1ubuntu1 | amd64 |
| libqt5qml5 | 5.15.13+dfsg-1ubuntu0.1 | amd64 |
| libqt5qmlmodels5 | 5.15.13+dfsg-1ubuntu0.1 | amd64 |
| libqt5qmlworkerscript5 | 5.15.13+dfsg-1ubuntu0.1 | amd64 |
| libqt5quick5 | 5.15.13+dfsg-1ubuntu0.1 | amd64 |
| libqt5quickparticles5 | 5.15.13+dfsg-1ubuntu0.1 | amd64 |
| libqt5quickshapes5 | 5.15.13+dfsg-1ubuntu0.1 | amd64 |
| libqt5quicktest5 | 5.15.13+dfsg-1ubuntu0.1 | amd64 |
| libqt5quickwidgets5 | 5.15.13+dfsg-1ubuntu0.1 | amd64 |
| libqt5sensors5 | 5.15.13-1 | amd64 |
| libqt5sql5-sqlite | 5.15.13+dfsg-1ubuntu1 | amd64 |
| libqt5sql5t64 | 5.15.13+dfsg-1ubuntu1 | amd64 |
| libqt5svg5 | 5.15.13-1 | amd64 |
| libqt5test5t64 | 5.15.13+dfsg-1ubuntu1 | amd64 |
| libqt5waylandclient5 | 5.15.13-1 | amd64 |
| libqt5waylandcompositor5 | 5.15.13-1 | amd64 |
| libqt5webchannel5 | 5.15.13-1 | amd64 |
| libqt5webkit5 | 5.212.0~alpha4-36 | amd64 |
| libqt5webkit5-dev | 5.212.0~alpha4-36 | amd64 |
| libqt5widgets5t64 | 5.15.13+dfsg-1ubuntu1 | amd64 |
| libqt5xml5t64 | 5.15.13+dfsg-1ubuntu1 | amd64 |
| libquadmath0 | 14.2.0-4ubuntu2~24.04.1 | amd64 |
| librabbitmq4 | 0.11.0-1ubuntu0.2 | amd64 |
| libraqm0 | 0.10.1-1build1 | amd64 |
| librav1e0 | 0.7.1-2 | amd64 |
| libraw1394-11 | 2.1.2-2build3 | amd64 |
| libraw1394-dev | 2.1.2-2build3 | amd64 |
| libraw1394-tools | 2.1.2-2build3 | amd64 |
| librbio4 | 1:7.6.1+dfsg-1build1 | amd64 |
| librdmacm1t64 | 50.0-2ubuntu0.2 | amd64 |
| libreadline8t64 | 8.2-4build1 | amd64 |
| librhash0 | 1.4.3-3build1 | amd64 |
| librist4 | 0.2.10+dfsg-2 | amd64 |
| librsvg2-2 | 2.58.0+dfsg-1ubuntu0.1 | amd64 |
| librsvg2-common | 2.58.0+dfsg-1ubuntu0.1 | amd64 |
| librtmp1 | 2.4+20151223.gitfa8646d.1-2build7 | amd64 |
| librttopo-dev | 1.1.0-3build2 | amd64 |
| librttopo1 | 1.1.0-3build2 | amd64 |
| libsamplerate0 | 0.2.2-4build1 | amd64 |
| libsamplerate0-dev | 0.2.2-4build1 | amd64 |
| libsasl2-2 | 2.1.28+dfsg1-5ubuntu3.2 | amd64 |
| libsasl2-modules | 2.1.28+dfsg1-5ubuntu3.2 | amd64 |
| libsasl2-modules-db | 2.1.28+dfsg1-5ubuntu3.2 | amd64 |
| libsdl2-2.0-0 | 2.30.0+dfsg-1ubuntu3.1 | amd64 |
| libsdl2-dev | 2.30.0+dfsg-1ubuntu3.1 | amd64 |
| libseccomp2 | 2.5.5-1ubuntu3.1 | amd64 |
| libselinux1 | 3.5-2ubuntu2.1 | amd64 |
| libselinux1-dev | 3.5-2ubuntu2.1 | amd64 |
| libsemanage-common | 3.5-1build5 | all |
| libsemanage2 | 3.5-1build5 | amd64 |
| libsensors-config | 1:3.6.0-9build1 | all |
| libsensors5 | 1:3.6.0-9build1 | amd64 |
| libsepol-dev | 3.5-2build1 | amd64 |
| libsepol2 | 3.5-2build1 | amd64 |
| libserf-1-1 | 1.3.10-1ubuntu0.24.04.1 | amd64 |
| libsframe1 | 2.42-4ubuntu2.11 | amd64 |
| libsharpyuv-dev | 1.3.2-0.4build3 | amd64 |
| libsharpyuv0 | 1.3.2-0.4build3 | amd64 |
| libshiboken2-dev | 5.15.13-1 | amd64 |
| libshiboken2-py3-5.15t64 | 5.15.13-1 | amd64 |
| libshine3 | 3.1.1-2build1 | amd64 |
| libsigsegv2 | 2.14-1ubuntu2 | amd64 |
| libslang2 | 2.3.3-3ubuntu0.1 | amd64 |
| libsm-dev | 2:1.2.3-1build3 | amd64 |
| libsm6 | 2:1.2.3-1build3 | amd64 |
| libsmartcols1 | 2.39.3-9ubuntu6.7 | amd64 |
| libsnappy1v5 | 1.1.10-1build1 | amd64 |
| libsndfile1 | 1.2.2-1ubuntu5.24.04.2 | amd64 |
| libsndio-dev | 1.9.0-0.3build3 | amd64 |
| libsndio7.0 | 1.9.0-0.3build3 | amd64 |
| libsocket++1 | 1.12.13+git20131030.5d039ba-1build1 | amd64 |
| libsodium23 | 1.0.18-1ubuntu0.24.04.1 | amd64 |
| libsoup-3.0-0 | 3.4.4-5ubuntu0.11 | amd64 |
| libsoup-3.0-common | 3.4.4-5ubuntu0.11 | all |
| libsoxr0 | 0.1.3-4build3 | amd64 |
| libspatialite-dev | 5.1.0-3build1 | amd64 |
| libspatialite8t64 | 5.1.0-3build1 | amd64 |
| libspdlog-dev | 1:1.12.0+ds-2build1 | amd64 |
| libspdlog1.12 | 1:1.12.0+ds-2build1 | amd64 |
| libspeex1 | 1.2.1-2ubuntu2.24.04.2 | amd64 |
| libspex2 | 1:7.6.1+dfsg-1build1 | amd64 |
| libspqr4 | 1:7.6.1+dfsg-1build1 | amd64 |
| libsqlite3-0 | 3.45.1-1ubuntu2.12 | amd64 |
| libsqlite3-dev | 3.45.1-1ubuntu2.12 | amd64 |
| libsrt1.5-gnutls | 1.5.3-1build2 | amd64 |
| libss2 | 1.47.0-2.4~exp1ubuntu4.1 | amd64 |
| libssh-4 | 0.10.6-2ubuntu0.6 | amd64 |
| libssh-gcrypt-4 | 0.10.6-2ubuntu0.6 | amd64 |
| libssl-dev | 3.0.13-0ubuntu3.18 | amd64 |
| libssl3t64 | 3.0.13-0ubuntu3.18 | amd64 |
| libstdc++-13-dev | 13.3.0-6ubuntu2~24.04.1 | amd64 |
| libstdc++6 | 14.2.0-4ubuntu2~24.04.1 | amd64 |
| libstemmer0d | 2.2.0-4build1 | amd64 |
| libsuitesparse-dev | 1:7.6.1+dfsg-1build1 | amd64 |
| libsuitesparse-mongoose3 | 1:7.6.1+dfsg-1build1 | amd64 |
| libsuitesparseconfig7 | 1:7.6.1+dfsg-1build1 | amd64 |
| libsuperlu-dev | 6.0.1+dfsg1-1build1 | amd64 |
| libsuperlu6 | 6.0.1+dfsg1-1build1 | amd64 |
| libsvn1 | 1.14.3-1build4 | amd64 |
| libsvtav1enc1d1 | 1.7.0+dfsg-2build1 | amd64 |
| libswresample-dev | 7:6.1.1-3ubuntu5 | amd64 |
| libswresample4 | 7:6.1.1-3ubuntu5 | amd64 |
| libswscale-dev | 7:6.1.1-3ubuntu5 | amd64 |
| libswscale7 | 7:6.1.1-3ubuntu5 | amd64 |
| libsystemd-shared | 255.4-1ubuntu8.19 | amd64 |
| libsystemd0 | 255.4-1ubuntu8.19 | amd64 |
| libsz2 | 1.1.2-1build1 | amd64 |
| libtasn1-6 | 4.19.0-3ubuntu0.24.04.2 | amd64 |
| libtbb-dev | 2021.11.0-2ubuntu2 | amd64 |
| libtbb12 | 2021.11.0-2ubuntu2 | amd64 |
| libtbbbind-2-5 | 2021.11.0-2ubuntu2 | amd64 |
| libtbbmalloc2 | 2021.11.0-2ubuntu2 | amd64 |
| libtcl8.6 | 8.6.14+dfsg-1build1 | amd64 |
| libtesseract5 | 5.3.4-1build5 | amd64 |
| libtext-charwidth-perl | 0.04-11build3 | amd64 |
| libtext-iconv-perl | 1.7-8build3 | amd64 |
| libtext-wrapi18n-perl | 0.06-10 | all |
| libthai-data | 0.1.29-2build1 | all |
| libthai0 | 0.1.29-2build1 | amd64 |
| libtheora-dev | 1.1.1+dfsg.1-16.1build3 | amd64 |
| libtheora0 | 1.1.1+dfsg.1-16.1build3 | amd64 |
| libtiff-dev | 4.5.1+git230720-4ubuntu2.7 | amd64 |
| libtiff6 | 4.5.1+git230720-4ubuntu2.7 | amd64 |
| libtiffxx6 | 4.5.1+git230720-4ubuntu2.7 | amd64 |
| libtinfo6 | 6.4+20240113-1ubuntu2.2 | amd64 |
| libtinyxml2-10 | 10.0.0+dfsg-2 | amd64 |
| libtinyxml2-dev | 10.0.0+dfsg-2 | amd64 |
| libtinyxml2.6.2v5 | 2.6.2-6.1 | amd64 |
| libtirpc-common | 1.3.4+ds-1.1build1 | all |
| libtirpc-dev | 1.3.4+ds-1.1build1 | amd64 |
| libtirpc3t64 | 1.3.4+ds-1.1build1 | amd64 |
| libtk8.6 | 8.6.14-1build1 | amd64 |
| libtool | 2.4.7-7build1 | all |
| libtsan2 | 14.2.0-4ubuntu2~24.04.1 | amd64 |
| libtwolame0 | 0.4.0-2build3 | amd64 |
| libubsan1 | 14.2.0-4ubuntu2~24.04.1 | amd64 |
| libuchardet0 | 0.0.8-1build1 | amd64 |
| libucx0 | 1.16.0+ds-5ubuntu1 | amd64 |
| libudev-dev | 255.4-1ubuntu8.19 | amd64 |
| libudev1 | 255.4-1ubuntu8.19 | amd64 |
| libudfread0 | 1.1.2-1build1 | amd64 |
| libumfpack6 | 1:7.6.1+dfsg-1build1 | amd64 |
| libunistring5 | 1.1-2build1.1 | amd64 |
| libunwind8 | 1.6.2-3build1.1 | amd64 |
| liburcu-dev | 0.14.0-3.1build1 | amd64 |
| liburcu8t64 | 0.14.0-3.1build1 | amd64 |
| liburiparser-dev | 0.9.7+dfsg-2build1 | amd64 |
| liburiparser1 | 0.9.7+dfsg-2build1 | amd64 |
| libusb-1.0-0 | 2:1.0.27-1 | amd64 |
| libusb-1.0-0-dev | 2:1.0.27-1 | amd64 |
| libusb-1.0-doc | 2:1.0.27-1 | all |
| libutempter0 | 1.2.1-3build1 | amd64 |
| libutf8proc3 | 2.9.0-1build1 | amd64 |
| libutfcpp-dev | 3.2.5+really3.2.4-1 | all |
| libuuid1 | 2.39.3-9ubuntu6.7 | amd64 |
| libuv1t64 | 1.48.0-1.1build1 | amd64 |
| libva-drm2 | 2.20.0-2ubuntu0.2 | amd64 |
| libva-x11-2 | 2.20.0-2ubuntu0.2 | amd64 |
| libva2 | 2.20.0-2ubuntu0.2 | amd64 |
| libvdpau1 | 1.5-2build1 | amd64 |
| libvisual-0.4-0 | 0.4.2-2build1 | amd64 |
| libvorbis0a | 1.3.7-1build3 | amd64 |
| libvorbisenc2 | 1.3.7-1build3 | amd64 |
| libvorbisfile3 | 1.3.7-1build3 | amd64 |
| libvpl2 | 2023.3.0-1build1 | amd64 |
| libvpx9 | 1.14.0-1ubuntu2.3 | amd64 |
| libvtk9-dev | 9.1.0+really9.1.0+dfsg2-7.1build3 | amd64 |
| libvtk9-java | 9.1.0+really9.1.0+dfsg2-7.1build3 | amd64 |
| libvtk9-qt-dev | 9.1.0+really9.1.0+dfsg2-7.1build3 | amd64 |
| libvtk9.1t64 | 9.1.0+really9.1.0+dfsg2-7.1build3 | amd64 |
| libvtk9.1t64-qt | 9.1.0+really9.1.0+dfsg2-7.1build3 | amd64 |
| libvulkan-dev | 1.3.275.0-1build1 | amd64 |
| libvulkan1 | 1.3.275.0-1build1 | amd64 |
| libwacom-common | 2.10.0-2 | all |
| libwacom9 | 2.10.0-2 | amd64 |
| libwayland-bin | 1.22.0-2.1build1 | amd64 |
| libwayland-client0 | 1.22.0-2.1build1 | amd64 |
| libwayland-cursor0 | 1.22.0-2.1build1 | amd64 |
| libwayland-dev | 1.22.0-2.1build1 | amd64 |
| libwayland-egl1 | 1.22.0-2.1build1 | amd64 |
| libwayland-server0 | 1.22.0-2.1build1 | amd64 |
| libwebp-dev | 1.3.2-0.4build3 | amd64 |
| libwebp7 | 1.3.2-0.4build3 | amd64 |
| libwebpdecoder3 | 1.3.2-0.4build3 | amd64 |
| libwebpdemux2 | 1.3.2-0.4build3 | amd64 |
| libwebpmux3 | 1.3.2-0.4build3 | amd64 |
| libwoff1 | 1.0.2-2build1 | amd64 |
| libx11-6 | 2:1.8.7-1ubuntu0.1 | amd64 |
| libx11-data | 2:1.8.7-1ubuntu0.1 | all |
| libx11-dev | 2:1.8.7-1ubuntu0.1 | amd64 |
| libx11-xcb1 | 2:1.8.7-1ubuntu0.1 | amd64 |
| libx264-164 | 2:0.164.3108+git31e19f9-1 | amd64 |
| libx265-199 | 3.5-2build1 | amd64 |
| libx265-dev | 3.5-2build1 | amd64 |
| libxau-dev | 1:1.0.9-1build6 | amd64 |
| libxau6 | 1:1.0.9-1build6 | amd64 |
| libxaw7 | 2:1.0.14-1build2 | amd64 |
| libxaw7-dev | 2:1.0.14-1build2 | amd64 |
| libxcb-dri3-0 | 1.15-1ubuntu2 | amd64 |
| libxcb-glx0 | 1.15-1ubuntu2 | amd64 |
| libxcb-icccm4 | 0.4.1-1.1build3 | amd64 |
| libxcb-image0 | 0.4.0-2build1 | amd64 |
| libxcb-keysyms1 | 0.4.0-1build4 | amd64 |
| libxcb-present0 | 1.15-1ubuntu2 | amd64 |
| libxcb-randr0 | 1.15-1ubuntu2 | amd64 |
| libxcb-render-util0 | 0.3.9-1build4 | amd64 |
| libxcb-render0 | 1.15-1ubuntu2 | amd64 |
| libxcb-shape0 | 1.15-1ubuntu2 | amd64 |
| libxcb-shm0 | 1.15-1ubuntu2 | amd64 |
| libxcb-sync1 | 1.15-1ubuntu2 | amd64 |
| libxcb-util1 | 0.4.0-1build3 | amd64 |
| libxcb-xfixes0 | 1.15-1ubuntu2 | amd64 |
| libxcb-xinerama0 | 1.15-1ubuntu2 | amd64 |
| libxcb-xinput0 | 1.15-1ubuntu2 | amd64 |
| libxcb-xkb1 | 1.15-1ubuntu2 | amd64 |
| libxcb1 | 1.15-1ubuntu2 | amd64 |
| libxcb1-dev | 1.15-1ubuntu2 | amd64 |
| libxcomposite1 | 1:0.4.5-1build3 | amd64 |
| libxcursor-dev | 1:1.2.1-1build1 | amd64 |
| libxcursor1 | 1:1.2.1-1build1 | amd64 |
| libxdamage1 | 1:1.1.6-1build1 | amd64 |
| libxdmcp-dev | 1:1.1.3-0ubuntu6 | amd64 |
| libxdmcp6 | 1:1.1.3-0ubuntu6 | amd64 |
| libxerces-c-dev | 3.2.4+debian-1.2ubuntu2 | amd64 |
| libxerces-c3.2t64 | 3.2.4+debian-1.2ubuntu2 | amd64 |
| libxext-dev | 2:1.3.4-1build2 | amd64 |
| libxext6 | 2:1.3.4-1build2 | amd64 |
| libxfixes-dev | 1:6.0.0-2build1 | amd64 |
| libxfixes3 | 1:6.0.0-2build1 | amd64 |
| libxft-dev | 2.3.6-1build1 | amd64 |
| libxft2 | 2.3.6-1build1 | amd64 |
| libxi-dev | 2:1.8.1-1ubuntu0.1 | amd64 |
| libxi6 | 2:1.8.1-1ubuntu0.1 | amd64 |
| libxinerama-dev | 2:1.1.4-3build1 | amd64 |
| libxinerama1 | 2:1.1.4-3build1 | amd64 |
| libxkbcommon-dev | 1.6.0-1build1 | amd64 |
| libxkbcommon-x11-0 | 1.6.0-1build1 | amd64 |
| libxkbcommon0 | 1.6.0-1build1 | amd64 |
| libxkbfile1 | 1:1.1.0-1build4 | amd64 |
| libxml2 | 2.9.14+dfsg-1.3ubuntu3.10 | amd64 |
| libxml2-dev | 2.9.14+dfsg-1.3ubuntu3.10 | amd64 |
| libxml2-utils | 2.9.14+dfsg-1.3ubuntu3.10 | amd64 |
| libxmlb2 | 0.3.24-1~ubuntu0.24.04.1 | amd64 |
| libxmu-dev | 2:1.1.3-3build2 | amd64 |
| libxmu-headers | 2:1.1.3-3build2 | all |
| libxmu6 | 2:1.1.3-3build2 | amd64 |
| libxmuu1 | 2:1.1.3-3build2 | amd64 |
| libxnvctrl0 | 510.47.03-0ubuntu4.24.04.1 | amd64 |
| libxpm-dev | 1:3.5.17-1ubuntu0.24.04.2 | amd64 |
| libxpm4 | 1:3.5.17-1ubuntu0.24.04.2 | amd64 |
| libxrandr-dev | 2:1.5.2-2build1 | amd64 |
| libxrandr2 | 2:1.5.2-2build1 | amd64 |
| libxrender-dev | 1:0.9.10-1.1ubuntu0.1 | amd64 |
| libxrender1 | 1:0.9.10-1.1ubuntu0.1 | amd64 |
| libxshmfence1 | 1.3-1build5 | amd64 |
| libxslt1.1 | 1.1.39-0exp1ubuntu0.24.04.3 | amd64 |
| libxss-dev | 1:1.2.3-1build3 | amd64 |
| libxss1 | 1:1.2.3-1build3 | amd64 |
| libxt-dev | 1:1.2.1-1.2build1 | amd64 |
| libxt6t64 | 1:1.2.1-1.2build1 | amd64 |
| libxtables12 | 1.8.10-3ubuntu2 | amd64 |
| libxtst6 | 2:1.2.3-1.1ubuntu0.1 | amd64 |
| libxv-dev | 2:1.0.11-1.1build1 | amd64 |
| libxv1 | 2:1.0.11-1.1build1 | amd64 |
| libxvidcore4 | 2:1.3.7-1build1 | amd64 |
| libxxf86dga1 | 2:1.1.5-1build1 | amd64 |
| libxxf86vm-dev | 1:1.1.4-1build4 | amd64 |
| libxxf86vm1 | 1:1.1.4-1build4 | amd64 |
| libxxhash0 | 0.8.2-2build1 | amd64 |
| libyaml-0-2 | 0.2.5-1build1 | amd64 |
| libyaml-cpp-dev | 0.8.0+dfsg-6build1 | amd64 |
| libyaml-cpp0.8 | 0.8.0+dfsg-6build1 | amd64 |
| libyaml-dev | 0.2.5-1build1 | amd64 |
| libzmq5 | 4.3.5-1build2 | amd64 |
| libzstd-dev | 1.5.5+dfsg2-2ubuntu0.1 | amd64 |
| libzstd1 | 1.5.5+dfsg2-2ubuntu0.1 | amd64 |
| libzvbi-common | 0.2.42-2 | all |
| libzvbi0t64 | 0.2.42-2 | amd64 |
| linux-libc-dev | 6.8.0-155.155 | amd64 |
| locales | 2.39-0ubuntu8.12 | all |
| login | 1:4.13+dfsg1-4ubuntu3.2 | amd64 |
| logrotate | 3.21.0-2build1 | amd64 |
| logsave | 1.47.0-2.4~exp1ubuntu4.1 | amd64 |
| lsb-release | 12.0-2 | all |
| lshw | 02.19.git.2021.06.19.996aaad9c7-2ubuntu0.24.04.1 | amd64 |
| lsof | 4.95.0-1build3 | amd64 |
| lto-disabled-list | 47 | all |
| lttng-tools | 2.13.11-2.1build4 | amd64 |
| m4 | 1.4.19-4build1 | amd64 |
| make | 4.3-4.1build2 | amd64 |
| man-db | 2.12.0-4build2 | amd64 |
| manpages | 6.7-2 | all |
| manpages-dev | 6.7-2 | all |
| mawk | 1.3.4.20240123-1build1 | amd64 |
| media-types | 10.1.0 | all |
| mercurial | 6.7.2-1ubuntu2.2 | amd64 |
| mercurial-common | 6.7.2-1ubuntu2.2 | all |
| mesa-libgallium | 25.2.8-0ubuntu0.24.04.5 | amd64 |
| mesa-va-drivers | 25.2.8-0ubuntu0.24.04.5 | amd64 |
| mesa-vdpau-drivers | 25.2.8-0ubuntu0.24.04.5 | amd64 |
| mesa-vulkan-drivers | 25.2.8-0ubuntu0.24.04.5 | amd64 |
| modemmanager | 1.23.4-0ubuntu2 | amd64 |
| motd-news-config | 13ubuntu10.5 | all |
| mount | 2.39.3-9ubuntu6.7 | amd64 |
| mpi-default-bin | 1.15build1 | amd64 |
| mpi-default-dev | 1.15build1 | amd64 |
| mysql-common | 5.8+1.1.0build1 | all |
| nano | 7.2-2ubuntu0.2 | amd64 |
| ncurses-base | 6.4+20240113-1ubuntu2.2 | all |
| ncurses-bin | 6.4+20240113-1ubuntu2.2 | amd64 |
| netbase | 6.4 | all |
| netcat-openbsd | 1.226-1ubuntu2 | amd64 |
| netplan-generator | 1.1.2-8ubuntu1~24.04.2 | amd64 |
| netplan.io | 1.1.2-8ubuntu1~24.04.2 | amd64 |
| networkd-dispatcher | 2.2.4-1 | all |
| notification-daemon | 3.20.0-4build3 | amd64 |
| ocl-icd-libopencl1 | 2.3.2-1build1 | amd64 |
| opencv-data | 4.6.0+dfsg-13.1ubuntu1 | all |
| openjdk-21-jdk | 21.0.13.1+2-1~24.04.1 | amd64 |
| openjdk-21-jdk-headless | 21.0.13.1+2-1~24.04.1 | amd64 |
| openjdk-21-jre | 21.0.13.1+2-1~24.04.1 | amd64 |
| openjdk-21-jre-headless | 21.0.13.1+2-1~24.04.1 | amd64 |
| openmpi-bin | 4.1.6-7ubuntu2 | amd64 |
| openmpi-common | 4.1.6-7ubuntu2 | all |
| openni-utils | 1.5.4.0+dfsg-7.1build1 | amd64 |
| openssh-client | 1:9.6p1-3ubuntu13.20 | amd64 |
| openssl | 3.0.13-0ubuntu3.18 | amd64 |
| packagekit | 1.2.8-2ubuntu1.5 | amd64 |
| packagekit-tools | 1.2.8-2ubuntu1.5 | amd64 |
| passwd | 1:4.13+dfsg1-4ubuntu3.2 | amd64 |
| pastebinit | 1.6.2-1 | all |
| patch | 2.7.6-7build3 | amd64 |
| pci.ids | 0.0~2024.03.31-1ubuntu0.1 | all |
| perl | 5.38.2-3.2ubuntu0.7 | amd64 |
| perl-base | 5.38.2-3.2ubuntu0.7 | amd64 |
| perl-modules-5.38 | 5.38.2-3.2ubuntu0.7 | all |
| pinentry-curses | 1.2.1-3ubuntu5 | amd64 |
| pkg-config | 1.8.1-2build1 | amd64 |
| pkgconf | 1.8.1-2build1 | amd64 |
| pkgconf-bin | 1.8.1-2build1 | amd64 |
| polkitd | 124-2ubuntu1.24.04.4 | amd64 |
| poppler-data | 0.4.12-1 | all |
| procps | 2:4.0.4-4ubuntu3.3 | amd64 |
| proj-bin | 9.4.0-1build2 | amd64 |
| proj-data | 9.4.0-1build2 | all |
| psmisc | 23.7-1build1 | amd64 |
| publicsuffix | 20231001.0357-0.1 | all |
| pybind11-dev | 2.11.1-2 | all |
| pydocstyle | 6.3.0-1.1 | all |
| pyflakes3 | 3.2.0-1 | all |
| pyqt5-dev | 5.15.10+dfsg-1build6 | all |
| python-apt-common | 2.7.7ubuntu5.3 | all |
| python-babel-localedata | 2.10.3-3build1 | all |
| python-matplotlib-data | 3.6.3-1ubuntu5 | all |
| python3 | 3.12.3-0ubuntu2.1 | amd64 |
| python3-appdirs | 1.4.4-4 | all |
| python3-apport | 2.28.3-0ubuntu0.1 | all |
| python3-apt | 2.7.7ubuntu5.3 | amd64 |
| python3-argcomplete | 3.1.4-1ubuntu0.1 | all |
| python3-attr | 23.2.0-2 | all |
| python3-automat | 22.10.0-2 | all |
| python3-babel | 2.10.3-3build1 | all |
| python3-bcrypt | 3.2.2-1build1 | amd64 |
| python3-blinker | 1.7.0-1 | all |
| python3-bloom | 0.14.4+upstream-1 | all |
| python3-breezy | 3.3.5-6build2 | amd64 |
| python3-brotli | 1.1.0-2ubuntu0.1 | amd64 |
| python3-bs4 | 4.12.3-1 | all |
| python3-cairo | 1.25.1-2build2 | amd64 |
| python3-catkin-pkg | 1.1.1-100 | all |
| python3-catkin-pkg-modules | 1.1.1-1 | all |
| python3-certifi | 2023.11.17-1 | all |
| python3-cffi-backend | 1.16.0-2build1 | amd64 |
| python3-chardet | 5.2.0+dfsg-1 | all |
| python3-click | 8.1.6-2 | all |
| python3-colcon-argcomplete | 0.3.3+upstream-1 | all |
| python3-colcon-bash | 0.5.0-100 | all |
| python3-colcon-cd | 0.2.1-100 | all |
| python3-colcon-cmake | 0.2.30+upstream-1 | all |
| python3-colcon-common-extensions | 0.3.0-100 | all |
| python3-colcon-core | 0.21.3+upstream-1 | all |
| python3-colcon-defaults | 0.2.9+upstream-1 | all |
| python3-colcon-devtools | 0.3.0-100 | all |
| python3-colcon-installed-package-information | 0.2.1-100 | all |
| python3-colcon-library-path | 0.2.1-100 | all |
| python3-colcon-metadata | 0.3.1+upstream-1 | all |
| python3-colcon-mixin | 0.3.2+upstream-1 | all |
| python3-colcon-notification | 0.3.3+upstream-1 | all |
| python3-colcon-output | 0.2.15+upstream-1 | all |
| python3-colcon-override-check | 0.0.1-100 | all |
| python3-colcon-package-information | 0.4.1+upstream-1 | all |
| python3-colcon-package-selection | 0.2.10-100 | all |
| python3-colcon-parallel-executor | 0.3.0-100 | all |
| python3-colcon-pkg-config | 0.1.0-100 | all |
| python3-colcon-powershell | 0.5.0+upstream-1 | all |
| python3-colcon-python-setup-py | 0.2.9-100 | all |
| python3-colcon-recursive-crawl | 0.2.3-100 | all |
| python3-colcon-ros | 0.5.0+upstream-1 | all |
| python3-colcon-test-result | 0.3.8-100 | all |
| python3-colcon-zsh | 0.5.0-100 | all |
| python3-colorama | 0.4.6-4 | all |
| python3-commandnotfound | 23.04.0 | all |
| python3-configobj | 5.0.8-3 | all |
| python3-constantly | 23.10.4-1 | all |
| python3-contourpy | 1.0.7-2build1 | amd64 |
| python3-coverage | 7.4.4+dfsg1-0ubuntu2 | amd64 |
| python3-cryptography | 41.0.7-4ubuntu0.4 | amd64 |
| python3-cssselect | 1.2.0-2 | all |
| python3-cycler | 0.11.0-2 | all |
| python3-dateutil | 2.8.2-3ubuntu1 | all |
| python3-dbus | 1.3.2-5build3 | amd64 |
| python3-debconf | 1.5.86ubuntu1 | all |
| python3-decorator | 5.1.1-5 | all |
| python3-deprecated | 1.2.14-1 | all |
| python3-dev | 3.12.3-0ubuntu2.1 | amd64 |
| python3-distlib | 0.3.8-1 | all |
| python3-distro | 1.9.0-1 | all |
| python3-distro-info | 1.7build1 | all |
| python3-distupgrade | 1:24.04.29 | all |
| python3-docutils | 0.20.1+dfsg-3 | all |
| python3-dulwich | 0.21.6-1build2 | amd64 |
| python3-empy | 3.3.4-2 | all |
| python3-fastbencode | 0.2-1build2 | amd64 |
| python3-fastimport | 0.9.14-2.1 | all |
| python3-flake8 | 7.0.0-1 | all |
| python3-flake8-blind-except | 0.2.1-1 | all |
| python3-flake8-builtins | 2.1.0-1 | all |
| python3-flake8-class-newline | 1.6.0-5 | all |
| python3-flake8-comprehensions | 3.14.0-1 | all |
| python3-flake8-deprecated | 2.2.1-1 | all |
| python3-flake8-docstrings | 1.6.0-2 | all |
| python3-flake8-import-order | 0.18.2-2 | all |
| python3-flake8-quotes | 3.4.0-1 | all |
| python3-fonttools | 4.46.0-1build2 | amd64 |
| python3-fs | 2.4.16-3 | all |
| python3-gdbm | 3.12.3-0ubuntu1 | amd64 |
| python3-gi | 3.48.2-1 | amd64 |
| python3-github | 2.2.0-1 | all |
| python3-gpg | 1.18.0-4.1ubuntu4.1 | amd64 |
| python3-hamcrest | 2.1.0-1 | all |
| python3-html5lib | 1.1-6 | all |
| python3-httplib2 | 0.20.4-3ubuntu0.1 | all |
| python3-hyperlink | 21.0.0-5 | all |
| python3-idna | 3.6-2ubuntu0.2 | all |
| python3-importlib-metadata | 4.12.0-1 | all |
| python3-incremental | 22.10.0-1 | all |
| python3-iniconfig | 1.1.1-2 | all |
| python3-jinja2 | 3.1.2-1ubuntu1.3 | all |
| python3-json-pointer | 2.0-0ubuntu1 | all |
| python3-jsonpatch | 1.32-3 | all |
| python3-jsonschema | 4.10.3-2ubuntu1 | all |
| python3-jwt | 2.7.0-1ubuntu0.6 | all |
| python3-kiwisolver | 1.4.4-2build1 | amd64 |
| python3-lark | 1.1.9-1 | all |
| python3-launchpadlib | 1.11.0-6 | all |
| python3-lazr.restfulclient | 0.14.6-1 | all |
| python3-lazr.uri | 1.0.6-3 | all |
| python3-lxml | 5.2.1-1ubuntu0.2 | amd64 |
| python3-lz4 | 4.0.2+dfsg-1build4 | amd64 |
| python3-markdown-it | 3.0.0-2 | all |
| python3-markupsafe | 2.1.5-1build2 | amd64 |
| python3-matplotlib | 3.6.3-1ubuntu5 | amd64 |
| python3-mccabe | 0.7.0-1 | all |
| python3-mdurl | 0.1.2-1 | all |
| python3-merge3 | 0.0.8-1 | all |
| python3-minimal | 3.12.3-0ubuntu2.1 | amd64 |
| python3-more-itertools | 10.2.0-1 | all |
| python3-mpi4py | 3.1.5-5ubuntu2 | amd64 |
| python3-mpmath | 1.2.1-3 | all |
| python3-nacl | 1.5.0-4build1 | amd64 |
| python3-netifaces | 0.11.0-2build3 | amd64 |
| python3-netplan | 1.1.2-8ubuntu1~24.04.2 | amd64 |
| python3-newt | 0.52.24-2ubuntu2 | amd64 |
| python3-notify2 | 0.3-5 | all |
| python3-numpy | 1:1.26.4+ds-6ubuntu1 | amd64 |
| python3-oauthlib | 3.2.2-1ubuntu0.1 | all |
| python3-olefile | 0.46-3 | all |
| python3-opencv | 4.6.0+dfsg-13.1ubuntu1 | amd64 |
| python3-openssl | 23.2.0-1ubuntu0.1 | all |
| python3-packaging | 24.0-1 | all |
| python3-patiencediff | 0.2.13-1build2 | amd64 |
| python3-pil | 10.2.0-1ubuntu1.5 | amd64 |
| python3-pil.imagetk | 10.2.0-1ubuntu1.5 | amd64 |
| python3-pip | 24.0+dfsg-1ubuntu1.3 | all |
| python3-pip-whl | 24.0+dfsg-1ubuntu1.3 | all |
| python3-pkg-resources | 68.1.2-2ubuntu1.2 | all |
| python3-pluggy | 1.4.0-1 | all |
| python3-problem-report | 2.28.3-0ubuntu0.1 | all |
| python3-psutil | 5.9.8-2build2 | amd64 |
| python3-pyasn1 | 0.4.8-4ubuntu0.4 | all |
| python3-pyasn1-modules | 0.2.8-1 | all |
| python3-pycodestyle | 2.11.1-1 | all |
| python3-pycurl | 7.45.3-1build2 | amd64 |
| python3-pydocstyle | 6.3.0-1.1 | all |
| python3-pydot | 1.4.2-2 | all |
| python3-pyflakes | 3.2.0-1 | all |
| python3-pygments | 2.17.2+dfsg-1 | all |
| python3-pygraphviz | 1.7-4build1 | amd64 |
| python3-pykdl | 1.5.1-4build1 | amd64 |
| python3-pyparsing | 3.1.1-1 | all |
| python3-pyqt5 | 5.15.10+dfsg-1build6 | amd64 |
| python3-pyqt5.qtsvg | 5.15.10+dfsg-1build6 | amd64 |
| python3-pyqt5.sip | 12.13.0-1build3 | amd64 |
| python3-pyrsistent | 0.20.0-1build2 | amd64 |
| python3-pyside2.qtcore | 5.15.13-1 | amd64 |
| python3-pyside2.qtgui | 5.15.13-1 | amd64 |
| python3-pyside2.qtsvg | 5.15.13-1 | amd64 |
| python3-pyside2.qtwidgets | 5.15.13-1 | amd64 |
| python3-pytest | 7.4.4-1 | all |
| python3-pytest-cov | 4.1.0-1 | all |
| python3-requests | 2.31.0+dfsg-1ubuntu1.2 | all |
| python3-rich | 13.7.1-1 | all |
| python3-roman | 3.3-3 | all |
| python3-rosdep | 0.27.0-1 | all |
| python3-rosdep-modules | 0.27.0-1 | all |
| python3-rosdistro | 1.1.0-100 | all |
| python3-rosdistro-modules | 1.1.0-1 | all |
| python3-rospkg-modules | 1.6.3-1 | all |
| python3-scipy | 1.11.4-6build1 | amd64 |
| python3-serial | 3.5-2 | all |
| python3-service-identity | 24.1.0-1 | all |
| python3-setuptools | 68.1.2-2ubuntu1.2 | all |
| python3-setuptools-whl | 68.1.2-2ubuntu1.2 | all |
| python3-sip | 4.19.25+dfsg-5build3 | amd64 |
| python3-sip-dev | 4.19.25+dfsg-5build3 | amd64 |
| python3-six | 1.16.0-4 | all |
| python3-snowballstemmer | 2.2.0-4build1 | all |
| python3-software-properties | 0.99.49.4 | all |
| python3-soupsieve | 2.5-1 | all |
| python3-sympy | 1.12-7 | all |
| python3-systemd | 235-1build4 | amd64 |
| python3-tk | 3.12.3-0ubuntu1 | amd64 |
| python3-tomli-w | 1.0.0-2 | all |
| python3-twisted | 24.3.0-1ubuntu0.3 | all |
| python3-typing-extensions | 4.10.0-1 | all |
| python3-tz | 2024.1-2 | all |
| python3-tzlocal | 5.2-1.1 | all |
| python3-ufolib2 | 0.16.0+dfsg1-1 | all |
| python3-unicodedata2 | 15.1.0+ds-1build1 | amd64 |
| python3-update-manager | 1:24.04.12 | all |
| python3-urllib3 | 2.0.7-1ubuntu0.8 | all |
| python3-vcstool | 0.3.0-1 | all |
| python3-vcstools | 0.1.42-1 | all |
| python3-venv | 3.12.3-0ubuntu2.1 | amd64 |
| python3-vtk9 | 9.1.0+really9.1.0+dfsg2-7.1build3 | amd64 |
| python3-wadllib | 1.3.6-5 | all |
| python3-webencodings | 0.5.1-5 | all |
| python3-wheel | 0.42.0-2 | all |
| python3-wrapt | 1.15.0-2build3 | amd64 |
| python3-yaml | 6.0.1-2build2 | amd64 |
| python3-zipp | 1.0.0-6ubuntu0.1 | all |
| python3-zope.interface | 6.1-1build1 | amd64 |
| python3.12 | 3.12.3-1ubuntu0.18 | amd64 |
| python3.12-dev | 3.12.3-1ubuntu0.18 | amd64 |
| python3.12-minimal | 3.12.3-1ubuntu0.18 | amd64 |
| python3.12-venv | 3.12.3-1ubuntu0.18 | amd64 |
| qdoc-qt5 | 5.15.13-1 | amd64 |
| qhelpgenerator-qt5 | 5.15.13-1 | amd64 |
| qt5-assistant | 5.15.13-1 | amd64 |
| qt5-gtk-platformtheme | 5.15.13+dfsg-1ubuntu1 | amd64 |
| qt5-qmake | 5.15.13+dfsg-1ubuntu1 | amd64 |
| qt5-qmake-bin | 5.15.13+dfsg-1ubuntu1 | amd64 |
| qt5-qmltooling-plugins | 5.15.13+dfsg-1ubuntu0.1 | amd64 |
| qtattributionsscanner-qt5 | 5.15.13-1 | amd64 |
| qtbase5-dev | 5.15.13+dfsg-1ubuntu1 | amd64 |
| qtbase5-dev-tools | 5.15.13+dfsg-1ubuntu1 | amd64 |
| qtchooser | 66-2build2 | amd64 |
| qtdeclarative5-dev | 5.15.13+dfsg-1ubuntu0.1 | amd64 |
| qtdeclarative5-dev-tools | 5.15.13+dfsg-1ubuntu0.1 | amd64 |
| qttools5-dev | 5.15.13-1 | amd64 |
| qttools5-dev-tools | 5.15.13-1 | amd64 |
| qttools5-private-dev | 5.15.13-1 | amd64 |
| qttranslations5-l10n | 5.15.13-1 | all |
| qtwayland5 | 5.15.13-1 | amd64 |
| readline-common | 8.2-4build1 | all |
| ros-build-essential | 1.0.3 | all |
| ros-dev-tools | 1.0.3 | all |
| ros-kilted-action-msgs | 2.3.2-1noble.20261125.092410 | amd64 |
| ros-kilted-action-tutorials-cpp | 0.36.6-1noble.20261127.233217 | amd64 |
| ros-kilted-action-tutorials-py | 0.36.6-1noble.20261127.230738 | amd64 |
| ros-kilted-actionlib-msgs | 5.5.3-1noble.20261125.120119 | amd64 |
| ros-kilted-ament-cmake | 2.7.6-1noble.20261025.143605 | amd64 |
| ros-kilted-ament-cmake-auto | 2.7.6-1noble.20261025.193729 | amd64 |
| ros-kilted-ament-cmake-copyright | 0.19.3-2noble.20261025.193127 | amd64 |
| ros-kilted-ament-cmake-core | 2.7.6-1noble.20261022.140353 | amd64 |
| ros-kilted-ament-cmake-cppcheck | 0.19.3-2noble.20261025.183926 | amd64 |
| ros-kilted-ament-cmake-cpplint | 0.19.3-2noble.20261025.183646 | amd64 |
| ros-kilted-ament-cmake-export-definitions | 2.7.6-1noble.20261024.193932 | amd64 |
| ros-kilted-ament-cmake-export-dependencies | 2.7.6-1noble.20261024.195400 | amd64 |
| ros-kilted-ament-cmake-export-include-directories | 2.7.6-1noble.20261024.195250 | amd64 |
| ros-kilted-ament-cmake-export-interfaces | 2.7.6-1noble.20261024.195206 | amd64 |
| ros-kilted-ament-cmake-export-libraries | 2.7.6-1noble.20261024.193933 | amd64 |
| ros-kilted-ament-cmake-export-link-flags | 2.7.6-1noble.20261024.193931 | amd64 |
| ros-kilted-ament-cmake-export-targets | 2.7.6-1noble.20261024.194939 | amd64 |
| ros-kilted-ament-cmake-flake8 | 0.19.3-2noble.20261025.193130 | amd64 |
| ros-kilted-ament-cmake-gen-version-h | 2.7.6-1noble.20261024.193946 | amd64 |
| ros-kilted-ament-cmake-gmock | 2.7.6-1noble.20261025.193552 | amd64 |
| ros-kilted-ament-cmake-gtest | 2.7.6-1noble.20261025.191804 | amd64 |
| ros-kilted-ament-cmake-include-directories | 2.7.6-1noble.20261024.194946 | amd64 |
| ros-kilted-ament-cmake-libraries | 2.7.6-1noble.20261024.194336 | amd64 |
| ros-kilted-ament-cmake-lint-cmake | 0.19.3-2noble.20261025.183826 | amd64 |
| ros-kilted-ament-cmake-pep257 | 0.19.3-2noble.20261025.193210 | amd64 |
| ros-kilted-ament-cmake-pytest | 2.7.6-1noble.20261025.143459 | amd64 |
| ros-kilted-ament-cmake-python | 2.7.6-1noble.20261024.194321 | amd64 |
| ros-kilted-ament-cmake-ros | 0.14.8-1noble.20261127.223903 | amd64 |
| ros-kilted-ament-cmake-ros-core | 0.14.8-1noble.20261024.200326 | amd64 |
| ros-kilted-ament-cmake-target-dependencies | 2.7.6-1noble.20261024.195755 | amd64 |
| ros-kilted-ament-cmake-test | 2.7.6-1noble.20261024.204052 | amd64 |
| ros-kilted-ament-cmake-uncrustify | 0.19.3-2noble.20261025.194012 | amd64 |
| ros-kilted-ament-cmake-version | 2.7.6-1noble.20261024.194336 | amd64 |
| ros-kilted-ament-cmake-xmllint | 0.19.3-2noble.20261025.193234 | amd64 |
| ros-kilted-ament-copyright | 0.19.3-2noble.20261025.182425 | amd64 |
| ros-kilted-ament-cppcheck | 0.19.3-2noble.20261025.143606 | amd64 |
| ros-kilted-ament-cpplint | 0.19.3-2noble.20261025.143541 | amd64 |
| ros-kilted-ament-flake8 | 0.19.3-2noble.20261025.182517 | amd64 |
| ros-kilted-ament-index-cpp | 1.11.4-1noble.20261025.185930 | amd64 |
| ros-kilted-ament-index-python | 1.11.4-1noble.20261025.143517 | amd64 |
| ros-kilted-ament-lint | 0.19.3-2noble.20261025.143527 | amd64 |
| ros-kilted-ament-lint-auto | 0.19.3-2noble.20261025.143538 | amd64 |
| ros-kilted-ament-lint-cmake | 0.19.3-2noble.20261025.143551 | amd64 |
| ros-kilted-ament-lint-common | 0.19.3-2noble.20261025.194541 | amd64 |
| ros-kilted-ament-package | 0.17.3-1noble.20260410.094853 | amd64 |
| ros-kilted-ament-pep257 | 0.19.3-2noble.20261025.182556 | amd64 |
| ros-kilted-ament-uncrustify | 0.19.3-2noble.20261025.193336 | amd64 |
| ros-kilted-ament-xmllint | 0.19.3-2noble.20261025.182611 | amd64 |
| ros-kilted-angles | 1.16.1-1noble.20261025.185954 | amd64 |
| ros-kilted-apriltag-msgs | 2.0.1-5noble.20261125.111001 | amd64 |
| ros-kilted-aruco-msgs | 5.0.6-1noble.20261125.114211 | amd64 |
| ros-kilted-aruco-opencv-msgs | 6.1.2-1noble.20261125.114211 | amd64 |
| ros-kilted-builtin-interfaces | 2.3.2-1noble.20261125.020250 | amd64 |
| ros-kilted-class-loader | 2.8.1-1noble.20261127.224638 | amd64 |
| ros-kilted-common-interfaces | 5.5.3-1noble.20261125.120350 | amd64 |
| ros-kilted-composition | 0.36.6-1noble.20261127.233256 | amd64 |
| ros-kilted-composition-interfaces | 2.3.2-1noble.20261125.111232 | amd64 |
| ros-kilted-console-bridge-vendor | 1.8.0-2noble.20261025.184050 | amd64 |
| ros-kilted-cv-bridge | 4.1.0-2noble.20261127.235117 | amd64 |
| ros-kilted-cyclonedds | 0.10.5-2noble.20261025.192428 | amd64 |
| ros-kilted-demo-nodes-cpp | 0.36.6-1noble.20261127.232951 | amd64 |
| ros-kilted-demo-nodes-cpp-native | 0.36.6-1noble.20261128.011356 | amd64 |
| ros-kilted-demo-nodes-py | 0.36.6-1noble.20261127.230840 | amd64 |
| ros-kilted-depthimage-to-laserscan | 2.5.1-3noble.20261127.232606 | amd64 |
| ros-kilted-desktop | 0.12.0-2noble.20261129.002549 | amd64 |
| ros-kilted-diagnostic-msgs | 5.5.3-1noble.20261125.113020 | amd64 |
| ros-kilted-diagnostic-updater | 4.3.7-1noble.20261127.232113 | amd64 |
| ros-kilted-dummy-map-server | 0.36.6-1noble.20261127.235002 | amd64 |
| ros-kilted-dummy-robot-bringup | 0.36.6-1noble.20261128.004854 | amd64 |
| ros-kilted-dummy-sensors | 0.36.6-1noble.20261127.235154 | amd64 |
| ros-kilted-eigen3-cmake-module | 0.4.0-2noble.20261025.190430 | amd64 |
| ros-kilted-example-interfaces | 0.13.1-1noble.20261125.111352 | amd64 |
| ros-kilted-examples-rclcpp-minimal-action-client | 0.20.7-1noble.20261127.232251 | amd64 |
| ros-kilted-examples-rclcpp-minimal-action-server | 0.20.7-1noble.20261127.232308 | amd64 |
| ros-kilted-examples-rclcpp-minimal-client | 0.20.7-1noble.20261127.232214 | amd64 |
| ros-kilted-examples-rclcpp-minimal-composition | 0.20.7-1noble.20261127.233444 | amd64 |
| ros-kilted-examples-rclcpp-minimal-publisher | 0.20.7-1noble.20261127.235623 | amd64 |
| ros-kilted-examples-rclcpp-minimal-service | 0.20.7-1noble.20261127.232458 | amd64 |
| ros-kilted-examples-rclcpp-minimal-subscriber | 0.20.7-1noble.20261127.233516 | amd64 |
| ros-kilted-examples-rclcpp-minimal-timer | 0.20.7-1noble.20261127.235647 | amd64 |
| ros-kilted-examples-rclcpp-multithreaded-executor | 0.20.7-1noble.20261127.235708 | amd64 |
| ros-kilted-examples-rclpy-executors | 0.20.7-1noble.20261127.230904 | amd64 |
| ros-kilted-examples-rclpy-minimal-action-client | 0.20.7-1noble.20261127.230658 | amd64 |
| ros-kilted-examples-rclpy-minimal-action-server | 0.20.7-1noble.20261127.231313 | amd64 |
| ros-kilted-examples-rclpy-minimal-client | 0.20.7-1noble.20261127.231350 | amd64 |
| ros-kilted-examples-rclpy-minimal-publisher | 0.20.7-1noble.20261127.231317 | amd64 |
| ros-kilted-examples-rclpy-minimal-service | 0.20.7-1noble.20261127.231343 | amd64 |
| ros-kilted-examples-rclpy-minimal-subscriber | 0.20.7-1noble.20261127.231323 | amd64 |
| ros-kilted-fastcdr | 2.3.8-1noble.20261124.134126 | amd64 |
| ros-kilted-fastdds | 3.2.6-1noble.20261127.204310 | amd64 |
| ros-kilted-filters | 2.2.2-1noble.20261127.235726 | amd64 |
| ros-kilted-foonathan-memory-vendor | 1.3.1-3noble.20261025.172227 | amd64 |
| ros-kilted-geographic-msgs | 1.0.6-2noble.20261125.120430 | amd64 |
| ros-kilted-geometry-msgs | 5.5.3-1noble.20261125.111756 | amd64 |
| ros-kilted-geometry2 | 0.41.10-1noble.20261127.234151 | amd64 |
| ros-kilted-gmock-vendor | 1.15.1-2noble.20261025.191811 | amd64 |
| ros-kilted-grid-map-core | 2.4.0-1noble.20261025.183921 | amd64 |
| ros-kilted-grid-map-cv | 2.4.0-1noble.20261128.000455 | amd64 |
| ros-kilted-grid-map-msgs | 2.4.0-1noble.20261127.232548 | amd64 |
| ros-kilted-grid-map-ros | 2.4.0-1noble.20261128.012601 | amd64 |
| ros-kilted-gtest-vendor | 1.15.1-2noble.20261025.172949 | amd64 |
| ros-kilted-gtsam | 4.3.1-4noble.20261025.173001 | amd64 |
| ros-kilted-gz-cmake-vendor | 0.3.7-1noble.20261118.221307 | amd64 |
| ros-kilted-gz-math-vendor | 0.2.10-1noble.20261126.052215 | amd64 |
| ros-kilted-gz-utils-vendor | 0.3.3-1noble.20261120.145525 | amd64 |
| ros-kilted-iceoryx-binding-c | 2.0.5-6noble.20261025.192226 | amd64 |
| ros-kilted-iceoryx-hoofs | 2.0.5-6noble.20261025.173035 | amd64 |
| ros-kilted-iceoryx-posh | 2.0.5-6noble.20261025.191821 | amd64 |
| ros-kilted-image-geometry | 4.1.0-2noble.20261127.224311 | amd64 |
| ros-kilted-image-tools | 0.36.6-1noble.20261127.233605 | amd64 |
| ros-kilted-image-transport | 6.1.4-1noble.20261127.232559 | amd64 |
| ros-kilted-interactive-markers | 2.7.1-1noble.20261127.234317 | amd64 |
| ros-kilted-intra-process-demo | 0.36.6-1noble.20261127.235312 | amd64 |
| ros-kilted-joy | 3.3.0-3noble.20261127.232618 | amd64 |
| ros-kilted-kdl-parser | 2.12.1-2noble.20261127.225803 | amd64 |
| ros-kilted-keyboard-handler | 0.4.0-2noble.20261025.190604 | amd64 |
| ros-kilted-laser-geometry | 2.10.2-1noble.20261127.232128 | amd64 |
| ros-kilted-launch | 3.8.10-1noble.20261025.183737 | amd64 |
| ros-kilted-launch-ros | 0.28.7-1noble.20261127.231408 | amd64 |
| ros-kilted-launch-testing | 3.8.10-1noble.20261025.193442 | amd64 |
| ros-kilted-launch-testing-ament-cmake | 3.8.10-1noble.20261025.193619 | amd64 |
| ros-kilted-launch-testing-ros | 0.28.7-1noble.20261127.231533 | amd64 |
| ros-kilted-launch-xml | 3.8.10-1noble.20261025.193240 | amd64 |
| ros-kilted-launch-yaml | 3.8.10-1noble.20261025.193256 | amd64 |
| ros-kilted-libcurl-vendor | 3.7.1-1noble.20261025.185034 | amd64 |
| ros-kilted-libg2o | 2020.5.29-6noble.20261025.190627 | amd64 |
| ros-kilted-liblz4-vendor | 0.32.0-2noble.20261025.185040 | amd64 |
| ros-kilted-libnabo | 1.1.1-2noble.20261025.173131 | amd64 |
| ros-kilted-libpointmatcher | 1.4.1-2noble.20261025.192239 | amd64 |
| ros-kilted-libstatistics-collector | 2.0.1-2noble.20261127.225524 | amd64 |
| ros-kilted-libyaml-vendor | 1.7.1-2noble.20261025.185041 | amd64 |
| ros-kilted-lifecycle | 0.36.6-1noble.20261128.003351 | amd64 |
| ros-kilted-lifecycle-msgs | 2.3.2-1noble.20261125.112014 | amd64 |
| ros-kilted-logging-demo | 0.36.6-1noble.20261127.234602 | amd64 |
| ros-kilted-map-msgs | 2.5.0-2noble.20261125.114703 | amd64 |
| ros-kilted-mcap-vendor | 0.32.0-2noble.20261025.185911 | amd64 |
| ros-kilted-message-filters | 7.1.12-1noble.20261127.232130 | amd64 |
| ros-kilted-nav-msgs | 5.5.3-1noble.20261125.113313 | amd64 |
| ros-kilted-nav2-msgs | 1.4.2-1noble.20261128.010954 | amd64 |
| ros-kilted-octomap-msgs | 2.0.1-2noble.20261125.114717 | amd64 |
| ros-kilted-orocos-kdl-vendor | 0.7.1-1noble.20261025.190740 | amd64 |
| ros-kilted-osrf-pycommon | 2.1.6-1noble.20261025.174909 | amd64 |
| ros-kilted-pcl-conversions | 2.11.0-1noble.20261127.232437 | amd64 |
| ros-kilted-pcl-msgs | 1.0.0-9noble.20261125.114824 | amd64 |
| ros-kilted-pcl-ros | 2.11.0-1noble.20261128.010108 | amd64 |
| ros-kilted-pendulum-control | 0.36.6-1noble.20261128.004330 | amd64 |
| ros-kilted-pendulum-msgs | 0.36.6-1noble.20261125.104635 | amd64 |
| ros-kilted-pluginlib | 5.6.4-1noble.20261127.224951 | amd64 |
| ros-kilted-point-cloud-transport | 5.1.9-1noble.20261127.232556 | amd64 |
| ros-kilted-pybind11-vendor | 3.2.0-2noble.20261025.185558 | amd64 |
| ros-kilted-python-orocos-kdl-vendor | 0.7.1-1noble.20261025.190959 | amd64 |
| ros-kilted-python-qt-binding | 2.3.2-1noble.20261025.183936 | amd64 |
| ros-kilted-qt-dotgraph | 2.9.3-1noble.20261025.193329 | amd64 |
| ros-kilted-qt-gui | 2.9.3-1noble.20261025.191542 | amd64 |
| ros-kilted-qt-gui-cpp | 2.9.3-1noble.20261127.225404 | amd64 |
| ros-kilted-qt-gui-py-common | 2.9.3-1noble.20261025.184835 | amd64 |
| ros-kilted-quality-of-service-demo-cpp | 0.36.6-1noble.20261127.233314 | amd64 |
| ros-kilted-quality-of-service-demo-py | 0.36.6-1noble.20261127.231505 | amd64 |
| ros-kilted-rcl | 10.1.5-1noble.20261127.225204 | amd64 |
| ros-kilted-rcl-action | 10.1.5-1noble.20261127.225505 | amd64 |
| ros-kilted-rcl-interfaces | 2.3.2-1noble.20261125.104707 | amd64 |
| ros-kilted-rcl-lifecycle | 10.1.5-1noble.20261127.225506 | amd64 |
| ros-kilted-rcl-logging-interface | 3.2.4-1noble.20261127.224659 | amd64 |
| ros-kilted-rcl-logging-spdlog | 3.2.4-1noble.20261127.224907 | amd64 |
| ros-kilted-rcl-yaml-param-parser | 10.1.5-1noble.20261127.224707 | amd64 |
| ros-kilted-rclcpp | 29.5.12-1noble.20261127.225927 | amd64 |
| ros-kilted-rclcpp-action | 29.5.12-1noble.20261127.232107 | amd64 |
| ros-kilted-rclcpp-components | 29.5.12-1noble.20261127.232149 | amd64 |
| ros-kilted-rclcpp-lifecycle | 29.5.12-1noble.20261127.235518 | amd64 |
| ros-kilted-rclpy | 9.1.8-1noble.20261127.225922 | amd64 |
| ros-kilted-rcpputils | 2.13.6-1noble.20261025.193508 | amd64 |
| ros-kilted-rcutils | 6.9.12-1noble.20261025.191012 | amd64 |
| ros-kilted-resource-retriever | 3.7.1-1noble.20261127.224734 | amd64 |
| ros-kilted-rmw | 7.8.3-1noble.20261103.143837 | amd64 |
| ros-kilted-rmw-cyclonedds-cpp | 4.0.4-1noble.20261125.120758 | amd64 |
| ros-kilted-rmw-dds-common | 5.0.0-1noble.20261125.115157 | amd64 |
| ros-kilted-rmw-fastrtps-cpp | 9.3.6-1noble.20261127.222508 | amd64 |
| ros-kilted-rmw-fastrtps-shared-cpp | 9.3.6-1noble.20261127.221607 | amd64 |
| ros-kilted-rmw-implementation | 3.0.9-1noble.20261127.223205 | amd64 |
| ros-kilted-rmw-implementation-cmake | 7.8.3-1noble.20261025.191147 | amd64 |
| ros-kilted-rmw-security-common | 7.8.3-1noble.20261103.144152 | amd64 |
| ros-kilted-rmw-test-fixture | 0.14.8-1noble.20261103.144153 | amd64 |
| ros-kilted-rmw-test-fixture-implementation | 0.14.8-1noble.20261127.223546 | amd64 |
| ros-kilted-robot-state-publisher | 3.4.4-1noble.20261127.233748 | amd64 |
| ros-kilted-ros-base | 0.12.0-2noble.20261128.022411 | amd64 |
| ros-kilted-ros-core | 0.12.0-2noble.20261128.011157 | amd64 |
| ros-kilted-ros-environment | 4.3.1-1noble.20261024.195835 | amd64 |
| ros-kilted-ros-workspace | 1.0.3-7noble.20261024.192914 | amd64 |
| ros-kilted-ros2action | 0.38.6-1noble.20261127.232156 | amd64 |
| ros-kilted-ros2bag | 0.32.0-2noble.20261128.010705 | amd64 |
| ros-kilted-ros2cli | 0.38.6-1noble.20261127.231549 | amd64 |
| ros-kilted-ros2cli-common-extensions | 0.4.1-1noble.20261128.011044 | amd64 |
| ros-kilted-ros2component | 0.38.6-1noble.20261128.010353 | amd64 |
| ros-kilted-ros2doctor | 0.38.6-1noble.20261127.232017 | amd64 |
| ros-kilted-ros2interface | 0.38.6-1noble.20261128.005209 | amd64 |
| ros-kilted-ros2launch | 0.28.7-1noble.20261128.010446 | amd64 |
| ros-kilted-ros2lifecycle | 0.38.6-1noble.20261127.232330 | amd64 |
| ros-kilted-ros2multicast | 0.38.6-1noble.20261128.010050 | amd64 |
| ros-kilted-ros2node | 0.38.6-1noble.20261127.232011 | amd64 |
| ros-kilted-ros2param | 0.38.6-1noble.20261127.232330 | amd64 |
| ros-kilted-ros2pkg | 0.38.6-1noble.20261128.010219 | amd64 |
| ros-kilted-ros2plugin | 5.6.4-1noble.20261128.010421 | amd64 |
| ros-kilted-ros2run | 0.38.6-1noble.20261128.010501 | amd64 |
| ros-kilted-ros2service | 0.38.6-1noble.20261127.232202 | amd64 |
| ros-kilted-ros2topic | 0.38.6-1noble.20261127.232011 | amd64 |
| ros-kilted-rosbag2 | 0.32.0-2noble.20261128.022255 | amd64 |
| ros-kilted-rosbag2-compression | 0.32.0-2noble.20261128.005056 | amd64 |
| ros-kilted-rosbag2-compression-zstd | 0.32.0-2noble.20261128.005653 | amd64 |
| ros-kilted-rosbag2-cpp | 0.32.0-2noble.20261128.004329 | amd64 |
| ros-kilted-rosbag2-interfaces | 0.32.0-2noble.20261125.104948 | amd64 |
| ros-kilted-rosbag2-py | 0.32.0-2noble.20261128.010114 | amd64 |
| ros-kilted-rosbag2-storage | 0.32.0-2noble.20261128.003826 | amd64 |
| ros-kilted-rosbag2-storage-default-plugins | 0.32.0-2noble.20261128.022118 | amd64 |
| ros-kilted-rosbag2-storage-mcap | 0.32.0-2noble.20261128.004315 | amd64 |
| ros-kilted-rosbag2-storage-sqlite3 | 0.32.0-2noble.20261128.004312 | amd64 |
| ros-kilted-rosbag2-transport | 0.32.0-2noble.20261128.005448 | amd64 |
| ros-kilted-rosgraph-msgs | 2.3.2-1noble.20261125.120058 | amd64 |
| ros-kilted-rosidl-adapter | 4.9.9-1noble.20261103.142518 | amd64 |
| ros-kilted-rosidl-cli | 4.9.9-1noble.20261103.141629 | amd64 |
| ros-kilted-rosidl-cmake | 4.9.9-1noble.20261103.143311 | amd64 |
| ros-kilted-rosidl-core-generators | 0.3.2-1noble.20261124.135637 | amd64 |
| ros-kilted-rosidl-core-runtime | 0.3.2-1noble.20261124.135242 | amd64 |
| ros-kilted-rosidl-default-generators | 1.7.2-1noble.20261125.094708 | amd64 |
| ros-kilted-rosidl-default-runtime | 1.7.2-1noble.20261125.093402 | amd64 |
| ros-kilted-rosidl-dynamic-typesupport | 0.3.1-2noble.20261103.143348 | amd64 |
| ros-kilted-rosidl-dynamic-typesupport-fastrtps | 0.4.2-1noble.20261127.221608 | amd64 |
| ros-kilted-rosidl-generator-c | 4.9.9-1noble.20261104.075942 | amd64 |
| ros-kilted-rosidl-generator-cpp | 4.9.9-1noble.20261104.080543 | amd64 |
| ros-kilted-rosidl-generator-py | 0.24.2-1noble.20261104.080913 | amd64 |
| ros-kilted-rosidl-generator-rs | 0.5.0-1noble.20261104.080910 | amd64 |
| ros-kilted-rosidl-generator-type-description | 4.9.9-1noble.20261103.143058 | amd64 |
| ros-kilted-rosidl-parser | 4.9.9-1noble.20261103.142800 | amd64 |
| ros-kilted-rosidl-pycommon | 4.9.9-1noble.20261103.143052 | amd64 |
| ros-kilted-rosidl-runtime-c | 4.9.9-1noble.20261103.142457 | amd64 |
| ros-kilted-rosidl-runtime-cpp | 4.9.9-1noble.20261103.142828 | amd64 |
| ros-kilted-rosidl-runtime-py | 0.14.3-1noble.20261103.143121 | amd64 |
| ros-kilted-rosidl-typesupport-c | 3.3.3-2noble.20261104.080630 | amd64 |
| ros-kilted-rosidl-typesupport-cpp | 3.3.3-2noble.20261104.082603 | amd64 |
| ros-kilted-rosidl-typesupport-fastrtps-c | 3.8.3-1noble.20261124.134842 | amd64 |
| ros-kilted-rosidl-typesupport-fastrtps-cpp | 3.8.3-1noble.20261124.134414 | amd64 |
| ros-kilted-rosidl-typesupport-interface | 4.9.9-1noble.20261103.141639 | amd64 |
| ros-kilted-rosidl-typesupport-introspection-c | 4.9.9-1noble.20261104.080429 | amd64 |
| ros-kilted-rosidl-typesupport-introspection-cpp | 4.9.9-1noble.20261104.080929 | amd64 |
| ros-kilted-rpyutils | 0.6.3-1noble.20261025.175233 | amd64 |
| ros-kilted-rqt-action | 2.3.0-2noble.20261128.080830 | amd64 |
| ros-kilted-rqt-bag | 2.0.4-1noble.20261128.010745 | amd64 |
| ros-kilted-rqt-bag-plugins | 2.0.4-1noble.20261128.022407 | amd64 |
| ros-kilted-rqt-common-plugins | 1.2.0-4noble.20261128.081040 | amd64 |
| ros-kilted-rqt-console | 2.3.2-1noble.20261128.010815 | amd64 |
| ros-kilted-rqt-graph | 1.7.1-1noble.20261128.010917 | amd64 |
| ros-kilted-rqt-gui | 1.9.3-1noble.20261127.231556 | amd64 |
| ros-kilted-rqt-gui-cpp | 1.9.3-1noble.20261127.231159 | amd64 |
| ros-kilted-rqt-gui-py | 1.9.3-1noble.20261128.010531 | amd64 |
| ros-kilted-rqt-image-view | 1.3.3-1noble.20261128.000101 | amd64 |
| ros-kilted-rqt-msg | 1.6.2-1noble.20261128.010918 | amd64 |
| ros-kilted-rqt-plot | 1.6.4-1noble.20261128.010935 | amd64 |
| ros-kilted-rqt-publisher | 1.9.1-4noble.20261128.010937 | amd64 |
| ros-kilted-rqt-py-common | 1.9.3-1noble.20261127.231548 | amd64 |
| ros-kilted-rqt-py-console | 1.4.1-1noble.20261128.010950 | amd64 |
| ros-kilted-rqt-reconfigure | 1.7.1-1noble.20261128.010926 | amd64 |
| ros-kilted-rqt-service-caller | 1.4.1-2noble.20261128.011207 | amd64 |
| ros-kilted-rqt-shell | 1.3.1-2noble.20261128.011217 | amd64 |
| ros-kilted-rqt-srv | 1.3.0-2noble.20261128.011107 | amd64 |
| ros-kilted-rqt-topic | 1.8.2-1noble.20261128.010757 | amd64 |
| ros-kilted-rtabmap | 0.23.14-1noble.20261128.000453 | amd64 |
| ros-kilted-rtabmap-conversions | 0.23.13-1noble.20261128.011158 | amd64 |
| ros-kilted-rtabmap-launch | 0.23.13-1noble.20261129.004441 | amd64 |
| ros-kilted-rtabmap-msgs | 0.23.13-1noble.20261125.115652 | amd64 |
| ros-kilted-rtabmap-odom | 0.23.13-1noble.20261128.023208 | amd64 |
| ros-kilted-rtabmap-rviz-plugins | 0.23.13-1noble.20261129.003315 | amd64 |
| ros-kilted-rtabmap-slam | 0.23.13-1noble.20261128.023213 | amd64 |
| ros-kilted-rtabmap-sync | 0.23.13-1noble.20261128.012638 | amd64 |
| ros-kilted-rtabmap-util | 0.23.13-1noble.20261128.020217 | amd64 |
| ros-kilted-rtabmap-viz | 0.23.13-1noble.20261128.020215 | amd64 |
| ros-kilted-rttest | 0.18.4-1noble.20261025.191255 | amd64 |
| ros-kilted-rviz-assimp-vendor | 15.0.17-1noble.20261128.223001 | amd64 |
| ros-kilted-rviz-common | 15.0.17-1noble.20261128.230427 | amd64 |
| ros-kilted-rviz-default-plugins | 15.0.17-1noble.20261128.235122 | amd64 |
| ros-kilted-rviz-ogre-vendor | 15.0.17-1noble.20261128.222824 | amd64 |
| ros-kilted-rviz-rendering | 15.0.17-1noble.20261128.224909 | amd64 |
| ros-kilted-rviz-resource-interfaces | 15.0.17-1noble.20261128.222623 | amd64 |
| ros-kilted-rviz2 | 15.0.17-1noble.20261129.002503 | amd64 |
| ros-kilted-sdl2-vendor | 3.3.0-3noble.20261025.191300 | amd64 |
| ros-kilted-sensor-msgs | 5.5.3-1noble.20261125.113615 | amd64 |
| ros-kilted-sensor-msgs-py | 5.5.3-1noble.20261125.120235 | amd64 |
| ros-kilted-service-msgs | 2.3.2-1noble.20261125.092008 | amd64 |
| ros-kilted-shape-msgs | 5.5.3-1noble.20261125.114909 | amd64 |
| ros-kilted-spdlog-vendor | 1.7.0-2noble.20261025.185408 | amd64 |
| ros-kilted-sqlite3-vendor | 0.32.0-2noble.20261025.185626 | amd64 |
| ros-kilted-sros2 | 0.15.5-1noble.20261127.232024 | amd64 |
| ros-kilted-sros2-cmake | 0.15.5-1noble.20261128.010245 | amd64 |
| ros-kilted-statistics-msgs | 2.3.2-1noble.20261125.105051 | amd64 |
| ros-kilted-std-msgs | 5.5.3-1noble.20261125.105122 | amd64 |
| ros-kilted-std-srvs | 5.5.3-1noble.20261125.115454 | amd64 |
| ros-kilted-stereo-msgs | 5.5.3-1noble.20261125.114852 | amd64 |
| ros-kilted-tango-icons-vendor | 0.4.1-1noble.20261025.191427 | amd64 |
| ros-kilted-teleop-twist-joy | 2.6.5-1noble.20261127.234511 | amd64 |
| ros-kilted-teleop-twist-keyboard | 2.4.1-1noble.20261127.231708 | amd64 |
| ros-kilted-tf2 | 0.41.10-1noble.20261127.224348 | amd64 |
| ros-kilted-tf2-bullet | 0.41.10-1noble.20261127.233652 | amd64 |
| ros-kilted-tf2-eigen | 0.41.10-1noble.20261127.233650 | amd64 |
| ros-kilted-tf2-eigen-kdl | 0.41.10-1noble.20261127.224855 | amd64 |
| ros-kilted-tf2-geometry-msgs | 0.41.10-1noble.20261127.233700 | amd64 |
| ros-kilted-tf2-kdl | 0.41.10-1noble.20261127.233701 | amd64 |
| ros-kilted-tf2-msgs | 0.41.10-1noble.20261125.113612 | amd64 |
| ros-kilted-tf2-py | 0.41.10-1noble.20261127.231752 | amd64 |
| ros-kilted-tf2-ros | 0.41.10-1noble.20261127.233009 | amd64 |
| ros-kilted-tf2-ros-py | 0.41.10-1noble.20261127.232135 | amd64 |
| ros-kilted-tf2-sensor-msgs | 0.41.10-1noble.20261127.233711 | amd64 |
| ros-kilted-tf2-tools | 0.41.10-1noble.20261127.232250 | amd64 |
| ros-kilted-tinyxml2-vendor | 0.10.1-1noble.20261025.191508 | amd64 |
| ros-kilted-tlsf | 0.10.2-1noble.20261025.191553 | amd64 |
| ros-kilted-tlsf-cpp | 0.18.4-1noble.20261128.003912 | amd64 |
| ros-kilted-topic-monitor | 0.36.6-1noble.20261127.231520 | amd64 |
| ros-kilted-tracetools | 8.6.1-1noble.20261113.155408 | amd64 |
| ros-kilted-trajectory-msgs | 5.5.3-1noble.20261125.113710 | amd64 |
| ros-kilted-turtlesim | 1.9.4-1noble.20261127.232348 | amd64 |
| ros-kilted-turtlesim-msgs | 1.9.4-1noble.20261125.105156 | amd64 |
| ros-kilted-type-description-interfaces | 2.3.2-1noble.20261125.092414 | amd64 |
| ros-kilted-uncrustify-vendor | 3.1.0-2noble.20261025.185508 | amd64 |
| ros-kilted-unique-identifier-msgs | 2.7.1-1noble.20261124.135831 | amd64 |
| ros-kilted-urdf | 2.12.3-1noble.20261127.225616 | amd64 |
| ros-kilted-urdf-parser-plugin | 2.12.3-1noble.20261127.224747 | amd64 |
| ros-kilted-urdfdom | 5.0.0-1noble.20261025.192348 | amd64 |
| ros-kilted-urdfdom-headers | 1.1.2-1noble.20261025.175546 | amd64 |
| ros-kilted-visualization-msgs | 5.5.3-1noble.20261125.114520 | amd64 |
| ros-kilted-yaml-cpp-vendor | 9.1.0-2noble.20261025.185606 | amd64 |
| ros-kilted-zstd-vendor | 0.32.0-2noble.20261025.185632 | amd64 |
| ros2-apt-source | 1.3.0~noble | all |
| rpcsvc-proto | 1.4.2-0ubuntu7 | amd64 |
| rsync | 3.2.8-0ubuntu0.24.04.1 | amd64 |
| rsyslog | 8.2312.0-3ubuntu9.6 | amd64 |
| run-one | 1.17-0ubuntu2 | all |
| sed | 4.9-2ubuntu0.24.04.1 | amd64 |
| sensible-utils | 0.0.22 | all |
| session-migration | 0.3.9build1 | amd64 |
| sgml-base | 1.31 | all |
| shared-mime-info | 2.4-4 | amd64 |
| shiboken2 | 5.15.13-1 | amd64 |
| show-motd | 3.12 | all |
| sip-dev | 4.19.25+dfsg-5build3 | amd64 |
| snapd | 2.76.3+ubuntu24.04 | amd64 |
| software-properties-common | 0.99.49.4 | all |
| squashfs-tools | 1:4.6.1-1build1 | amd64 |
| subversion | 1.14.3-1build4 | amd64 |
| sudo | 1.9.15p5-3ubuntu5.24.04.4 | amd64 |
| systemd | 255.4-1ubuntu8.19 | amd64 |
| systemd-dev | 255.4-1ubuntu8.19 | all |
| systemd-hwe-hwdb | 255.1.7 | all |
| systemd-resolved | 255.4-1ubuntu8.19 | amd64 |
| systemd-sysv | 255.4-1ubuntu8.19 | amd64 |
| systemd-timesyncd | 255.4-1ubuntu8.19 | amd64 |
| sysvinit-utils | 3.08-6ubuntu3 | amd64 |
| tango-icon-theme | 0.8.90-11 | all |
| tar | 1.35+dfsg-3ubuntu0.4 | amd64 |
| tcl | 8.6.14build1 | amd64 |
| tcl-dev | 8.6.14build1 | amd64 |
| tcl8.6 | 8.6.14+dfsg-1build1 | amd64 |
| tcl8.6-dev | 8.6.14+dfsg-1build1 | amd64 |
| time | 1.9-0.2build1 | amd64 |
| tk | 8.6.14build1 | amd64 |
| tk-dev | 8.6.14build1 | amd64 |
| tk8.6 | 8.6.14-1build1 | amd64 |
| tk8.6-blt2.5 | 2.5.3+dfsg-7build1 | amd64 |
| tk8.6-dev | 8.6.14-1build1 | amd64 |
| tmux | 3.4-1ubuntu0.1 | amd64 |
| tzdata | 2026f-0ubuntu0.24.04.1 | all |
| ubuntu-keyring | 2023.11.28.1 | all |
| ubuntu-minimal | 1.539.2 | amd64 |
| ubuntu-mono | 24.04-0ubuntu1 | all |
| ubuntu-pro-client | 37.2ubuntu~24.04.1 | amd64 |
| ubuntu-pro-client-l10n | 37.2ubuntu~24.04.1 | amd64 |
| ubuntu-release-upgrader-core | 1:24.04.29 | all |
| ubuntu-wsl | 1.539.2 | amd64 |
| ucf | 3.0043+nmu1 | all |
| udev | 255.4-1ubuntu8.19 | amd64 |
| unattended-upgrades | 2.9.1+nmu4ubuntu1 | all |
| uncrustify | 0.78.1+dfsg1-1 | amd64 |
| unicode-data | 15.1.0-1 | all |
| unixodbc-common | 2.3.12-1ubuntu0.24.04.1 | all |
| unixodbc-dev | 2.3.12-1ubuntu0.24.04.1 | amd64 |
| update-manager-core | 1:24.04.12 | all |
| update-motd | 3.12 | all |
| usb-modeswitch | 2.6.1-3ubuntu3 | amd64 |
| usb-modeswitch-data | 20191128-6 | all |
| usb.ids | 2024.03.18-1 | all |
| util-linux | 2.39.3-9ubuntu6.7 | amd64 |
| uuid-dev | 2.39.3-9ubuntu6.7 | amd64 |
| uuid-runtime | 2.39.3-9ubuntu6.7 | amd64 |
| va-driver-all | 2.20.0-2ubuntu0.2 | amd64 |
| vdpau-driver-all | 1.5-2build1 | amd64 |
| vim | 2:9.1.0016-1ubuntu7.20 | amd64 |
| vim-common | 2:9.1.0016-1ubuntu7.20 | all |
| vim-runtime | 2:9.1.0016-1ubuntu7.20 | all |
| vim-tiny | 2:9.1.0016-1ubuntu7.20 | amd64 |
| vtk9 | 9.1.0+really9.1.0+dfsg2-7.1build3 | amd64 |
| wget | 1.21.4-1ubuntu4.5 | amd64 |
| whiptail | 0.52.24-2ubuntu2 | amd64 |
| wpasupplicant | 2:2.10-21ubuntu0.4 | amd64 |
| wsl-pro-service | 0.1.18~24.04.4 | amd64 |
| wsl-setup | 0.5.10~24.04.2 | amd64 |
| x11-common | 1:7.7+23ubuntu3 | all |
| x11-utils | 7.7+6build2 | amd64 |
| x11proto-dev | 2023.2-1 | all |
| xauth | 1:1.1.2-1build1 | amd64 |
| xdg-user-dirs | 0.18-1build1 | amd64 |
| xkb-data | 2.41-2ubuntu1.1 | all |
| xml-core | 0.19 | all |
| xorg-sgml-doctools | 1:1.11-1.1 | all |
| xtrans-dev | 1.4.0-1 | all |
| xxd | 2:9.1.0016-1ubuntu7.20 | amd64 |
| xz-utils | 5.6.1+really5.4.5-1ubuntu0.4 | amd64 |
| zlib1g | 1:1.3.dfsg-3.1ubuntu2.3 | amd64 |
| zlib1g-dev | 1:1.3.dfsg-3.1ubuntu2.3 | amd64 |
