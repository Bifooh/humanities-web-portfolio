from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / '20th Century Cultural Overview and Art Music Analyses.docx'

opening = "A family in the 1940s might hear news of war on the radio. Their grandchildren could watch another conflict on television and look up information on a computer. That change in communication was only one part of a much larger story. Two world wars, independence movements, and new ideas about rights changed people's daily lives. Artists and composers also found new ways to express a world that often felt uncertain."
thesis = "The twentieth century reshaped politics, culture, and the way people share information, and its legacy influences the kind of software I hope to build."

paragraphs = [
    "World War I ended several European empires, while World War II brought even greater destruction, including the Holocaust and the bombing of cities. After the second war, the United Nations formed in 1945 to encourage cooperation and prevent future conflicts. The United States and the Soviet Union then competed for power during the Cold War. The Berlin Wall became a visible symbol of that division. Meanwhile, people in Asia and Africa fought for independence from colonial rule. These changes redrew political borders, but they also forced people to ask who should have the power to govern them. [1, 2]",
    "Political change reached into ordinary life. In the United States, the civil rights movement challenged segregation, and women's movements pressed for more opportunities in work and public life. Around the world, independence movements challenged the idea that one nation should control another. Art reflected this willingness to question familiar rules. In Les Demoiselles d'Avignon, Picasso broke bodies into sharp shapes rather than presenting them in a traditional, realistic way. Magritte's Empire of Light placed a daytime sky above a dark street. These paintings are very different, but both ask viewers to stop and reconsider what they expect to see. [2, 3, 4]",
    "Film and other mass media gave people new ways to understand and debate the century's conflicts. Newsreels and later television brought images of war and protest to audiences far from the events themselves. Films could tell stories about civilian life in wartime, while governments could also use moving images as propaganda. Seeing more did not always mean understanding more; viewers still had to ask who made an image and why. Music offered its own kind of response. Stravinsky's The Rite of Spring startled audiences with forceful rhythms and dissonance. Copland's Rodeo used folk tunes and a western setting to tell a recognizable American story. Both works show how sound can shape the way people feel about their time and place. [5, 6]",
    "The Information Revolution changed my own future most directly. Computers became common tools, and in 1989 Tim Berners-Lee proposed the World Wide Web so researchers could share information more easily. I am interested in software engineering and entrepreneurship because I like the idea of building useful tools for people. Today I can learn how software works, test an idea, and share it with others in ways that would have been difficult before the Web. That access gives me opportunities, but it also brings responsibility. If I build something, I want it to be clear, accessible, and respectful of the people who use it. The century's history reminds me that technology matters most when it serves a real human need. [7]",
]

works = [
    ("Les Demoiselles d'Avignon — Pablo Picasso (1907)", "Five women face the viewer in a space that feels crowded and flat. Their bodies are made of sharp angles, and the faces on the right resemble African masks. The painting unsettles me because it does not let me look at the figures as a simple, beautiful scene. Picasso was experimenting with a new way to show form, but the African influence also raises a question about how European artists used art from colonized cultures. The work matters because it changed painting while revealing tensions in the world around it. [3]"),
    ("Empire of Light — René Magritte (1953–54)", "A house and street are dark, as if it is night, but the sky above them is bright blue. Magritte paints both parts in a realistic style, which makes their impossible combination feel even stranger. I first notice the calm scene, then realize that its light does not make sense. That pause is the point: the painting makes an ordinary place feel unfamiliar. It reminds me that what looks obvious at first may deserve a second look. [4]"),
    ("The Rite of Spring — Igor Stravinsky (1913)", "The opening bassoon plays high in its range, creating an unusual, almost uncertain sound. Later, heavy beats, sudden accents, and crowded orchestral textures make the music feel tense. Stravinsky wrote the score for a ballet about a ritual sacrifice, and the music refuses the smooth balance I expect from an older ballet. Its energy feels both unsettling and alive. I hear in it an early twentieth-century desire to break rules and find a different language for change. [5]"),
    ("Rodeo — Aaron Copland (1942)", "Copland's ballet draws on folk material and the image of the American West. In its famous 'Hoe-Down,' quick rhythms and bright orchestral sounds create a lively, communal feeling. It is easy to enjoy the piece, but it is also worth asking what kind of America it presents. The western setting is one story about national identity, not everyone's story. Rodeo shows how music can make a cultural image feel familiar and memorable. [6]"),
]

references = [
    "[1] United Nations. 'History of the United Nations.' https://www.un.org/en/about-us/history-of-the-un",
    "[2] United Nations. 'Decolonization.' https://www.un.org/en/global-issues/decolonization/",
    "[3] Museum of Modern Art. 'Pablo Picasso. Les Demoiselles d'Avignon. 1907.' https://www.moma.org/collection/works/79766",
    "[4] Peggy Guggenheim Collection. 'René Magritte, Empire of Light.' https://www.guggenheim.org/artwork/2594",
    "[5] Carnegie Hall. 'The Rite of Spring' curriculum guide. https://www.carnegiehall.org/uploadedFiles/Resources_and_Components/PDF/WMI/ROS_curriculum_guide.pdf",
    "[6] Aaron Copland. 'Rodeo (ballet).' https://www.aaroncopland.com/works/rodeo-ballet/",
    "[7] CERN. 'The Birth of the Web.' https://home.cern/science/computing/the-birth-of-the-web/",
]

doc = Document()
section = doc.sections[0]
section.top_margin = section.bottom_margin = Inches(.85)
section.left_margin = section.right_margin = Inches(.9)

for name in ('Normal', 'Title', 'Heading 1', 'Heading 2'):
    style = doc.styles[name]
    style.font.name = 'Times New Roman'
    style.font.color.rgb = None
    style._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
normal = doc.styles['Normal']
normal.font.size = Pt(11)
normal.paragraph_format.line_spacing = 1.08
normal.paragraph_format.space_after = Pt(5)
title_style = doc.styles['Title']
title_style.font.size = Pt(18)
title_style.font.bold = True
title_style.paragraph_format.space_after = Pt(14)
for border in title_style.element.xpath('./w:pPr/w:pBdr/w:bottom'):
    border.set(qn('w:val'), 'nil')
for name, size in [('Heading 1', 14), ('Heading 2', 11)]:
    style = doc.styles[name]
    style.font.size = Pt(size)
    style.font.bold = True
    style.paragraph_format.space_before = Pt(12)
    style.paragraph_format.space_after = Pt(6)
    style.paragraph_format.keep_with_next = True

doc.add_paragraph('The Twentieth Century: Culture, Art, and Music', 'Title')
doc.add_heading('Cultural Overview', 1)
p = doc.add_paragraph()
p.add_run(opening + ' ')
p.add_run(thesis).underline = True
for paragraph in paragraphs:
    doc.add_paragraph(paragraph)

doc.add_page_break()
doc.add_heading('Art and Music Analyses', 1)
for heading, analysis in works:
    doc.add_heading(heading, 2)
    doc.add_paragraph(analysis)

doc.add_heading('References', 1)
for reference in references:
    p = doc.add_paragraph(reference)
    p.paragraph_format.left_indent = Inches(.3)
    p.paragraph_format.first_line_indent = Inches(-.3)
    for run in p.runs:
        run.font.size = Pt(10)

doc.save(OUTPUT)
website_data = {
    'overview': {'opening': opening, 'thesis': thesis, 'paragraphs': paragraphs},
    'modernWorks': [
        {'type': kind, 'title': title, 'maker': maker, 'date': date, 'source': source, 'venue': venue, 'analysis': analysis}
        for (heading, analysis), (kind, title, maker, date, source, venue) in zip(works, [
            ('Visual art', 'Les Demoiselles d’Avignon', 'Pablo Picasso', '1907', 'https://www.moma.org/collection/works/79766', 'Museum of Modern Art'),
            ('Visual art', 'Empire of Light', 'René Magritte', '1953–54', 'https://www.guggenheim.org/artwork/2594', 'Peggy Guggenheim Collection'),
            ('Music', 'The Rite of Spring', 'Igor Stravinsky', '1913', 'https://www.carnegiehall.org/uploadedFiles/Resources_and_Components/PDF/WMI/ROS_curriculum_guide.pdf', 'Carnegie Hall program notes'),
            ('Music', 'Rodeo', 'Aaron Copland', '1942', 'https://www.aaroncopland.com/works/rodeo-ballet/', 'Aaron Copland official work page'),
        ])
    ],
    'modernReferences': [
        {'label': label, 'url': url} for label, url in [
            ('[1] United Nations, History of the United Nations', 'https://www.un.org/en/about-us/history-of-the-un'),
            ('[2] United Nations, Decolonization', 'https://www.un.org/en/global-issues/decolonization/'),
            ('[3] Museum of Modern Art, Les Demoiselles d’Avignon', 'https://www.moma.org/collection/works/79766'),
            ('[4] Guggenheim, Empire of Light', 'https://www.guggenheim.org/artwork/2594'),
            ('[5] Carnegie Hall, The Rite of Spring', 'https://www.carnegiehall.org/uploadedFiles/Resources_and_Components/PDF/WMI/ROS_curriculum_guide.pdf'),
            ('[6] Aaron Copland, Rodeo', 'https://www.aaroncopland.com/works/rodeo-ballet/'),
            ('[7] CERN, The Birth of the Web', 'https://home.cern/science/computing/the-birth-of-the-web/'),
        ]
    ],
}
(ROOT / 'src/data/twentiethCentury.ts').write_text(''.join(
    f'export const {name} = {json.dumps(value, ensure_ascii=False, indent=2)}\n\n'
    for name, value in website_data.items()
).rstrip() + '\n')
print(OUTPUT)
