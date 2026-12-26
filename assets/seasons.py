"""How the painting changes through the year in Hamirpur. Colours map from the winter painting to each season."""
import datetime as dt

MONTHS = "winter winter spring spring summer summer monsoon monsoon monsoon autumn autumn winter".split()


def today():
    return MONTHS[(dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=5, minutes=30)).month - 1]


def look(sky, hills, ridge, roof, water, stream, moon, peaks, tree, flower, ink=None):
    m = dict(zip(("#0d1837", "#1f3a6c", "#5b83b6", "#a9c6e3"), sky))
    m |= dict(zip(("#0f1d40", "#27457a", "#6e93c3", "#c6d9ea"), sky))  # the same sky through the café window
    m |= dict(zip(("#41689f", "#375c93", "#30528a", "#294879", "#223e6c", "#1d3662", "#1a305b"), hills))
    m |= dict(zip(("#bcd3e9", "#edf3f9"), ridge)) | {"#edf3f8": roof}
    m |= dict(zip(("#142850", "#0d1a3a", "#12285a", "#0a1633", "#060d20", "#0d1a38"), water))
    m |= dict(zip(("#bcd3ea", "#edf3fa"), stream)) | dict(zip(("#edf3f5", "#cfdfed", "#f2f5f3"), moon))
    m |= dict(zip(("#4a70a6", "#6e93c2", "#a9c6e2", "#86a7cc", "#7da0cb"), peaks))
    m |= dict(zip(("#12224a", "#152853", "#bcd3eb"), tree)) | dict(zip(("#f6efdd", "#d9dac8", "#dcd6c0"), flower))
    m |= {"#29477a": hills[5], "#3d6196": peaks[0], "#4a6fa5": peaks[1], "#1c3463": water[0]}  # hills and lake through the café window
    return m | (dict.fromkeys(("#0d1836", "#132347", "#182c57"), ink) if ink else {})


COLOURS = {
    "winter": {},
    "spring": look(("#34508f", "#7f7fb8", "#e0a3b8", "#fbdcd0"), ("#5b8a72", "#4f7e69", "#467461", "#3d6957", "#355e4f", "#2f5548", "#2a4d43"), ("#8fc28a", "#c3e3a4"), "#e9b7bf",
                   ("#2f5478", "#23405f", "#2b567d", "#1c3a5a", "#12263f", "#1a3148"), ("#8fc3dc", "#cbe8f0"), ("#fff4e2", "#f5dcc6", "#fff4e2"), ("#7d86b4", "#a99fc6", "#efc9cf", "#c9b0cc", "#b9a6c8"),
                   ("#e58fa9", "#f2b3c4", "#fbdbe2"), ("#fbd3de", "#f0a9bd", "#f3bccb"), "#1f2a44"),
    "summer": look(("#1f6fae", "#3f9ad0", "#93d0e8", "#fdeebb"), ("#4c8a4b", "#437e46", "#3b7342", "#33683e", "#2d5e3b", "#285538", "#234d36"), ("#a8cf5c", "#dcea86"), "#e2b565",
                   ("#1d6d92", "#14527a", "#1a7199", "#0f4c70", "#08304c", "#123f58"), ("#6fc4dc", "#c4eef2"), ("#ffd95a", "#ffc93f", "#ffd95a"), ("#5d8fb0", "#83b3cc", "#c5e2ea", "#a3cbdc", "#94c0d5"),
                   ("#2f7040", "#3f8a48", "#9cc95a"), ("#ffd44f", "#f3b32f", "#f7c23f"), "#173044"),
    "monsoon": look(("#22343f", "#3b5560", "#6b8890", "#a9bdbd"), ("#3f6f5e", "#376555", "#305b4d", "#2a5246", "#254a40", "#20423a", "#1c3b35"), ("#5f9a72", "#8fbf8a"), "#6f8f8a",
                    ("#1d3f4a", "#15303a", "#1c4450", "#102b35", "#081a21", "#122830"), ("#8fb3b8", "#cfe0de"), ("#cfd8d2", "#b9c5c0", "#cfd8d2"), ("#4f6b75", "#6f8a92", "#a3b8bb", "#8aa2a8", "#7d969d"),
                    ("#1f4a40", "#28584a", "#5f9a72"), ("#f4f7ee", "#cfdccb", "#d9e3d3"), "#14252c"),
    "autumn": look(("#2c2350", "#7a3a60", "#e0785a", "#ffd08a"), ("#a5623a", "#965635", "#864b33", "#764131", "#67382f", "#5a302d", "#4f2b2b"), ("#dc8f3e", "#f3bd62"), "#c9703a",
                   ("#3c2a4c", "#2a1d3a", "#46305a", "#281b3a", "#160e22", "#2b1d30"), ("#b98a9c", "#e9c3b4"), ("#ffe3a6", "#f5c97e", "#ffe3a6"), ("#7a5078", "#a06a80", "#f2b98e", "#c98a82", "#b87a80"),
                   ("#c9502f", "#e07b33", "#f5b04a"), ("#ffab3d", "#e8812b", "#f09a35"), "#25152c"),
}
WELCOME = {"winter": "Come in from the cold.", "spring": "Come see the blossoms.", "summer": "Come in, stay cool.", "monsoon": "Come in out of the rain.", "autumn": "Come in, the kettle's on."}



# Who keeps the lanterns in each season: name, clothes, fold, skin, shade, trim. Their faces and hair are in people.py.
KEEPERS = {
    "winter": ("Deepa", "#2c4560", "#1b2e43", "#e2bd9b", "#bb8a6c", "#dcded3"),
    "spring": ("Bahar", "#5f9a78", "#3f7558", "#b57a55", "#8a5338", "#ffd3dd"),
    "summer": ("Suraj", "#e8694a", "#b94a33", "#c98a5c", "#9a5f3b", "#ffe9c2"),
    "monsoon": ("Megha", "#e0a52f", "#a8741c", "#8f5a3e", "#683c2a", "#f7dd9b"),
    "autumn": ("Chinar", "#6d4a3a", "#493026", "#d3a27c", "#a87451", "#e2a23c"),
}
