# Advent of Code starter: copy to day01.R, day02.R, ...
#
# Usage:
#   Rscript day01.R input.txt     # your puzzle input (don't commit it)
#   Rscript day01.R --example     # the small example from the puzzle text

# Paste the example from the puzzle page between the quotes.
# Keep it local: the puzzle text isn't ours to publish.
example <- "
"
expected_part1 <- NA  # the example answer the puzzle gives for part 1
expected_part2 <- NA  # ... and for part 2, once you get there

parse <- function(text) {
  # Turn the raw input into something useful. Start with a vector of lines.
  lines <- strsplit(trimws(text), "\n", fixed = TRUE)[[1]]
  lines
}

part1 <- function(data) {
  NA
}

part2 <- function(data) {
  NA
}

args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 1) stop("usage: Rscript day01.R input.txt | --example")

if (args[1] == "--example") {
  data <- parse(example)
  for (p in list(list("part 1", part1, expected_part1), list("part 2", part2, expected_part2))) {
    got <- p[[2]](data)
    status <- if (identical(got, p[[3]])) "ok" else paste("expected", p[[3]])
    cat(sprintf("%s: %s (%s)\n", p[[1]], format(got), status))
  }
} else {
  data <- parse(paste(readLines(args[1]), collapse = "\n"))
  cat("part 1:", format(part1(data)), "\n")
  cat("part 2:", format(part2(data)), "\n")
}
