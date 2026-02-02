# Geometric Shape Manager (Python)

Console application for creating and managing geometric shapes.
Supports basic operations (add/list/details/remove), totals (area/perimeter),
and optional features: find by color, statistics, save/load to JSON.

## Project structure
```
geometric_shape_manager/
├── final_task/
│ ├── main.py
│ ├── shapes/
│ │ ├── __init__.py
│ │ ├── shape.py
│ │ ├── circle.py
│ │ ├── rectangle.py
│ │ ├── triangle.py
│ │ ├── square.py
│ │ └── ellipse.py
│ └── utils/
│ ├── __init__.py
│ └── helpers.py
└── README.md
```

## Features

- Shapes:
  - Circle
  - Rectangle
  - Triangle
  - Square (inherits from Rectangle)
  - Ellipse
- Validation in constructors (positive dimensions, triangle inequality)
- Menu operations:
  1. Add new shape
  2. List all shapes
  3. Show shape details (area/perimeter)
  4. Remove shape
  5. Sum of all areas
  6. Sum of all perimeters
  7. Find shapes by color (case-insensitive)
  8. Statistics (counts by type + avg area/perimeter)
  9. Save to file (JSON) *(if enabled in your main.py)*
  10. Load from file (JSON) *(if enabled in your main.py)*
  11. Exit


## Requirements

- Python 3.10+ (recommended)

## How to run


From the repository root:

```bash
python3 final_task/main.py
```

## Save / Load JSON(option by choice)

Example JSON format:
```
[
  {"type": "Circle", "color": "blue", "radius": 5.0},
  {"type": "Rectangle", "color": "green", "width": 10.0, "height": 5.0}
]
```







