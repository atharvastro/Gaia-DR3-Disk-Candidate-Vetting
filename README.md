Gaia DR3 Astrometric Vetting for Disk Detective Candidates



A Python-based astrophysical vetting script built with astroquery and astropy to cross-match candidate circumstellar disk host stars from NASA's Disk Detective project against live ESA Gaia DR3 astrometric data and filter out unresolved binary false positives.



Key Catch: Unresolved Binary Detection (RUWE = 9.86)



Visually, Subject 117081091 (WISE J091619.59-724616.5) appears clean, round, and centered across optical and near-infrared frames, with no entry in SIMBAD (#nosimbad). However, follow-up astrometric querying against ESA Gaia DR3 revealed a high Renormalised Unit Weight Error (RUWE = 9.86, well above the single-star threshold of 1.4), flagging it as a likely unresolved close binary system rather than a true single-star debris disk host.



Vetting Result





Subject ID	WISE ID	Gaia Parallax (mas)	Gaia RUWE	Vetting Status

117081091

&#x09;J091619.59-724616.5	1.510	9.86	FLAG (Possible Binary - High RUWE)





Requirements



• Python 3.10+

• astroquery

• astropy

