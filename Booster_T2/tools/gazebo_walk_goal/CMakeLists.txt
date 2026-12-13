cmake_minimum_required(VERSION 3.16)
project(GazeboWalkGoal LANGUAGES CXX)

find_package(gz-gui9 REQUIRED)
find_package(gz-transport14 REQUIRED)
find_package(gz-msgs11 REQUIRED)
find_package(Qt5 REQUIRED COMPONENTS Core)

set(CMAKE_AUTORCC ON)
add_library(GazeboWalkGoal SHARED GazeboWalkGoal.cc GazeboWalkGoal.qrc)
target_compile_features(GazeboWalkGoal PRIVATE cxx_std_17)
target_link_libraries(GazeboWalkGoal PRIVATE
  gz-gui9::gz-gui9 gz-transport14::gz-transport14 gz-msgs11::gz-msgs11 Qt5::Core)
