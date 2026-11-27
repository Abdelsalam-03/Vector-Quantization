def pad_image(pixels: list[list[int]], block_height: int, block_width: int) -> list[list[int]]:
    res = [row.copy() for row in pixels]
    
    height = len(pixels)
    width = len(pixels[0])
    r_pad = -width % block_width
    b_pad = -height % block_height
    
    if r_pad > 0:
        for i in range(height):
            appending_arr = [pixels[i][width - 1]] * r_pad
            res[i].extend(appending_arr)
    
    if b_pad > 0:
        appending_arr = [res[-1].copy() for _ in range(b_pad)] 
        res.extend(appending_arr)

    return res

def extract_vectors(pixels: list[list[int]], block_height: int, block_width: int) -> list[list[int]]:
    res = []
    height = len(pixels)
    width = len(pixels[0])
    for i in range(0, height, block_height):
        for j in range(0, width, block_width):
            row = []
            for s in range(block_height):
                for k in range(block_width):
                    row.append(pixels[i + s][j + k])
            res.append(row)
    return res

def generate_codebook(vectors, codebook_size) :

    sz = len(vectors[0])
    max_iterations = 100
    tolerance = 1e-4

    # Calculate the initial centroid
    res = [[0.0] * sz]

    for vector in vectors:
        for i in range(sz):
            res[0][i] += vector[i]

    for i in range(sz):
        res[0][i] /= len(vectors)

    # Splitting loop
    while len(res) < codebook_size:

        split_count = min(len(res), codebook_size - len(res) )

        new_res = []

        for i, vec in enumerate(res):
            if i < split_count:
                new_res.extend(split_vector(vec))
            else:
                new_res.append(vec)

        res = new_res
        blocks = len(res)

        # Refinement loop
        for _ in range(max_iterations):

            clusters = [[] for _ in range(blocks)]

            # Assign vectors to the nearest centroid
            for vec in vectors:
                idx = find_nearest_vector(vec, res)
                clusters[idx].append(vec)

            # Recalculate centroids
            new_res = []

            for idx, bulk in enumerate(clusters):

                # Handle empty clusters
                if not bulk:
                    new_res.append(res[idx].copy())
                    continue

                lst = [0.0] * sz

                for item in bulk:
                    for i in range(sz):
                        lst[i] += item[i]

                for i in range(sz):
                    lst[i] /= len(bulk)

                new_res.append(lst)

            # Check change
            not_changed = all(
                abs(res[i][j] - new_res[i][j]) < tolerance
                for i in range(blocks)
                for j in range(sz)
            )

            res = new_res

            if not_changed:
                break

    # Round and clamp the final codewords
    return [
        [max(0, min(255, round(value))) for value in vec]
        for vec in res
    ]

def find_nearest_vector(vector: list[int], codebook: list[list[int]]) -> int:
    idx = 0
    dist = calc_distance(vector, codebook[0])
    for i in range(1, len(codebook)):
        cur_dist = calc_distance(vector, codebook[i])
        if dist > cur_dist:
            dist = cur_dist
            idx = i
    return idx

def encode_vectors(vectors: list[list[int]], codebook: list[list[int]]) -> list[int]:
    res = []
    for vector in vectors:
        res.append(find_nearest_vector(vector, codebook))
    return res

def calc_distance(vector1, vector2) :
    dist = 0
    if len(vector1) != len(vector2):
        raise ValueError("Vectors should be from the same size")
    for i in range(len(vector2)):
        dist += pow(vector2[i] - vector1[i], 2)
    return dist

def split_vector(vector):
    v1 = vector.copy()
    v2 = vector.copy()
    for i in range(len(vector)):
        v1[i] -= 1
        v2[i] += 1
    return v1, v2
