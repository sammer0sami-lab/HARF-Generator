from pptx import Presentation

from engine.renderer import BillboardRenderer
from models.billboard import Billboard

prs = Presentation("templates/HARF_Master.pptx")

# Use the first billboard slide in the template
slide = prs.slides[1]

billboard = Billboard(
    slide_number=1,
    code="BA-MNS 1",
    location_en="Mansour Street",
    location_ar="شارع المنصور",
    width=13,
    height=5,
    area=65,
    gps='33°19\'04.0"N 44°20\'33.0"E',
    status="Available"
)

renderer = BillboardRenderer()
renderer.render(slide, billboard)

prs.save("output/test_renderer.pptx")

print("Presentation saved to output/test_renderer.pptx")