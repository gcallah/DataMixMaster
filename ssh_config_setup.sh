mkdir -p ~/.ssh/
touch ~/.ssh/config
touch ~/.ssh/backendcore
${{ secrets.BACKENDCORE_KEY }} > ~/.ssh/backendcore
${{ secrets.SSH_CONFIG }} > ~/.ssh/config