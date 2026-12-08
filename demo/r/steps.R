# Simulate daily step counts for a small cohort and summarise them per week.
# Usage: Rscript steps.R
library(dplyr)

set.seed(2026)

steps <- expand.grid(participant = 1:5, day = 1:28) |>
  mutate(
    steps = round(rnorm(n(), mean = 6000 + 400 * participant, sd = 1500)),
    week = (day - 1) %/% 7 + 1
  )

weekly <- steps |>
  group_by(participant, week) |>
  summarise(mean_steps = round(mean(steps)), .groups = "drop")

print(weekly, n = Inf)
