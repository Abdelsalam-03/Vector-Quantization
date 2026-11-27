"""Member 1: vector quantization, using native Python lists."""


def pad_image(pixels: list[list[int]], block_height: int, block_width: int) -> list[list[int]]:
    """Pad bottom/right by repeating edge pixels; return a new matrix."""
    raise NotImplementedError('TODO: apply padding')


def extract_vectors(pixels: list[list[int]], block_height: int, block_width: int) -> list[list[int]]:
    """Return N flattened blocks of D integers; use row-major order throughout."""
    raise NotImplementedError('TODO: extract and flatten nonoverlapping blocks')


def generate_codebook(vectors: list[list[int]], codebook_size: int) -> list[list[int]]:
    """Return exactly codebook_size codewords, each containing D integers in 0..255.

    Use floating-point centroids internally. Split and refine with LBG;
    handle empty clusters and non-power-of-two sizes, stop on convergence
    or an iteration limit, and round/clip final centroids.
    """
    raise NotImplementedError('TODO: implement LBG')


def find_nearest_vector(vector: list[int], codebook: list[list[int]]) -> int:
    """Return the closest codeword index by squared Euclidean distance; ties use the lowest index."""
    raise NotImplementedError('TODO: find nearest codeword')


def encode_vectors(vectors: list[list[int]], codebook: list[list[int]]) -> list[int]:
    """Return one index per vector using squared Euclidean distance.

    Compare against final integer codewords; break ties by smallest index.
    """
    raise NotImplementedError('TODO: assign each vector to its nearest codeword')
