# Build Infernal 1.1.5 from source in the user own folder (~/.local), without administrator rights. Run through init.py --aligner, or: wsl bash -s < tools/install_infernal.sh
# The checksum is that of the file fetched on 2 December 2026 and built then (version 5.179); it was not compared with a published one.
set -e
mkdir -p "$HOME/infernal-build" "$HOME/.local"
cd "$HOME/infernal-build"
curl -sS -L -o infernal-1.1.5.tar.gz http://eddylab.org/infernal/infernal-1.1.5.tar.gz
echo "ad4ddae02f924ca7c85bc8c4a79c9f875af8df96aeb726702fa985cbe752497f  infernal-1.1.5.tar.gz" | sha256sum -c -
ls -l infernal-1.1.5.tar.gz
tar xzf infernal-1.1.5.tar.gz
cd infernal-1.1.5
./configure --prefix="$HOME/.local" > configure.log 2>&1
make -j8 > make.log 2>&1
make install > install.log 2>&1
"$HOME/.local/bin/cmsearch" -h | head -3
"$HOME/.local/bin/cmalign" -h | head -2
echo INSTALLED
