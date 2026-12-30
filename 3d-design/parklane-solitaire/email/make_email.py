# Version: v1.0 (2026-12-27) - builds "Parklane Solitaire - client email v1.0.html" (preliminary design email, drawings only, apartment
# society: Option 1 common 70 kW, Option 2 panels per flat; 625 vs 710 Wp). Layout of the Netafim email v1.0 (client email rules v1.14-v1.17).
# Inline images: cid:att0 = NRG logo, cid:att1 = "Parklane Solitaire - drawings v1.0.jpg". Savings at about Rs 7 a unit (common meter).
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
def row(a, b, c, head=False):
    st = 'font-weight:700;color:#0b1f4b;background-color:#f4f7fd' if head else 'color:#1f2937'
    bg = ' bgcolor="#f4f7fd"' if head else ''
    return (f'<tr><td{bg} style="padding:8px 10px;border-bottom:1px solid #e3e8f2;font-size:13.5px;{st}">{a}</td>'
            f'<td{bg} align="center" style="padding:8px 10px;border-bottom:1px solid #e3e8f2;font-size:13.5px;{st}">{b}</td>'
            f'<td{bg} align="center" style="padding:8px 10px;border-bottom:1px solid #e3e8f2;font-size:13.5px;{st}">{c}</td></tr>')
TABLE = ('<table width="100%" cellpadding="0" cellspacing="0" style="border:1px solid #e3e8f2;border-radius:10px;border-collapse:separate;overflow:hidden">'
  + row('', '625 Wp panels', '710 Wp panels', True)
  + row('<b>Option 1: common 70 kW system</b>', '112 panels = 70.0 kW', '99 panels = 70.3 kW')
  + row('Units a year (common meter)', 'about 1,01,500', 'about 1,01,900')
  + row('<b>Option 2: panels for each flat</b>', '1 panel per flat', '1 panel per flat')
  + row('kW per flat · units a year per flat', '0.63 kW · about 900', '0.71 kW · about 1,030')
  + row('Places left for a common meter', '33 panels (20.6 kW)', '18 panels (12.8 kW)')
  + row('Most the roof can take', '117 panels = 73.1 kW', '102 panels = 72.4 kW')
  + '</table>')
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
  <div style="font-size:26px;font-weight:800;color:#ffffff;margin-top:6px;line-height:1.25">Parklane Solitaire</div>
  <div style="font-size:14px;color:#c9d5f2;margin-top:4px">84 flats · Vishwamitri Road · Vadodara</div>
</div></td></tr>
<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:24px 30px 6px">
  <table width="100%" cellpadding="0" cellspacing="0"><tr>
    {tile('70 kW','Common solar system','#f4f7fd','#1a56db')}
    <td width="10"></td>
    {tile('1,01,500','Units a year','#f4f7fd','#1a56db')}
    <td width="10"></td>
    {tile('₹7 lakh','Estimated savings a year','#fff7ea','#e0571b')}
  </tr></table>
  <div style="font-size:12.5px;color:#5a6b85;text-align:center;margin:12px 0 0">Option 1: common 70 kW system for the society's common meter · Option 2: 1 panel for each of the 84 flats</div>
</td></tr>
<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:22px 30px 6px;font-size:15px;color:#1f2937;line-height:1.65">
  <p style="margin:0 0 14px">Dear Members of the Managing Committee,</p>
  <p style="margin:0 0 14px">Greetings from NRG Technologists! Thank you for considering <b>NRG Solar</b> for rooftop solar at Parklane Solitaire.</p>
  <p style="margin:0 0 14px">We have prepared a <b>preliminary design for the terrace of your 14-floor tower</b>, with 3D views of how it will look. As you asked, it has two options: <b>Option 1</b>, a common <b>70 kW</b> system to cut the society's common electricity bill (lifts, pumps, lighting), which now comes to ₹70,000 – ₹1 lakh a month; and <b>Option 2</b>, if the society prefers solar for each flat, <b>1 panel for every one of the 84 flats</b>.</p>
  <p style="margin:0 0 14px">The panels sit on raised GI structures 3 m above the terrace, so the terrace stays usable underneath. They are in frames of 2 or 3 rows with walkways for cleaning, and the staircase and lift cabins (15 ft) and the area they shade are kept free.</p>
  <p style="margin:0;font-size:12.5px;color:#6b7280">Estimated savings for Option 1 at about ₹7 per unit; we will refine this with the society's electricity bills.</p>
</td></tr>
<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:18px 30px 6px">
  <div style="font-size:12px;font-weight:700;letter-spacing:2px;color:#5a6b85;margin-bottom:10px">THE TWO OPTIONS · TWO PANEL SIZES</div>
  {TABLE}
  <div style="font-size:12.5px;color:#6b7280;line-height:1.6;margin-top:10px">Both panel sizes give about the same 70 kW; the 710 Wp panel needs fewer panels (99 instead of 112), so less structure. Every flat gets the same number of panels; the places left over can feed the common meter.</div>
</td></tr>
<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:22px 30px 8px">
  <img src="cid:att1" width="580" alt="Roof layout and 3D views — Parklane Solitaire" style="display:block;width:100%;max-width:580px;height:auto;border:0">
  <div style="font-size:12.5px;color:#6b7280;line-height:1.6;margin-top:12px">Panels face south at 10°, lowest edge 3 m above the terrace, on GI frames with one column under each row and every leg inside the parapet. The roof outline is taken from the building's floor plan; we will confirm all sizes on a site visit.</div>
</td></tr>
<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:22px 30px 8px">
  <table bgcolor="#0b1f4b" width="100%" cellpadding="0" cellspacing="0" style="background-color:#0b1f4b;border-radius:12px"><tr><td bgcolor="#0b1f4b" style="padding:0;background-color:#0b1f4b;border-radius:12px"><div style="background-color:#0b1f4b;border-radius:12px;padding:22px 24px">
    <div style="font-size:12px;font-weight:700;letter-spacing:2px;color:#f5a623">NEXT STEP</div>
    <div style="font-size:16px;font-weight:700;color:#ffffff;margin:6px 0 8px">Let us review the design with the committee</div>
    <div style="font-size:14px;color:#c9d5f2;line-height:1.6">We would like to meet the committee to go through both options, visit the terrace and note any changes you would like — areas to keep free, water tanks, access, or anything else. Once the design and the option are final, we will send you our detailed proposal.</div>
    <table cellpadding="0" cellspacing="0" style="margin-top:16px"><tr><td bgcolor="#f5a623" style="background-color:#f5a623;border-radius:8px">
      <a href="mailto:cyardi@nrgtechnologists.com?subject=Parklane%20Solitaire%20rooftop%20solar%20-%20design%20review" style="display:inline-block;padding:11px 22px;font-size:14px;font-weight:700;color:#0b1f4b;text-decoration:none;background-color:#f5a623;border-radius:8px">Book a design review →</a>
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
  <p style="margin:0 0 18px">Kindly let us know a convenient time to meet. We look forward to working with Parklane Solitaire.</p>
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
open('Parklane Solitaire - client email v1.0.html','w').write(H)
open('/tmp/claude-0/s/417969733841/scratchpad/preview.html','w').write(H.replace('cid:att0','file:///home/user/nrg-report-service/3d-design/parklane-solitaire/email/nrg-logo.png').replace('cid:att1','file:///home/user/nrg-report-service/3d-design/parklane-solitaire/email/Parklane%20Solitaire%20-%20drawings%20v1.0.jpg'))
print(len(H))
