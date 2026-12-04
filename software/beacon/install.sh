#!/usr/bin/env bash
set -eo pipefail; [[ $TRACE ]] && set -x

# install pip packages globally
sudo pip install --quiet -r requirements.txt --break-system-packages
echo "=> Installed pip packages"

cat << EOF | sudo tee /etc/systemd/system/stratopi-beacon.service > /dev/null
[Unit]
Description=StratoPi beacon

[Service]
User=root
WorkingDirectory=/home/pi/stratopi/software/beacon
ExecStart=/usr/bin/python /home/pi/stratopi/software/beacon/app.py
Restart=always
RestartSec=5
LogNamespace=stratopi
StandardOutput=journal
StandardError=journal
EnvironmentFile=/etc/environment

[Install]
WantedBy=multi-user.target
EOF
echo "=> Created systemd service 'stratopi-beacon.service'"

sudo systemctl daemon-reload
echo "=> Reloaded systemctl daemon"
sudo systemctl enable stratopi-beacon.service
echo "=> Enabled systemd service 'stratopi-beacon.service'"
sudo systemctl restart stratopi-beacon.service
echo "=> Restarted systemd service 'stratopi-beacon.service'"
