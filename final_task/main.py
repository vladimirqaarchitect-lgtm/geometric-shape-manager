from shapes import Circle, Rectangle, Triangle, Square, Ellipse
from utils import get_valid_float, get_valid_index
import json


def shape_to_dict(shape):
    """ Convert a shape object to a JSON-serializable dict. """

    data = {"type": type(shape).__name__, "color": shape.color}

    if isinstance(shape, Circle):
        data["radius"] = shape.radius

    elif isinstance(shape, Rectangle):
        data["width"] = shape.width
        data["height"] = shape.height

    elif isinstance(shape, Square):
        data["side"] = shape.width

    elif isinstance(shape, Rectangle):
        data["side"] = shape.width
        data["height"] = shape.height

    elif isinstance(shape, Triangle):
        data["a"] = shape.a
        data["b"] = shape.b
        data["c"] = shape.c

    elif isinstance(shape, Ellipse):
        data["a"] = shape.a
        data["b"] = shape.b

    else:
        raise ValueError("Unknown shape type:{type(shape).__name__}")
    return data


def dict_to_shape(data):
    """Create a shape object from a dict loaded from JSON."""

    shape_type = data.get("type")
    color = data.get("color")

    if shape_type == "Circle":
        return Circle(color=color, radius=float(data["radius"]))

    elif shape_type == "Rectangle":
        return Rectangle(color=color, width=float(data["width"]), height=float(data["height"]))

    elif shape_type == "Square":
        return Square(color=color, side=float(data["side"]))

    elif shape_type == "Triangle":
        return Triangle(color=color, a=float(data["a"]), b=float(data["b"]), c=float(data["c"]))

    elif shape_type == "Ellipse":
        return Ellipse(color=color, a=float(data["a"]), b=float(data["b"]))

    else:
        raise ValueError(f"Unknown shape type in file: {shape_type}")


def print_shape(shape):
    """  Print information, area, and perimeter of a shape. """
    print(shape)
    print(f"Area: {shape.get_area():.2f}")
    print(f"Perimeter: {shape.get_perimeter():.2f}")
    print("-" * 25)


def create_shape():
    """ Create a shape based on user input. """
    print("choose a shape: ")
    options = ["Circle", "Rectangle", "Triangle", "Square", "Ellipse"]
    for i, name in enumerate(options, start=1):
        print(f"{i}. {name}")

    idx = get_valid_index(f"Enter shape number (1–{len(options)}): ", len(options))
    choice = options[idx]

    color = input("Enter a color: ")

    if choice == "Circle":
        radius = get_valid_float("Enter radius: ")
        return Circle(color, radius)

    elif choice == "Rectangle":
        width = get_valid_float("Enter width: ")
        height = get_valid_float("Enter height: ")
        return Rectangle(color, width, height)

    elif choice == "Square":
        side = get_valid_float("Enter side: ")
        return Square(color=color, side=side)

    elif choice == "Ellipse":
        a = get_valid_float("Enter a: ")
        b = get_valid_float("Enter b: ")
        return Ellipse(color=color, a=a, b=b)

    else:  # Triangle
        a = get_valid_float("Enter side a: ")
        b = get_valid_float("Enter side b: ")
        c = get_valid_float("Enter side c: ")
        return Triangle(color, a, b, c)


def main():
    """ Main function for managing shapes. """

    # storage for all created shapes
    shapes_db = []

    while True:
        # Main menu loop
        print("\n--- MENU ---")
        print("1. Add new shape")
        print("2. List all shapes")
        print("3. Show shape details")
        print("4. Remove shape")
        print("5. Sum of all areas")
        print("6. Sum of all perimeters")
        print("7. Find shape by color")
        print("8. Statistics")
        print("9. Save to file (JSON)")
        print("10. Load from file (JSON)")
        print("11. Exit")

        option = input("Choose an option: ").strip()

        if option == "1":
            # Create a new shape based on user input
            try:
                shape = create_shape()
                shapes_db.append(shape)
                print("Success: Shape added!")
            except ValueError as e:
                print(f"Logic error: {e}")

        elif option == "2":
            # Show the list of all shapes
            if not shapes_db:
                print("List is empty (:")
            else:
                print("--- ALL SHAPES ---")
                for i, shape in enumerate(shapes_db, start=1):
                    print(f"{i}. {shape}")

        elif option == "3":
            # Show detailed info for a chosen shape
            if not shapes_db:
                print("List is empty (:")
            else:
                print("--- SHAPE DETAILS ---")

                idx = get_valid_index(f"Enter shape number (1-{len(shapes_db)}): ", len(shapes_db))

                shape = shapes_db[idx]

                print("-" * 30)
                print(f"Info:      {shape}")
                print(f"Area:      {shape.get_area():.2f}")
                print(f"Perimeter: {shape.get_perimeter():.2f}")
                print("-" * 30)

        elif option == "4":
            # Remove a selected shape from the list
            if not shapes_db:
                print("List is empty (:")
            else:
                print("--- REMOVE SHAPE ---")
                idx = get_valid_index(f"Enter shape number to remove (1-{len(shapes_db)}): ", len(shapes_db))

                removed = shapes_db.pop(idx)
                print(f"Success: removed: {removed}")

        elif option == "5":
            # Sum of all areas
            if not shapes_db:
                print("List is empty (:")
            else:
                total_area = sum(shape.get_area() for shape in shapes_db)
                print(f"Total Area of {len(shapes_db)} shapes: {total_area:.2f}")

        elif option == "6":
            # sum of all perimeters
            if not shapes_db:
                print("List is empty (:")
            else:
                total_perimeter = sum(shape.get_perimeter() for shape in shapes_db)
                print(f"Total Perimeter of {len(shapes_db)} shapes: {total_perimeter:.2f}")

        elif option == "7":
            # Find shape by color
            if not shapes_db:
                print("List is empty (:")
            else:
                color = input("Enter a color to search: ").strip().lower()
                found = [s for s in shapes_db if s.color.strip().lower() == color]

                if not found:
                    print(f"No shapes found with color: {color}")
                else:
                    print(f"--- Shapes with color: {color} ---")
                    for i, shape in enumerate(found, start=1):
                        print(f"{i}. {shape}")

        elif option == "8":
            # Statistics
            if not shapes_db:
                print("List is empty (:")
            else:
                count_circle = sum(1 for s in shapes_db if isinstance(s, Circle))
                count_square = sum(1 for s in shapes_db if isinstance(s, Square))
                count_rectangle = sum(1 for s in shapes_db if isinstance(s, Rectangle) and not isinstance(s, Square))
                count_triangle = sum(1 for s in shapes_db if isinstance(s, Triangle))
                count_ellipse = sum(1 for s in shapes_db if isinstance(s, Ellipse))

                total_area = sum(s.get_area() for s in shapes_db)
                total_perimeter = sum(s.get_perimeter() for s in shapes_db)

                n = len(shapes_db)
                avg_area = total_area / n
                avg_perimeter = total_perimeter / n

                print("--- STATISTICS ---")
                print(f"Total shapes: {n}")
                print(f"Circles: {count_circle}")
                print(f"Rectangles: {count_rectangle}")
                print(f"Square: {count_square}")
                print(f"Triangles: {count_triangle}")
                print(f"Ellipses: {count_ellipse}")
                print(f"Average area: {avg_area:.2f}")
                print(f"Average perimeter: {avg_perimeter:.2f}")

        elif option == "9":
            # Save to JSON
            if not shapes_db:
                print("Nothing to save. List is empty.")
            else:
                filename = input("Enter a file name(e.g., shapes.json): ").strip()
                try:
                    data = [shape_to_dict(s) for s in shapes_db]
                    with open(filename, "w", encoding="utf-8") as f:
                        json.dump(data, f, ensure_ascii=False, indent=2)
                    print(f"Success: saved {len(shapes_db)} shapes to {filename}")
                except (OSError, ValueError) as e:
                    print(f"Save error: {e}")

        elif option == "10":
            # Load from JSON with replace or not option
            filename = input("Enter a file name to load: ").strip()

            try:
                with open(filename, "r", encoding="utf-8") as f:
                    data = json.load(f)

                loaded = [dict_to_shape(item) for item in data]

                choice = input("Replace current shapes? (Y/N): ").strip().lower()

                if choice == "y":
                    shapes_db = loaded
                    print(f"Success: Replaced with {len(loaded)} shapes.")

                else:
                    shapes_db.extend(loaded)
                    print(f"Success: Added {len(loaded)} shapes.")


            except FileNotFoundError:
                print("Load error:File not found.")
            except json.JSONDecodeError:
                print("Load error:Invalid JSON file.")
            except (OSError, ValueError, KeyError, TypeError) as e:
                print(f"Load error: {e}")

        elif option == "11":
            # Finish program
            print("Goodbye!")
            break

        else:
            print("Invalid option.Try again.")


if __name__ == "__main__":
    main()
