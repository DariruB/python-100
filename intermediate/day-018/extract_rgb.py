import colorgram

colors = colorgram.extract(r'C:\Users\A73913507\VSCodeProjects\python-100\intermediate\day-018\image.png', 30)
rgb_colors = []

for color in colors:
    new_color = (color.rgb.r, color.rgb.g, color.rgb.b)
    rgb_colors.append(new_color)

print(rgb_colors)