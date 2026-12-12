try:
    import os
except ImportError:
    raise SystemExit("The standard-library os module is required.")


TEXT = "Frozen gnocchi, butter, parmesan rind - brown the butter with the rind until it smells like a steakhouse, toss, done. Fifteen minutes, tastes like Rome.\n"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    temporary_path = os.path.join(output_dir, "entry.txt.tmp")
    output_path = os.path.join(output_dir, "entry.txt")
    with open(temporary_path, "wb") as output:
        output.write(TEXT.encode("utf-8"))
    os.chmod(temporary_path, 0o644)
    os.replace(temporary_path, output_path)


if __name__ == "__main__":
    main()
