from astroquery.gaia import Gaia

print("=== NASA Disk Detective: Gaia DR3 TYGO-Ready Checker ===")
print("(Type 'exit' anytime to quit)\n")

while True:
    user_input = input("Paste RA and Dec (e.g. 347.7959966 +63.1360660): ").strip()
    if user_input.lower() in ["exit", "quit", "q"]:
        break

    try:
        parts = user_input.replace(",", " ").split()
        ra, dec = float(parts[0]), float(parts[1])

        query = f"""
        SELECT source_id, parallax, parallax_error, ruwe, phot_g_mean_mag, classprob_dsc_combmod_galaxy
        FROM gaiadr3.gaia_source
        WHERE CONTAINS(POINT(ra, dec), CIRCLE({ra}, {dec}, 0.00139)) = 1
        ORDER BY phot_g_mean_mag ASC
        """

        try:
            res = Gaia.launch_job(query).get_results()
        except Exception:
            res = Gaia.launch_job_async(query, verbose=False).get_results()

        if len(res) == 0:
            print("-> RESULT: NO GAIA MATCH (Likely faint galaxy or artifact -> Skip)\n")
        elif len(res) > 1:
            print(f"-> RESULT: CONTAMINATION ({len(res)} sources within 5 arcsec -> Skip)\n")
        else:
            plx = float(res['parallax'][0])
            e_plx = float(res['parallax_error'][0])
            ruwe = float(res['ruwe'][0])
            gal_prob = float(res['classprob_dsc_combmod_galaxy'][0]) if res['classprob_dsc_combmod_galaxy'][0] is not None else 0.0
            src_id = res['source_id'][0]

            if gal_prob > 0.2:
                print(f"-> RESULT: GALAXY / NOT ROUND! (Galaxy Prob: {gal_prob:.1%}) -> Skip\n")
            elif plx > 0.5 and ruwe < 1.4:
                print(f"-> RESULT: PASS! (Single Star | Plx: {plx:.4f} | e_Plx: {e_plx:.4f} | RUWE: {ruwe:.2f} | GalProb: {gal_prob:.1%}) -> TYGO READY!\n")
            elif ruwe >= 1.4:
                print(f"-> RESULT: FLAG! (Possible Binary | Plx: {plx:.4f} | RUWE: {ruwe:.2f}) -> COMMENT THIS!\n")
            else:
                print(f"-> RESULT: SKIP (Low/Negative Parallax: {plx:.4f} mas | RUWE: {ruwe:.2f})\n")

    except Exception as e:
        print(f"Error: {e}. Try again!\n")
