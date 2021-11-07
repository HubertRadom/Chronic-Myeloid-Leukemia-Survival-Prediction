import palettable.cartocolors.sequential as pcq


def transform_colors_for_plotly(colors):
    plotly_colors = []
    for color in colors:
        plotly_colors.append("rgb(" + str(color[0]) + "," + str(color[1]) + "," + str(color[2]) + ")")
    return plotly_colors


colors = transform_colors_for_plotly(pcq.DarkMint_3.colors)
