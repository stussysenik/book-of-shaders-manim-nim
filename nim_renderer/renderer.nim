import strformat
import os

proc generateGridSvg(width, height, cellSize: int, filename: string) =
  var svg = &"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width * cellSize} {height * cellSize}" width="{width * cellSize}" height="{height * cellSize}">"""
  svg &= "\n  <defs>\n    <style>\n      .pixel { fill: #1e1e1e; stroke: #333; stroke-width: 1; transition: fill 0.3s; }\n      .pixel:hover { fill: #ff5733; }\n      text { font-family: monospace; fill: #aaa; font-size: 10px; }\n    </style>\n  </defs>"
  
  svg &= &"\n  <rect width=\"100%\" height=\"100%\" fill=\"#000\" />"

  for y in 0..<height:
    for x in 0..<width:
      let px = x * cellSize
      let py = y * cellSize
      svg &= &"\n  <rect class=\"pixel\" x=\"{px}\" y=\"{py}\" width=\"{cellSize}\" height=\"{cellSize}\" />"
      if x == 0 and y == 0:
        svg &= &"\n  <text x=\"{px+5}\" y=\"{py+15}\">thread(0,0)</text>"

  svg &= "\n</svg>"
  
  writeFile(filename, svg)
  echo "Generated ", filename

when isMainModule:
  generateGridSvg(20, 10, 30, "../content/gpu_grid.svg")
