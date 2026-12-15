
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

WorkingPath = Path(__file__).parent.parent
OutputPath = WorkingPath / "output"


# Create our newspaper canvas
Newspaper = Image.new("RGB", (800, 1100), "#fef3d8")

# Get drawing context
Draw = ImageDraw.Draw(Newspaper)

# Load fonts
TitleFont = ImageFont.truetype("times.ttf", 65)
HeadlineFont = ImageFont.truetype("arialbd.ttf", 38)
BodyFont = ImageFont.truetype("arial.ttf", 20)



def DrawNewspaper():
    # Newspaper title
    Draw.text(
        (225, 30),
        "PAPERBOI",
        font=TitleFont,
        fill="#171717",
        align= "center"
    )

    # Date label
    Draw.text(
        (280, 15),
        "DATE: XXX/XXX/XXX",
        font=BodyFont,
        fill="#171717",
        align= "center"

    )

    # Separator line
    Draw.line(
        (40, 115, 760, 115),
        fill="#171717",
        width=3
    )

    # Main headline
    Draw.text(
        (40, 145),
        "Here's your news stories for today",
        font=HeadlineFont,
        fill="#171717"
    )

    # Article description
    Draw.text(
        (40, 205),
        "INTRODUCTARY TEXT: FunFacts,SmallNews,Etc..",
        font=BodyFont,
        fill="#333333"
    )

    # Main Story Box
    Draw.rectangle(
        (44, 309, 753, 500),
        outline= "#030303",
        width= 3
    )
    # Seconday story Box
    Draw.rectangle(
        (20, 606, 290, 1064),
        outline= "#030303",
        width= 3
    )

    # Teritary story Box
    Draw.rectangle(
        (325, 606, 768, 1064),
        outline= "#030303",
        width= 3
    )



def PrintPaper():
    # Save newspaper
    Newspaper.save(OutputPath/"Paperboi.png")


