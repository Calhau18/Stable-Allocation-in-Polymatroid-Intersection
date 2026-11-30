#!/bin/bash
# Present the whole deck: → next, ← previous, space pause, r replay, f fullscreen, q quit.
cd "$(dirname "$0")"
bin/manim-slides present $(cat scenes.txt) "$@"
