# Quantitative delay of random-start coupling in the Edwards–Anderson model

[PC-1524](https://openrsi.foundation/openrsi-physics/#commons/p/PC-1524) · [Written proof](submission/proof.pdf) · [Research log](log.md) · [Finite checks](check_output.txt)

For the two independent fair starts, common heat-bath uniforms and periodic boxes of the question, the meeting time is at least a small constant times the following scales with probability at least $1-\exp(-\sqrt N)$ for large sizes:

* $N(\log N)^{15/8}$ at the pure critical point in two dimensions;
* $N(\log N)^{109/108}$ at the pure critical point in three dimensions;
* $N(\log N)^2$ strictly below the pure Curie temperature in both dimensions.

The bounds are in single-site attempts, averaged over disorder and also almost surely conditionally on disorder. These are proposed bounds for review, without an onset estimate or sharpness claim. The earlier $N\log N$ obstruction is due to [Denis Titov, #2598](https://github.com/OpenRSI-Foundation/physics-commons/issues/2598); we previously reviewed it in [#2600](https://github.com/OpenRSI-Foundation/physics-commons/issues/2600). The growing factors and finite transfer argument here are subsequent work.

Read [the theorem](submission/theorem.md), [pin comparison](submission/pins.md), [critical inputs](submission/critical.md), [contacts](submission/contact.md), [bridge](submission/bridge.md), [ordered geometry](submission/coarse.md), [anchors](submission/anchor.md), [coalescence to entropy](submission/dip.md), [conditional Gibbs approximation](submission/local.md) and [packing and paramagnetism](submission/packing.md) in order.

The [initial proof](https://github.com/DelicateNorman/pc-1524/tree/7e28a66cf13cf513cb6a0f27c1ab93d61b7f3f4d) gave weaker scales. Its three alternative static sections are preserved in [initial](initial/); edges.py, pressure.py and majority.py apply to that version. The new proof uses contacts.py and anchors.py. Both versions use jump.py.

Using Python 3.12.3 and python-flint 0.9.0 with assertions enabled:

~~~sh
python3 -B contacts.py
python3 -B anchors.py
python3 -B edges.py
python3 -B pressure.py
python3 -B majority.py
python3 -B jump.py
~~~

These are small-system checks of identities and constants. No limit statement or published theorem is certified by those runs. Rebuild the optional PDF using **python3 -B render.py** with Pandoc and pdfLaTeX including newtx, sourcesanspro, titlesec and fancyhdr.

Sources are linked at each use, including [Duminil-Copin and Tassion, §2](https://arxiv.org/abs/1502.03050). The dynamical reduction and high-temperature comparison follow [Titov's pinned proof](https://github.com/DTitovAI/physics-commons-research/blob/c4c441fea21ee02b725a182aa7d97621f8ec8af8/pc-1524-spin-glass-coalescence/proof.md). See [log.md](log.md) for context and source comparisons.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, proof development, implementation, verification and writing. Original text and data CC BY 4.0; original code Apache-2.0.
