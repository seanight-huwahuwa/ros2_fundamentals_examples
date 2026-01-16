#!/bin/bash

# Launch publisher and subscriber nodes with cleanup handling
cleanup() {
    echo "Shutting down nodes..."
    ros2 daemon stop
    sleep 1
    ros2 daemon start
    echo "Nodes shut down."
    kill 0
    exit
}

trap 'cleanup' SIGINT

echo "Starting publisher and subscriber nodes..."
ros2 run ros2_fundamentals_examples py_minimal_publisher.py &
sleep 2
ros2 run ros2_fundamentals_examples py_minimal_subscriber.py