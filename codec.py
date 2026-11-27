"""Member 2: image I/O, binary storage and reconstruction."""
import struct
from PIL import Image


def read_image(path: str) -> list[list[int]]:
    """Decode with Pillow, convert to L mode, return a nonempty H x W list.

    Hint: image.tobytes() gives row-major grayscale bytes; split by width.
    """
    raise NotImplementedError('TODO: read grayscale pixels into a nested list')


def save_image(path: str, pixels: list[list[int]]) -> None:
    """Save a rectangular grayscale matrix (PNG recommended).

    Hint: flatten to bytes and use Image.frombytes('L', (width, height), data).
    """
    raise NotImplementedError('TODO: save the grayscale matrix')



MAGIC = b'VQ01'
HEADER_FORMAT = struct.Struct('>4sIIIII')


def pack_indices(indices: list[int], bits_per_index: int) -> bytes:
    """Pack fixed-width indices MSB first; zero-pad the final byte on the right."""
    raise NotImplementedError('TODO: implement bit packing')


def unpack_indices(data: bytes, bits_per_index: int, count: int) -> list[int]:
    """Return exactly count integer indices. Reject incorrect payload length."""
    raise NotImplementedError('TODO: implement bit unpacking')


def write_compressed(path: str, header: dict[str, int], indices: list[int]) -> None:
    """Write header followed by packed indices. Validate count and range.

    Index width = max(1, (header["codebook_size"] - 1).bit_length()).
    Block count = ceil(height / block_height) * ceil(width / block_width)."""
    raise NotImplementedError('TODO: serialize header and payload')


def read_compressed(path: str) -> tuple[dict[str, int], list[int]]:
    """Read header and exactly the expected number of block indices; validate magic and range."""
    raise NotImplementedError('TODO: deserialize header and payload')


def write_codebook(path: str, codebook: list[list[int]]) -> None:
    """Write integer codewords (one byte per pixel) in row-major order, with no additional header."""
    raise NotImplementedError('TODO: serialize codebook')


def read_codebook(path: str, header: dict[str, int]) -> list[list[int]]:
    """Read exactly codebook_size * block_height * block_width bytes and split into K lists of D integers."""
    raise NotImplementedError('TODO: deserialize codebook')




def reconstruct_image(indices: list[int], codebook: list[list[int]],
                      header: dict[str, int]) -> list[list[int]]:
    """Look up codewords, tile blocks row-major, crop bottom/right padding.

    Return a matrix with original height and width, using integers 0..255.
    """
    raise NotImplementedError('TODO: reconstruct and crop image')
