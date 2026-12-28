# nightsky

The small Rust tool that draws the city and the good night at the end of my profile. In the city each week of the last year is a building, and its lit windows are that week's contributions.

```sh
cargo run --release              # both
cargo run --release -- skyline   # or just one: footer skyline
```

It reads the GitHub API with `PROFILE_TOKEN` if set, otherwise `GITHUB_TOKEN`. The illustration in `../assets/img` was generated locally with Flux.2 Klein in ComfyUI. A GitHub Action runs it when I start it by hand and commits whatever changed.
