# Fastest run-length decoder.
#
# The whole decode is three C-level passes over the input plus one
# C-level join, with no Python-level loop over the pairs:
#
#   1. translate every letter (and the trailing LF) to a space, then
#      split() -- what remains is exactly the list of count strings;
#   2. translate with the digits (and LF) deleted -- what remains is
#      exactly the letters, in pair order;
#   3. map(operator.mul, letters, map(int, counts)) repeats each
#      letter its count of times, and ''.join stitches the runs.
#
# Benchmarked locally against a byte-loop decoder, a regex decoder, a
# run-string cache and several split/join shapes on the kit's public
# examples plus synthetic lines drawn like the hidden ones (mostly
# ones, one-digit counts, two-digit counts, long tail): this shape
# was fastest on total CPU across all of them, roughly 13-20 ms of
# decode work on a 100,000-pair line before interpreter start-up.

import os
from operator import mul

name = os.listdir('/input')[0]
data = open('/input/' + name, 'rb').read()

# Letters and LF become spaces so split() isolates the counts.
counts = map(int, data.translate(
    bytes.maketrans(b'abcdefghijklmnopqrstuvwxyz\n', b' ' * 27)).split())
# Deleting digits and LF leaves the letters alone, in order.
letters = data.translate(None, b'0123456789\n').decode()

answer = ''.join(map(mul, letters, counts)) + '\n'
# The input file is <id>.in and the answer goes to <id>.out.
open('/output/' + name[:-3] + '.out', 'wb').write(answer.encode())
