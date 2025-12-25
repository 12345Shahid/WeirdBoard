#!/bin/bash

# WeirdBoard Backend Tester 🧪

echo "--- Testing Boards ---"
curl -s http://localhost:8001/api/boards/ | grep "Pradhan Takhti"
if [ $? -eq 0 ]; then
    echo "✅ Boards are looking good!"
else
    echo "❌ Boards missing. Make sure server is running."
fi

echo "--- Testing Tasks ---"
curl -s http://localhost:8001/api/tasks/ | grep "Learn more weird things"
if [ $? -eq 0 ]; then
    echo "✅ Tasks are there!"
else
    echo "❌ Tasks missing."
fi

echo "--- Testing Task Status Update ---"
# We try to update a task status
curl -s -X PATCH -H "Content-Type: application/json" -d '{"awastha": "xatam"}' http://localhost:8001/api/tasks/1/ | grep "xatam"
if [ $? -eq 0 ]; then
    echo "✅ Status update works!"
else
    echo "❌ Status update failed."
fi
