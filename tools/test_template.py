from pptx import Presentation

from engine.template_helper import TemplateHelper

prs = Presentation("templates/HARF_Master.pptx")

slide = prs.slides[2]

header = TemplateHelper.find_shape(slide, "header")
gps = TemplateHelper.find_shape(slide, "gps")
sidebar = TemplateHelper.find_shape(slide, "sidebar")

print(header.text)
print(gps.text)
print(sidebar.text)