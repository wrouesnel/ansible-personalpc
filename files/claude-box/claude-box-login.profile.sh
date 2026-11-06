# ANSIBLE MANAGED (claude-box.yml): point a new user at the sign-in steps.
if [ -x "$HOME/bin/claude-box-login" ] && [ ! -e "$HOME/.claude/.credentials.json" ]; then
    echo "Not signed in to Claude yet. Run: claude-box-login"
fi
