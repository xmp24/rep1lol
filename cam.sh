set -e; export CH=$(which google-chrome || which chromium); export WEB=$PWD/web; npm init -y >/dev/null; npm pkg set type=module >/dev/null; npm i --silent puppeteer-core >/dev/null 2>&1; mkdir -p fr
