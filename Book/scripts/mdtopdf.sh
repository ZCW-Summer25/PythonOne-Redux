#!/bin/bash

set -x
INSTALLDIR=$HOME/bin
TMPFILE=$(mktemp /tmp/temp.$$.html)
OUTFILE=${1%.*}
echo $OUTFILE
cat koleycss.html > $TMPFILE
blackfriday-tool $1 >> $TMPFILE
# could make this so there is a confidential flag...
#wkhtmltopdf --print-media-type -s Letter --footer-html footer.html --header-html header.html $TMPFILE $OUTFILE.pdf
#wkhtmltopdf -s Letter --header-html header.html $TMPFILE $OUTFILE.pdf
pandoc -t html -c pandoc.css -c footer.css --pdf-engine=weasyprint -o $OUTFILE.pdf $TMPFILE
rm $TMPFILE


# # Usage: ./mdtopdf.sh foo
# BASENAME="$1"

# # Resolve absolute path for BASENAME
# ABS_BASENAME="$(cd "$(dirname "$BASENAME")" && pwd)/$(basename "$BASENAME")"

# if [[ -z "$BASENAME" ]]; then
#     echo "Usage: $0 basename (e.g., foo for foo.md -> foo.pdf)"
#     exit 1
# fi
# if [[ ! -f "${BASENAME}.md" ]]; then
#     echo "Error: File '${BASENAME}.md' does not exist."
#     exit 1
# fi
# #pandoc "${BASENAME}.md" -o "${BASENAME}.pdf" --pdf-engine=xelatex -V papersize=letter
# # Use footer.css for styling
# pandoc "${BASENAME}.md" -o "${BASENAME}.pdf" --pdf-engine=weasyprint -V papersize=letter -c footer.css
# #pandoc -t html -c pandoc.css -c footer.css --pdf-engine=weasyprint -o $OUTFILE.pdf $TMPFILE
# echo "PDF generated at: ${ABS_BASENAME}.pdf"
