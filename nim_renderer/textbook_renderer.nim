import strformat
import math

type
  Vec2 = tuple[x, y: float]
  Color = tuple[r, g, b: float]

proc generateTextbookDiagram(filename: string) =
  let width = 600
  let height = 400
  let margin = 50
  
  var svg = &"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">"""
  
  # Background
  svg &= "\n  <rect width=\"100%\" height=\"100%\" fill=\"#0a0a0a\" />"
  
  # Coordinate Axes
  let origin = (x: margin.float, y: (height - margin).float)
  svg &= &"""\n  <line x1="{origin.x}" y1="{origin.y}" x2="{width-margin}" y2="{origin.y}" stroke="#444" stroke-width="2" />"""
  svg &= &"""\n  <line x1="{origin.x}" y1="{origin.y}" x2="{origin.x}" y2="{margin}" stroke="#444" stroke-width="2" />"""
  
  # Labels
  svg &= &"""\n  <text x="{width-margin+5}" y="{origin.y+5}" fill="#888" font-family="serif" font-style="italic">x</text>"""
  svg &= &"""\n  <text x="{origin.x-15}" y="{margin}" fill="#888" font-family="serif" font-style="italic">y</text>"""
  
  # Threads as dots with a gradient feel
  for i in 0..15:
    for j in 0..10:
      let px = origin.x + (i.float * 30.0)
      let py = origin.y - (j.float * 25.0)
      let opacity = 0.2 + (i.float / 15.0) * 0.8
      svg &= &"""\n  <circle cx="{px}" cy="{py}" r="2" fill="#33ff57" fill-opacity="{opacity}" />"""

  # Mathematical callout (The "Constituent Component" feel)
  svg &= """\n  <g transform="translate(350, 100)">
    <rect width="200" height="80" rx="8" fill="#151515" stroke="#333" />
    <text x="20" y="35" fill="#fff" font-family="serif" font-size="14">Fragment Mapping:</text>
    <text x="20" y="60" fill="#33ff57" font-family="monospace" font-size="12">P(x,y) -> C(r,g,b,a)</text>
  </g>"""

  svg &= "\n</svg>"
  writeFile(filename, svg)
  echo "Textbook diagram generated at ", filename

when isMainModule:
  generateTextbookDiagram("../content/textbook_diagram.svg")
