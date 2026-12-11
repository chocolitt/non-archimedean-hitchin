from pathlib import Path
root=Path('/Users/daniellitt/Documents/GitHub/esbt-p-adic')
p=root/'notes/exposition_geometry_section.tex';s=p.read_text().replace(',qquad',',\\qquad');p.write_text(s)
parts=['front','numerical_section','geometry_section','arithmetic_section','cubic_disks_section','comparison_section']
text='\n\n'.join((root/f'notes/exposition_{part}.tex').read_text() for part in parts)
text+='\n\n\\appendix\n\n'+(root/'notes/exposition_jet_appendix.tex').read_text()
text+='\n\n'+(root/'notes/exposition_references.tex').read_text()
(root/'notes/normal_spectral_surfaces.tex').write_text(text)
(root/'tmp/pdfs/normal_spectral_surfaces').mkdir(parents=True,exist_ok=True)
