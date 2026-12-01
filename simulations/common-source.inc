* Shared topology for the explicitly BULK-GROUNDED reproducibility cases.
* M1 terminal order: drain, gate, source, bulk. Bulk is node 0.
* Ideal source and load; no layout junction areas/perimeters supplied.
.include "tsmc081.lib"
.temp 27
.options reltol=1e-5 abstol=1e-12 vntol=1e-8
VDD vdd 0 1.8
VIN in 0 DC 0 AC 1 SIN(0 2m 1k 0 0 90)
RG1 vdd g 182k
RG2 g 0 100k
CG in g {CGVAL}
RD vdd d 1.4k
M1 d g s 0 CMOSN L=0.36u W=93.6u NRD=0 NRS=0 AD=0 AS=0 PD=0 PS=0
RS s 0 218
CS s 0 22.10u
CD d out {CDVAL}
RL out 0 10k
