"""Optional PDF build. Run in repository root."""
from pathlib import Path
from subprocess import run
parts="theorem pins critical contact bridge coarse anchor dip local packing".split()
src=[Path('submission',k+'.md').read_text() for k in parts]
src[7]=src[7].replace('For any odd observable', '\\clearpage\n\nFor any odd observable')
src[7:9]=['\n\n'.join(src[7:9])]
run(['pandoc','-f','markdown','-o','submission/proof.pdf','-H','layout.tex',
 '-V','geometry:margin=19mm','-V','papersize:a4','-V','fontsize=10pt',
 '-V','colorlinks=true','-V','fontfamily:newtxtext'],
 input='\n\n\\clearpage\n\n'.join(src),text=True,check=True)
