#!/bin/sh
set -eu

install -d -m 755 /etc/ssh/sshd_config.d
cat > /etc/ssh/sshd_config.d/00-devcontainer.conf <<'EOF'
Port 2222
PubkeyAuthentication yes
PasswordAuthentication no
KbdInteractiveAuthentication no
PermitRootLogin no
AllowUsers dev
EOF
chmod 644 /etc/ssh/sshd_config.d/00-devcontainer.conf

ssh-keygen -A

install -d -o dev -g dev -m 700 /home/dev/.ssh
install -o dev -g dev -m 600 /run/host-authorized_keys /home/dev/.ssh/authorized_keys

/usr/sbin/sshd -t
exec /usr/sbin/sshd
