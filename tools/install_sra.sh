# Install the SRA toolkit 3.4.1 in the user's own folder (~/.local/sratoolkit) of the Linux environment, without administrator rights.
# Run through init.py --sra, or: wsl bash -s < tools/install_sra.sh. The checksum is that of the file fetched on 2 December 2026 and
# installed then (version 5.186); it was not compared with a published one. Needed by tools/sra_filter.sh.
set -e
mkdir -p "$HOME/sra-build" "$HOME/.local"
cd "$HOME/sra-build"
curl -sS -L -o sratoolkit.tar.gz https://ftp-trace.ncbi.nlm.nih.gov/sra/sdk/3.4.1/sratoolkit.3.4.1-ubuntu64.tar.gz
echo "b950362c054765a4184af41947f022f040e94e964862017c0ecb0b0273db3596  sratoolkit.tar.gz" | sha256sum -c -
tar xzf sratoolkit.tar.gz
rm -rf "$HOME/.local/sratoolkit"
mv sratoolkit.3.4.1-ubuntu64 "$HOME/.local/sratoolkit"
"$HOME/.local/sratoolkit/bin/fastq-dump" --version
echo INSTALLED
