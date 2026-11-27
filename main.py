from pathlib import Path

from quantization import (
    pad_image,
    extract_vectors,
    generate_codebook,
    encode_vectors
)

from codec import (
    read_image,
    save_image,
    write_compressed,
    read_compressed,
    write_codebook,
    read_codebook,
    reconstruct_image
)


def compress(
    image_path: str,
    compressed_path: str,
    codebook_path: str,
    block_height: int,
    block_width: int,
    codebook_size: int
) -> float:

    pixels = read_image(image_path)

    height = len(pixels)
    width = len(pixels[0])

    if any(not 0 < n <= 0xffffffff for n in (
        height, width, block_height,
        block_width, codebook_size
    )):
        raise ValueError("Invalid dimensions or codebook size")

    block_count = (
        ((height + block_height - 1) // block_height)
        * ((width + block_width - 1) // block_width)
    )

    if codebook_size > block_count:
        raise ValueError("Codebook size cannot exceed block count")

    header = {
        "height": height,
        "width": width,
        "block_height": block_height,
        "block_width": block_width,
        "codebook_size": codebook_size
    }

    padded = pad_image(pixels, block_height, block_width)

    vectors = extract_vectors(
        padded, block_height, block_width
    )

    codebook = generate_codebook(vectors, codebook_size)

    indices = encode_vectors(vectors, codebook)

    write_compressed(compressed_path, header, indices)

    write_codebook(codebook_path, codebook)

    # Calculate compression ratio
    original_size = height * width

    compressed_size = (
        Path(compressed_path).stat().st_size
        + Path(codebook_path).stat().st_size
    )

    return original_size / compressed_size


def decompress(
    compressed_path: str,
    codebook_path: str,
    output_path: str
) -> None:

    header, indices = read_compressed(compressed_path)

    codebook = read_codebook(codebook_path, header)

    pixels = reconstruct_image(indices, codebook, header)

    save_image(output_path, pixels)


def main():

    while True:

        print("\n=== Vector Quantization ===")
        print("1. Compress image")
        print("2. Decompress image")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        try:

            if choice == "1":

                image_path = input(
                    "Enter image path: "
                ).strip()

                compressed_path = input(
                    "Enter compressed file path: "
                ).strip()

                codebook_path = input(
                    "Enter codebook file path: "
                ).strip()

                block_height = int(input("Enter block height: "))
                block_width = int(input("Enter block width: "))
                codebook_size = int(input("Enter codebook size: "))

                ratio = compress(
                    image_path,
                    compressed_path,
                    codebook_path,
                    block_height,
                    block_width,
                    codebook_size
                )

                print("Compression completed successfully.")
                print(f"Compression ratio: {ratio:.3f}:1")

            elif choice == "2":

                compressed_path = input(
                    "Enter compressed file path: "
                ).strip()

                codebook_path = input(
                    "Enter codebook file path: "
                ).strip()

                output_path = input(
                    "Enter output image path: "
                ).strip()

                decompress(
                    compressed_path,
                    codebook_path,
                    output_path
                )

                print("Decompression completed successfully.")

            else:
                print("Invalid choice. Please enter 0, 1 or 2.")

        except (ValueError, OSError, NotImplementedError) as error:
            print(f"Operation failed: {error or type(error).__name__}")


if __name__ == "__main__":
    main()