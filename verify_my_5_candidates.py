import csv
from datetime import datetime, timezone
from astroquery.gaia import Gaia
from astropy.coordinates import SkyCoord
import astropy.units as u

# Unresolved binary false-positive caught via Gaia DR3 astrometry (Subject ID, WISE ID, RA, Dec)
candidates = [
    ("117081091", "J091619.59-724616.5", 139.0816610, -72.7712592),
]

timestamp_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
output_rows = []

print(f"Verification Run: {timestamp_utc}\n")
print(f"{'Subject':<10} | {'WISE ID':<20} | {'Plx (mas)':<10} | {'RUWE':<6} | {'Status'}")
print("-" * 75)

for sub_id, wise_id, ra, dec in candidates:
    coord = SkyCoord(ra=ra, dec=dec, unit=(u.deg, u.deg), frame='icrs')
    job = Gaia.cone_search_async(coord, radius=5 * u.arcsec)
    res = job.get_results()

    if len(res) > 0:
        plx = float(res['parallax'][0])
        ruwe = float(res['ruwe'][0])

        # Verify stellar distance (parallax > 0.5 mas) and single-star astrometric fit (RUWE < 1.4)
        if plx > 0.5 and ruwe < 1.4:
            status = "PASS (Confirmed Single Star)"
        elif ruwe >= 1.4:
            status = "FLAG (Possible Binary - High RUWE)"
        else:
            status = "CHECK (Low/No Parallax)"

        print(f"{sub_id:<10} | {wise_id:<20} | {plx:<10.3f} | {ruwe:<6.2f} | {status}")
        output_rows.append([timestamp_utc, sub_id, wise_id, ra, dec, round(plx, 4), round(ruwe, 3), status])
    else:
        print(f"{sub_id:<10} | {wise_id:<20} | {'N/A':<10} | {'N/A':<6} | No Gaia Match")
        output_rows.append([timestamp_utc, sub_id, wise_id, ra, dec, "N/A", "N/A", "No Gaia Match"])

# Save permanent UTC-timestamped CSV log for repository documentation
with open("verified_candidates_log.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp_UTC", "Subject_ID", "WISE_ID", "RA_deg", "Dec_deg", "Parallax_mas", "RUWE", "Vetting_Status"])
    writer.writerows(output_rows)

print("\nSaved log to verified_candidates_log.csv")
