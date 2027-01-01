Change access to serial port
sudo usermod -aG dialout $USER

Start up the venv (if from non-vscode you need to run this at the project root source .venv/bin/activate)
- lerobot-find-port
- lerobot-calibrate --robot.type=so101_follower --robot.port=/dev/ttyACM0 --robot.id=lani
-> Calibration saved to /home/alex/.cache/huggingface/lerobot/calibration/robots/so_follower/lani.json

Run the first script
python move.py