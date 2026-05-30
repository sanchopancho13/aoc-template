import sys
import logging
from util.utils import entry_point

from solutions.part1 import *

LOG = logging.getLogger(__name__)

@entry_point
def main():
    # read file
    input = get_input(sys.argv[1])

    # invoke solution
    result = solution1(input)

    LOG.info("Result: %s", result)

if __name__ == "__main__":
    main()
