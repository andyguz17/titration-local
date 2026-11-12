# Titration dev toolchain for WSL (2026-11-04). `source` it in every shell that runs pnpm or `aspire run`.
# Node 26 through nvm (the nvm default alias is 26, but a shell that inherits an older node keeps it);
# .NET 10 SDK and Aspire CLI in ~/.dotnet (dotnet-install.sh, user-level, no sudo);
# python3 here is the uv-managed CPython 3.14 (the version pinned in the root .python-version; uv python upgrade 3.14 keeps it current; the system python3 is 3.10);
# SSL_CERT_DIR makes OpenSSL trust the Aspire development certificate (aspire certs trust).
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh" >/dev/null && nvm use 26 >/dev/null
export DOTNET_ROOT="$HOME/.dotnet"
export PATH="$HOME/.dotnet:$HOME/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:$PATH"
export SSL_CERT_DIR="$HOME/.aspnet/dev-certs/trust:/usr/lib/ssl/certs"
