#!/bin/sh
# Forced command for SSH logins to the initramfs. The only action available is
# to answer the pending disk passphrase prompt; when the disk unlocks, boot
# continues and the connection closes.
echo
echo "Enter the disk encryption passphrase to continue booting this host."
echo
exec systemd-tty-ask-password-agent --query --watch
