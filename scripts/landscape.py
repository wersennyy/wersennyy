"""Vector artwork for the cover and the closing panorama."""

from random import Random


def gradient(name, colors, direction='x2="0" y2="1"'):
    stops = "".join(
        f'<stop offset="{i / (len(colors) - 1):.2f}" stop-color="#{c}"/>' for i, c in enumerate(colors)
    )
    return f'<linearGradient id="{name}" {direction}>{stops}</linearGradient>'


def shape(fill, path):
    return f'<path fill="{fill}" d="{path}"/>\n'


def ridge(rng, points, roughness=5):
    """Subdivide the silhouette into uneven outcrops."""

    def segment(a, b, amplitude):
        if b[0] - a[0] < 8:
            return [a]
        x = (a[0] + b[0]) // 2
        y = round((a[1] + b[1]) / 2 + rng.uniform(-amplitude, amplitude))
        return segment(a, (x, y), amplitude * 0.6) + segment((x, y), b, amplitude * 0.6)

    line = []
    for a, b in zip(points, points[1:]):
        line.extend(segment(a, b, roughness))
    return "M" + " ".join(f"{x} {y}" for x, y in line + [points[-1]])


def forest(rng, points, floor, color, size):
    trees = ""
    for (a, y1), (b, y2) in zip(points, points[1:]):
        x = a
        while x < b:
            y = int(y1 + (y2 - y1) * (x - a) / (b - a)) + 2
            h = max(3, round(size * rng.uniform(0.28, 1)))
            trees += f"M{x} {y - h}l{h // 5} {h}h-{2 * (h // 5)}z"
            x += rng.randint(2, max(3, size // 4))
    return shape(color, ridge(rng, points, 1) + f"V{floor}H{points[0][0]}Z" + trees)


def pines(rng, x1, x2, floor, tallest, color):
    result = ""
    x = x1
    while x < x2:
        h = round(tallest * rng.uniform(0.23, 1))
        branches = ""
        for side in (-1, 1):
            y = 0
            points = []
            for i in range(1, 10):
                length = max(1, round((0.022 + i * 0.015) * h * rng.uniform(0.8, 1.1)))
                y = round(i * h * 0.095)
                points.extend([(side * length, y + length // 2), (side * (length // 3), y + length // 5)])
            points.append((0, h))
            if side == 1:
                points.reverse()
            branches += "".join(f"L{x + dx} {floor - h + dy}" for dx, dy in points)
        result += f"M{x} {floor - h}" + branches + "Z"
        x += max(9, h // 6)
    return shape(color, result)


def panorama():
    rng = Random(23)
    sky = gradient("sky", ["e6f4ff", "a5d7ff", "5096f4"], 'x1="0.35" y1=".9" x2="1" y2=".05"')
    sky += gradient("snow", ["ffffff", "dcefff", "89bdf8"])
    sky += gradient("rock", ["528de1", "1b58b3", "11397b"])
    sky += gradient("water", ["d3f0ff", "72b4ff", "2679d9"])
    sky += gradient("haze", ["f7fbff", "edf7ff", "cfeaff"], 'x1="0" y1=".6" x2=".95" y2=".18"')
    out = f'<defs>{sky}</defs><rect width="1200" height="360" fill="url(#haze)"/>'
    out += shape("url(#sky)", "M0 0H1200V264H0Z")
    out += '<circle cx="808" cy="128" r="118" fill="white" opacity=".16"/><circle cx="808" cy="128" r="88" fill="#faffff"/>'
    out += '<g fill="white" opacity=".6"><path d="M558 80l80-3 28-5 105 3-76 6zM1026 57l80-7 32-1 62-4v7zM528 147l93-10 201-5-81 9zM0 194l170 8 122 1-292 6z"/></g>'
    for x, y, s in [(593, 114, 1), (633, 86, 0.74), (658, 109, 0.53), (565, 92, 0.46)]:
        out += f'<path transform="translate({x} {y}) scale({s})" fill="#225291" d="M-15-6Q-5-6 0-1Q6-9 16-9Q6-5 0 4Q-4-2-15-6"/>'
    # Distant snow line.
    out += shape(
        "#c6e2fc",
        ridge(
            rng,
            [
                (0, 172),
                (91, 207),
                (217, 235),
                (365, 204),
                (391, 214),
                (503, 176),
                (539, 183),
                (620, 158),
                (740, 211),
                (1200, 103),
            ],
        )
        + "V280H0Z",
    )
    out += shape(
        "#a6cef7",
        ridge(
            rng,
            [
                (0, 193),
                (154, 239),
                (294, 256),
                (474, 211),
                (512, 221),
                (656, 166),
                (765, 199),
                (864, 126),
                (940, 160),
                (1140, 79),
                (1200, 120),
            ],
        )
        + "V280H0Z",
    )
    out += shape("#effaff", "M954 176L1100 108 1140 79 1200 120V178Z")
    out += shape("#659de8", "M1140 79L1128 108 1146 103 1108 154 1200 175V120Z")
    # Split the glacier into sunlit faces, blue crevasses and shadow.
    out += shape(
        "url(#snow)",
        "M460 257L598 207 668 166 698 151 735 119 763 133 790 123 842 80 861 71 892 38 904 43 953 91 974 102 1018 145 1061 135 1117 188 1200 194V269Z",
    )
    out += shape(
        "url(#rock)",
        "M892 38L904 43 953 91 974 102 1018 145 1061 135 1117 188 1200 194V270H739L824 201 867 148 845 158 883 103 874 105 898 75Z",
    )
    for color, path in [
        (
            "#84b4f3",
            "M892 38L861 71 842 80 790 123 844 94 810 134 863 95 850 100Z M883 103L842 151 793 179 726 241 767 186 738 198 816 139 794 166 840 137Z M735 119L748 144 701 188 771 154 771 132 763 133Z",
        ),
        (
            "#508dde",
            "M735 119L701 158 680 167 640 203 691 176 674 197 727 154Z M790 123L774 150 796 128 784 151 818 122 784 136Z M845 158L766 221 814 194Z",
        ),
        (
            "#badbff",
            "M904 43L946 103 919 84 947 146 928 121 990 192 952 136 1004 167 953 113 974 122 953 91Z M1061 135L1050 154 1018 175 1056 163 1024 206 1089 163Z",
        ),
        (
            "#154994",
            "M898 75L912 99 914 120 929 146 897 125 906 161 871 188 899 151 874 168 892 126 863 145Z M963 151L1002 191 994 175 1037 212 974 230 936 190 961 202 935 158 970 193Z",
        ),
        (
            "#eaf6ff",
            "M904 43L969 107 935 82 949 101Z M877 66L827 124 849 94Z M735 119L757 136 736 129 720 148Z",
        ),
        (
            "#3979d4",
            "M844 188L861 180 825 227 748 250Z M1018 145L1061 135 1024 166Z M900 98L891 125 876 132Z",
        ),
    ]:
        out += shape(color, path)
    out += shape(
        "#639fe6",
        ridge(
            rng,
            [(0, 214), (240, 265), (421, 242), (503, 230), (562, 201), (745, 250), (955, 192), (1200, 145)],
        )
        + "V270H0Z",
    )
    out += forest(
        rng,
        [
            (0, 233),
            (178, 252),
            (300, 265),
            (480, 243),
            (530, 230),
            (628, 250),
            (700, 266),
            (819, 237),
            (926, 220),
            (1003, 200),
            (1068, 212),
            (1200, 161),
        ],
        273,
        "#3479cc",
        12,
    )
    out += shape("url(#water)", "M0 269H1200V360H0Z")
    out += shape("#519be8", "M450 269H1020L916 275 934 278 832 284 784 291 629 273Z")
    out += '<g opacity=".65" stroke="#f4fcff" stroke-linecap="round">'
    for _ in range(52):
        y = rng.randrange(269, 360)
        x = rng.randrange(292, 1060)
        out += f'<path d="M{x} {y}h{rng.randint(6, 87)}" stroke-width="{rng.choice([0.6, 1, 1.6])}"/>'
    out += "</g>"
    out += forest(
        rng, [(0, 234), (112, 247), (222, 252), (331, 265), (431, 269), (584, 276)], 281, "#2865b1", 18
    )
    out += forest(rng, [(740, 273), (881, 252), (956, 243), (1052, 227), (1200, 196)], 279, "#154b99", 24)
    out += shape("#16478e", "M740 278H1200V331L1081 299 878 288 939 285Z")
    out += forest(rng, [(0, 243), (103, 264), (205, 267), (333, 286), (490, 295)], 300, "#144688", 24)
    out += shape("#144688", "M0 298H490L343 307 394 311 0 354Z")
    out += pines(rng, 1026, 1220, 302, 132, "#0c346c")
    out += shape("#0c346c", "M823 312L1026 291 1200 286V360H962L1008 345 889 342 1078 325Z")
    out += pines(rng, -4, 180, 326, 96, "#0b326b")
    out += shape("#0b326b", "M0 310L194 309 285 316 435 322 288 331 340 333 544 360H0Z")
    out += pines(rng, 1109, 1215, 376, 185, "#082554")
    out += pines(rng, 0, 81, 393, 173, "#082554")
    return out


def footer():
    rng = Random(32)
    result = shape("#e8f4ff", "M0 0H1200V110H0Z")
    result += shape(
        "#b4d7fb",
        ridge(
            rng,
            [
                (0, 2),
                (220, 59),
                (390, 20),
                (550, 62),
                (702, 46),
                (779, 56),
                (905, 19),
                (1015, 42),
                (1200, 10),
            ],
        )
        + "V110H0Z",
    )
    result += shape(
        "#6ca9ee",
        ridge(rng, [(0, 19), (194, 44), (350, 71), (540, 51), (688, 80), (910, 40), (1040, 54), (1200, 23)])
        + "V110H0Z",
    )
    result += forest(
        rng,
        [(0, 30), (190, 61), (311, 70), (580, 97), (724, 80), (949, 62), (1200, 51)],
        111,
        "#2768b7",
        18,
    )
    result += forest(
        rng,
        [(0, 59), (154, 71), (280, 91), (421, 99), (588, 110), (826, 97), (1020, 77), (1200, 52)],
        113,
        "#0d3978",
        29,
    )
    result += pines(rng, -6, 203, 125, 109, "#092756") + pines(rng, 1040, 1220, 126, 102, "#092756")
    return result
