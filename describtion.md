## Overview

This program solves the "Graph Coloring problem" using a simple (backtracking method). It checks whether a graph can be colored with a fixed number of colors so that no two connected vertices have the same color.


## Input

The input is taken from a file named 'input.txt'.

* First line: 'N M K' (number of vertices, edges, and colors)
* Next 'M' lines: edges between vertices

Example:

4 5 3
0 1
0 2
1 2
1 3
2 3

## Output

* Prints whether coloring is possible or not
* If possible, prints the color assigned to each vertex

Example:

Coloring Possible with 3 Colors
Color Assignment: [1, 2, 3, 1]

## How It Works

The program assigns colors to vertices one by one. If a color causes a conflict with a connected vertex, it goes back and tries another color. This continues until a valid coloring is found or all options fail.

