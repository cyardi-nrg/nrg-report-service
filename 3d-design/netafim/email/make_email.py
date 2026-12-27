# Version: v1.0 (2026-12-27) — builds "Netafim - client email v1.0.html" (preliminary design email, drawings only) from the
# layout of the Satyen Gandhi draft (client email rules v1.14-v1.17). Inline images: cid:att0 = NRG logo, cid:att1 = drawings JPG.
import re, html
LINKS = [('Brochure','https://drive.google.com/file/d/1illaVNbH2xQ3hXzWJWS1ihJ3D5kKAgLs/view?usp=drive_link'),
         ('Presentation video','https://drive.google.com/file/d/1pOMaOizMC4rMV3MLGeXMC6tZ7NcXRGJZ/view?usp=drive_link'),
         ('Why choose NRG?','https://drive.google.com/file/d/11FJIkx-2BH8SHOmhVgFSrUgmhSe6hbDM/view?usp=sharing'),
         ('Project video','https://drive.google.com/file/d/1dXVOgJHJzstox4aEfD3vkb9HKjYSeTu8/view?usp=drive_link'),
         ('Drone video 1','https://drive.google.com/file/d/1Rq1hFNGDLfAD8dGhN9Iny8hIQ9lMsxYJ/view?usp=drive_link'),
         ('Drone video 2','https://drive.google.com/file/d/1Rr8yk4HMy1iIlSY7vmgOYXJy_0hlgqRD/view?usp=drive_link')]
def btn(t,u): return f'<td style="padding:0 8px 8px 0"><a href="{html.escape(u)}" style="display:inline-block;padding:9px 14px;border:1.5px solid #1a56db;border-radius:20px;font-size:13px;font-weight:700;color:#1a56db;text-decoration:none">{html.escape(t)}</a></td>'
def tile(v,l,bg,col): return f'''<td bgcolor="{bg}" width="33%" align="center" style="padding:0;background-color:{bg};border-radius:10px"><div style="background-color:{bg};border-radius:10px;padding:16px 6px">
      <div style="font-size:26px;font-weight:800;color:{col};line-height:1">{v}</div>
      <div style="font-size:12px;color:#5a6b85;margin-top:6px">{l}</div></div></td>'''
def nrg(v,l,size=15): return f'<div style="background-color:#f4f7fd;border-radius:10px;padding:14px 16px"><div style="font-size:{size}px;font-weight:800;color:#1a56db;line-height:1.35">{v}</div><div style="font-size:13px;color:#4b5563;line-height:1.5">{l}</div></div>'
H = f'''<div style="margin:0;padding:0;background-color:#eef1f7">
<table bgcolor="#eef1f7" width="100%" cellpadding="0" cellspacing="0" style="background-color:#eef1f7"><tr><td align="center" style="padding:20px 10px">
<table width="640" cellpadding="0" cellspacing="0" style="width:100%;max-width:640px;font-family:'Segoe UI',Roboto,Helvetica,Arial,sans-serif">
<tr><td bgcolor="#0b1f4b" style="background-color:#0b1f4b;border-radius:14px 14px 0 0;padding:0"><div style="background-color:#0b1f4b;border-radius:14px 14px 0 0;padding:26px 30px 22px">
  <table width="100%" cellpadding="0" cellspacing="0"><tr>
    <td valign="middle" width="96">
      <table cellpadding="0" cellspacing="0"><tr><td bgcolor="#ffffff" style="background-color:#ffffff;border-radius:12px;padding:0"><div style="background-color:#ffffff;border-radius:12px;padding:8px">
        <img src="cid:att0" width="76" height="74" alt="NRG Technologists" style="display:block;width:76px;height:74px;border:0">
      </div></td></tr></table>
    </td>
    <td valign="middle" style="padding-left:14px">
      <div style="font-size:18px;font-weight:800;color:#ffffff;line-height:1.2">NRG Technologists Pvt. Ltd.</div>
      <div style="font-size:12px;color:#9fb3e0;margin-top:3px">Renewable energy solutions since 1985</div>
    </td>
    <td valign="middle" align="right" style="font-size:12px;color:#9fb3e0;line-height:1.5">Solar EPC<br>Vadodara</td>
  </tr></table>
  <div style="height:2px;margin:20px 0 18px;border-radius:2px;background-color:#f5a623"></div>
  <div style="font-size:12px;font-weight:700;letter-spacing:2px;color:#f5a623">PRELIMINARY ROOFTOP SOLAR DESIGN</div>
  <div style="font-size:26px;font-weight:800;color:#ffffff;margin-top:6px;line-height:1.25">Netafim Irrigation India Pvt Ltd</div>
  <div style="font-size:14px;color:#c9d5f2;margin-top:4px">HO building and Utilities building · Vadodara</div>
</div></td></tr>
<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:24px 30px 6px">
  <table width="100%" cellpadding="0" cellspacing="0"><tr>
    {tile('46.15 kWp','Solar system','#f4f7fd','#1a56db')}
    <td width="10"></td>
    {tile('66,900','Units a year','#f4f7fd','#1a56db')}
    <td width="10"></td>
    {tile('₹5.3 lakh','Estimated savings a year','#fff7ea','#e0571b')}
  </tr></table>
  <div style="font-size:12.5px;color:#5a6b85;text-align:center;margin:12px 0 0">65 × 710 Wp panels · HO building 37 · Utilities building 28 · 10° facing south</div>
</td></tr>
<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:22px 30px 6px;font-size:15px;color:#1f2937;line-height:1.65">
  <p style="margin:0 0 14px">Dear Sir,</p>
  <p style="margin:0 0 14px">Greetings from NRG Technologists! Thank you for considering <b>NRG Solar</b> for rooftop solar at Netafim.</p>
  <p style="margin:0 0 14px">After our site visit, we have prepared a <b>preliminary design for a 46.15 kWp solar system</b> on the terraces of your HO building and Utilities building, with 3D views of how it will look. The panels sit on raised GI tables, just above the parapets, in rows of two with a walkway behind each table for cleaning. The DG enclosure, AC units, VRV units and water tanks are all kept clear, and on the Utilities building the columns are placed clear of the existing RCC column stubs.</p>
  <p style="margin:0;font-size:12.5px;color:#6b7280">Estimated savings at about ₹8 per unit (tariff with fuel charges and duty); we will refine this with your electricity bill.</p>
</td></tr>
<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:22px 30px 8px">
  <img src="cid:att1" width="580" alt="Roof layout and 3D views — Netafim Irrigation India" style="display:block;width:100%;max-width:580px;height:auto;border:0">
  <div style="font-size:12.5px;color:#6b7280;line-height:1.6;margin-top:12px">HO building: three tables of 8 + 6, 2 + 5 and 8 + 8 panels (26.27 kWp) · Utilities building: two tables of 7 + 7 panels (19.88 kWp). All panels face south at 10°, lowest edge 3 ft above the terrace, on GI tables with one column under each row, all within the parapets.</div>
</td></tr>
<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:22px 30px 8px">
  <table bgcolor="#0b1f4b" width="100%" cellpadding="0" cellspacing="0" style="background-color:#0b1f4b;border-radius:12px"><tr><td bgcolor="#0b1f4b" style="padding:0;background-color:#0b1f4b;border-radius:12px"><div style="background-color:#0b1f4b;border-radius:12px;padding:22px 24px">
    <div style="font-size:12px;font-weight:700;letter-spacing:2px;color:#f5a623">NEXT STEP</div>
    <div style="font-size:16px;font-weight:700;color:#ffffff;margin:6px 0 8px">Let us review the design together</div>
    <div style="font-size:14px;color:#c9d5f2;line-height:1.6">We would like to meet you to go through this layout and note any changes you would like — areas to keep free, access to equipment, or anything else. Once the design is final, we will send you our detailed proposal.</div>
    <table cellpadding="0" cellspacing="0" style="margin-top:16px"><tr><td bgcolor="#f5a623" style="background-color:#f5a623;border-radius:8px">
      <a href="mailto:cyardi@nrgtechnologists.com?subject=Netafim%20rooftop%20solar%20-%20design%20review" style="display:inline-block;padding:11px 22px;font-size:14px;font-weight:700;color:#0b1f4b;text-decoration:none;background-color:#f5a623;border-radius:8px">Book a design review →</a>
    </td></tr></table>
  </div></td></tr></table>
</td></tr>
<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:26px 30px 6px">
  <div style="font-size:20px;font-weight:800;color:#0b1f4b">Choose experience. Choose reliability.</div>
  <div style="font-size:14px;color:#4b5563;line-height:1.65;margin:8px 0 16px">Choosing a solar partner is a decision for the next 25 years. NRG has been in the energy business since <b>1985</b> — founded by <b>Dr. Narendra Yardi, PhD from IIT Bombay</b>, one of India's early pioneers in solar energy systems, and led today by <b>Chaitanya Yardi</b> (M.S. Mechanical Engineering, Texas A&amp;M University, USA). We have designed and installed solar for industries, homes and housing societies across Gujarat.</div>
  <div style="font-size:12px;font-weight:700;letter-spacing:2px;color:#5a6b85;margin-bottom:10px">WHAT MAKES NRG DIFFERENT</div>
  <table width="100%" cellpadding="0" cellspacing="0"><tr>
    <td width="50%" valign="top" style="padding:0 6px 12px 0">{nrg('41+ years','in the energy sector, with a team of qualified engineers',22)}</td>
    <td width="50%" valign="top" style="padding:0 0 12px 6px">{nrg('L&amp;T · ONGC · Schneider · ABB · Ultratech','trusted by demanding industrial clients')}</td>
  </tr><tr>
    <td width="50%" valign="top" style="padding:0 6px 12px 0">{nrg('End-to-end','feasibility, engineering, installation, commissioning and net-metering')}</td>
    <td width="50%" valign="top" style="padding:0 0 12px 6px">{nrg('After-sales support','a dedicated team for your system, long after installation')}</td>
  </tr></table>
</td></tr>
<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:14px 30px 6px">
  <div style="font-size:12px;font-weight:700;letter-spacing:2px;color:#5a6b85;margin-bottom:10px">KNOW MORE ABOUT NRG</div>
  <table cellpadding="0" cellspacing="0"><tr>{''.join(btn(*l) for l in LINKS[:3])}</tr></table>
  <table cellpadding="0" cellspacing="0"><tr>{''.join(btn(*l) for l in LINKS[3:])}</tr></table>
</td></tr>
<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:20px 30px 28px;border-radius:0 0 14px 14px;font-size:15px;color:#1f2937;line-height:1.6">
  <p style="margin:0 0 18px">Kindly let us know a convenient time to meet. We look forward to partnering with you.</p>
  <p style="margin:0 0 2px">Warm regards,</p>
  <table cellpadding="0" cellspacing="0" style="margin-top:8px"><tr>
    <td style="border-left:3px solid #f5a623;padding:2px 0 2px 14px">
      <div style="font-size:17px;font-weight:800;color:#0b1f4b">Chaitanya Yardi</div>
      <div style="font-size:13px;color:#4b5563">B.E., M.S. (USA) · Director (Marketing)</div>
      <div style="font-size:13px;color:#4b5563;margin-top:4px">NRG Technologists Pvt. Ltd.</div>
      <div style="font-size:13px;color:#4b5563">Mobile +91 98246 52624 · Office +91 (0265) 2642094, 2656167</div>
      <div style="font-size:13px"><a href="mailto:cyardi@nrgtechnologists.com" style="color:#1a56db;text-decoration:none">cyardi@nrgtechnologists.com</a> · <a href="https://www.nrgtechnologists.com" style="color:#1a56db;text-decoration:none">nrgtechnologists.com</a></div>
    </td></tr></table>
</td></tr>
<tr><td align="center" style="padding:16px 10px 6px;font-size:11.5px;color:#8a93a6;line-height:1.6">
  <b>NRG Technologists Pvt. Ltd.</b> · 989/6, GIDC Makarpura, Vadodara 390010, Gujarat<br>
  Providing Renewable Energy Solutions Since 1985 · Quality | Commitment | Value
</td></tr>
</table>
</td></tr></table>
</div>'''
open('Netafim - client email v1.0.html','w').write(H)
# preview copy with real image paths
open('/tmp/claude-0/s/417969733841/scratchpad/preview.html','w').write(H.replace('cid:att0','file:///home/user/nrg-report-service/3d-design/netafim/email/nrg-logo.png').replace('cid:att1','file:///home/user/nrg-report-service/3d-design/netafim/email/Netafim%20-%20drawings%20v1.0.jpg'))
print(len(H))
