# Second wave of trade pages plus two buying guides. No prices, no unverified product claims,
# no safety-rating claims. Voice matches the existing site (free design in 24 hours, no setup fees).
ORDER = 'Delivery usually takes 15 to 20 days after approval and deposit. See <a href="/guides/how-long-do-custom-uniforms-take">how long custom uniforms take</a>.'

def T(slug, title, desc, h1, intro, secs, faqs):
    return dict(slug=slug, root=True, title=title, desc=desc, h1=h1, intro=intro, sections=secs, faqs=faqs)

TRADES2 = [

T('cleaning-company-uniforms',
  'Custom Cleaning Company Uniforms and Shirts',
  'Custom cleaning company uniforms with your logo: polos, tees, long sleeves and hoodies for maid, janitorial and commercial cleaning crews. Free design in 24 hours.',
  'Custom cleaning company uniforms with <em>your logo</em>',
  'Cleaners are invited into homes and offices when nobody is watching, so trust is the whole product. A matching uniform with your company name is the quickest way to show customers who is at the door. Free design in 24 hours, no setup fees.',
  [('What cleaning companies order', '''<ul>
<li>Polos and tees for residential and office routes.</li>
<li>Lightweight long sleeves for crews who spend hours bending, wiping and carrying.</li>
<li>Hoodies for early-morning and evening commercial shifts in cold buildings.</li>
<li>Caps for outdoor work such as window and exterior cleaning.</li>
</ul>'''),
   ('Why uniforms matter more in cleaning', '<p>Customers hand over their keys, door codes and alarm codes. A person in a plain T-shirt is a stranger. A person in a shirt with your company name and phone number is a representative of a business they chose. Property managers also use uniforms to spot who is authorised to be in a building. See <a href="/guides/do-trade-businesses-need-matching-uniforms">do trade businesses need matching uniforms</a>.</p>'),
   ('Fabric and colour choices', '<p>Cleaning is physical work, so breathable fabric helps. Lightweight polyester dries quickly and does not hold sweat the way heavy cotton can. Mid-tone and darker colours hide the grey marks that come from wiping and carrying, while a bright accent keeps the brand easy to recognise. Read <a href="/guides/what-is-moisture-wicking-fabric">what moisture wicking fabric is</a> and <a href="/guides/polyester-vs-cotton-work-shirts">polyester vs cotton work shirts</a>.</p><p>Chemicals matter too. Do not expect any shirt to be chemical proof. Keep strong cleaners off the fabric and follow the care label, and ask us before ordering if your work involves heavy bleach.</p>'),
   ('What to print', '<p>A clear chest logo, the company name, and a phone number or website on the back so every parked van and every walk to the car is advertising. Add first names on the chest if you want customers to know who they are talking to. See <a href="/guides/what-to-put-on-the-back-of-a-work-shirt">what to put on the back of a work shirt</a>.</p>'),
   ('How to order', '<p><a href="#design">Send your logo</a> and your headcount. You get a free design in 24 hours. ' + ORDER + ' Not sure on sizes? Read <a href="/guides/work-uniform-sizing-for-a-trade-crew">work uniform sizing for a trade crew</a>.</p>')],
  [('Where can I get custom cleaning company uniforms?', 'CrewWear Custom makes polos, tees, long sleeves and hoodies with your logo and phone number for maid, janitorial and commercial cleaning companies. Send your logo for a free design.'),
   ('What should house cleaners wear to work?', 'Most companies use a matching polo or tee in a breathable fabric, comfortable pants and closed shoes, with the company logo clearly visible so customers recognise the crew.'),
   ('Should cleaning company uniforms be dark or light?', 'Darker or mid-tone colours hide marks better, while lighter colours look fresh. Many companies pick a mid-tone shirt with a bright logo.'),
   ('Can I put crew first names on cleaning uniforms?', 'Yes. First names can be printed on the chest or sleeve if you want customers to know who they are dealing with.')]),

T('towing-company-shirts',
  'Custom Towing Company Shirts and Uniforms',
  'Custom towing company shirts and hoodies with your logo and phone number. Long sleeves, tees and caps for tow operators and roadside crews. Free design in 24 hours.',
  'Custom towing company shirts with <em>your logo</em>',
  'Tow operators work at night, in heat and in all weather, and every stop is a chance for a stranded driver to remember your number. A matching shirt with a big phone number on the back does that job. Free design in 24 hours, no setup fees.',
  [('What towing companies order', '''<ul>
<li>Long sleeve shirts for sun, hot hoods and scrapes.</li>
<li>Hoodies for night shifts and winter call-outs.</li>
<li>Tees and polos for dispatch, yard and office staff.</li>
<li>Caps with the company name for outdoor work.</li>
</ul>'''),
   ('Make your phone number impossible to miss', '<p>A driver standing beside a broken-down car is looking at the operator, not a website. A large phone number across the back of the shirt, in a colour that contrasts with the fabric, is the most useful print for a towing company. Keep the front simple: the logo and company name. See <a href="/guides/what-to-put-on-the-back-of-a-work-shirt">what to put on the back of a work shirt</a>.</p>'),
   ('Roadside visibility', '<p>A branded shirt does not replace a safety vest. If your operators work on or near live traffic, check the visibility rules that apply to you in your state and employer policy, and wear a compliant vest over the shirt. We do not make ANSI or other safety-rating claims for our shirts. For vests, read <a href="/guides/safety-vest-classes-explained">safety vest classes explained</a>.</p>'),
   ('Fabric for long shifts', '<p>Lightweight moisture-wicking polyester suits long summer shifts, and a hoodie covers cold nights. Dark colours hide grease and dirt from the hook and chains, and a bright print keeps the number readable. See <a href="/guides/best-work-shirts-for-hot-weather">best work shirts for hot weather</a> and <a href="/guides/winter-work-gear-for-trade-crews">winter work gear for trade crews</a>.</p>'),
   ('How to order', '<p><a href="#design">Send your logo</a> and the number of operators. You get a free design in 24 hours. ' + ORDER + '</p>')],
  [('Where can I get custom towing company shirts?', 'CrewWear Custom makes long sleeves, tees, polos and hoodies with your logo and phone number for towing and roadside companies. Send your logo for a free design.'),
   ('What should a tow truck driver wear?', 'Durable pants, boots, a long sleeve or tee that handles heat and dirt, a hoodie for cold nights, and a compliant high-visibility vest where traffic is a risk. A branded shirt makes the driver easy to recognise.'),
   ('What should I print on a towing company shirt?', 'The logo and company name on the chest, and a large phone number and service area on the back.'),
   ('Are your shirts high-visibility safety garments?', 'No. They are branded work shirts. If you need high-visibility clothing, wear a compliant safety vest over them.')]),

T('electrician-uniforms',
  'Custom Electrician Uniforms and Work Shirts',
  'Custom electrician uniforms with your logo: polos, long sleeves, tees and hoodies for electrical contractors. Honest guidance on fabric. Free design in 24 hours.',
  'Custom electrician uniforms with <em>your logo</em>',
  'Customers let electricians into their panels, attics and crawl spaces, so a clean matching uniform signals a licensed, organised business. We make branded work shirts for your crew. Free design in 24 hours, no setup fees.',
  [('What electrical contractors order', '''<ul>
<li>Polos and tees for service calls, estimates and customer meetings.</li>
<li>Lightweight long sleeves for attics, crawl spaces and outdoor service work.</li>
<li>Hoodies for cold-weather jobs and early starts.</li>
<li>Caps for outdoor installs and generator or panel work.</li>
</ul>'''),
   ('An important note on fabric and arc flash', '<p>Our shirts are polyester branded work shirts, not flame-resistant (FR) or arc-rated clothing. Polyester can melt and stick to skin near heat or arcs. If your electricians face arc flash or flame hazards, your employer and safety rules decide what must be worn. Use proper arc-rated clothing for those tasks, and treat our shirts as branded daywear for service calls, estimates and general work where FR clothing is not required.</p><p>We would rather tell you this than sell you the wrong shirt. If you are unsure which category your crew is in, ask your safety manager first.</p>'),
   ('What to print', '<p>Company logo on the chest, a licence number if you want it shown, and your phone number and services on the back. A licence number on the sleeve or back reassures customers. Matching your van colours makes the crew and the vehicle look like one brand. Read <a href="/guides/how-to-design-a-work-uniform-for-your-business">how to design a work uniform for your business</a>.</p>'),
   ('Sizing a growing crew', '<p>Electricians range from apprentices to estimators, and sizes vary widely. Collect sizes early and order a few spares for new hires. See <a href="/guides/work-uniform-sizing-for-a-trade-crew">work uniform sizing for a trade crew</a>.</p>'),
   ('How to order', '<p><a href="#design">Send your logo</a> and headcount. You get a free design in 24 hours. ' + ORDER + '</p>')],
  [('Where can I get custom electrician uniforms?', 'CrewWear Custom makes branded polos, long sleeves, tees and hoodies with your logo, licence number and phone number for electrical contractors. Send your logo for a free design.'),
   ('Are your electrician shirts flame resistant?', 'No. They are polyester branded work shirts and are not FR or arc-rated. Use proper arc-rated clothing wherever your safety rules require it.'),
   ('What should electricians wear to customer homes?', 'A clean matching polo or long sleeve with the company name, work pants and clean boots. A branded uniform helps customers feel confident letting you in.'),
   ('Can I add my electrical licence number?', 'Yes, on the sleeve or back, if you want it shown.')]),

T('painting-company-shirts',
  'Custom Painting Company Shirts and Crew Uniforms',
  'Custom painting company shirts with your logo for house painters and commercial painting crews. Polos, tees and long sleeves. Free design in 24 hours.',
  'Custom painting company shirts with <em>your logo</em>',
  'A painting crew is at a customer\'s house for days, and the whole neighbourhood watches. A shirt with your name and phone number turns every job into advertising. Free design in 24 hours, no setup fees.',
  [('What painting companies order', '''<ul>
<li>Tees and light long sleeves for daily crew work.</li>
<li>A cleaner polo for the estimator and the crew lead.</li>
<li>Caps for exterior jobs.</li>
<li>Hoodies for cold-season interior and exterior work.</li>
</ul>'''),
   ('Two shirts, two jobs', '<p>Paint gets on every shirt, so many painters keep a messy set for the work and a clean shirt for estimates and walk-throughs. Order your branded shirts in two lots if you can: working shirts for the crew and polos for the people who meet customers. See <a href="/guides/what-do-painters-wear">what do painters wear</a>.</p>'),
   ('Colour and print choices', '<p>White and light colours are the classic painter look, but they show every splash. Many companies now choose a mid-tone shirt in their brand colour with a bold logo. A big back print with your phone number works well because neighbours see the crew from behind while they work on ladders. Read <a href="/guides/what-to-put-on-the-back-of-a-work-shirt">what to put on the back of a work shirt</a>.</p><p>No print or fabric is paint proof, so expect work shirts to get stained and plan to rotate them.</p>'),
   ('Fabric for ladder and scaffold days', '<p>Lightweight polyester long sleeves protect arms from splatter and sun, and dry quickly. See <a href="/long-sleeve-work-shirts">long sleeve work shirts with your logo</a> and <a href="/guides/best-work-shirts-for-hot-weather">best work shirts for hot weather</a>.</p>'),
   ('How to order', '<p><a href="#design">Send your logo</a> and crew size. You get a free design in 24 hours. ' + ORDER + '</p>')],
  [('Where can I get custom painting company shirts?', 'CrewWear Custom makes tees, polos, long sleeves and hoodies with your logo and phone number for house painters and commercial painting crews. Send your logo for a free design.'),
   ('What should painters wear to work?', 'Light, breathable shirts and comfortable work pants, with a clean branded shirt for estimates. Many crews wear their company shirt to advertise on the job.'),
   ('Will paint come out of a custom shirt?', 'Paint stains most fabrics, so plan to rotate shirts and keep a clean set for customer meetings.'),
   ('Can I order different shirts for crew and estimators?', 'Yes. Many companies order working tees or long sleeves for the crew and polos for estimators and managers.')]),

T('solar-installer-uniforms',
  'Custom Solar Installer Uniforms and Crew Shirts',
  'Custom solar installer uniforms with your logo: lightweight long sleeves, polos, tees and caps for roof crews. Free design in 24 hours, no setup fees.',
  'Custom solar installer uniforms with <em>your logo</em>',
  'Solar crews spend long days on hot roofs and in front of customers who are making a big purchase. A matching branded shirt keeps the crew cool and makes the company look established. Free design in 24 hours, no setup fees.',
  [('What solar companies order', '''<ul>
<li>Lightweight long sleeves for sun and heat on the roof.</li>
<li>Polos for site surveys, sales visits and customer handovers.</li>
<li>Caps for outdoor work.</li>
<li>Hoodies for cool mornings and winter installs.</li>
</ul>'''),
   ('Heat and sun on a roof', '<p>Roof temperatures are far hotter than the air, so breathable fabric matters. Lightweight moisture-wicking polyester long sleeves cover the arms from the sun and dry quickly. Light and mid-tone colours reflect more heat than black. See <a href="/guides/best-work-shirts-for-hot-weather">best work shirts for hot weather</a> and <a href="/guides/why-construction-and-trade-crews-wear-long-sleeves">why construction crews wear long sleeves</a>.</p><p>Our shirts are not a substitute for fall protection or required safety gear. Follow your employer\'s safety rules on every roof.</p>'),
   ('Sales and install, one brand', '<p>The person doing a site survey and the person bolting rails to a roof both represent the company. Matching uniforms with a clean logo make the two feel like one team, and they photograph well for before and after posts on social media. A QR code or website on the back can also send curious neighbours to your quote page.</p>'),
   ('What to print', '<p>Logo and company name on the chest, a phone number or website on the back, and brand colours that match your trucks and yard signs. See <a href="/guides/how-to-design-a-work-uniform-for-your-business">how to design a work uniform for your business</a>.</p>'),
   ('How to order', '<p><a href="#design">Send your logo</a> and headcount. You get a free design in 24 hours. ' + ORDER + '</p>')],
  [('Where can I get custom solar installer uniforms?', 'CrewWear Custom makes long sleeves, polos, tees, caps and hoodies with your logo for solar installation companies. Send your logo for a free design.'),
   ('What should solar installers wear on a roof?', 'Lightweight long sleeves in a breathable fabric, light or mid-tone colours, a cap, and the safety gear your employer requires. A branded shirt makes the crew easy to recognise.'),
   ('Can I put a website or QR code on the shirt?', 'Yes. A website or QR code on the back is a common way to send neighbours to your quote page.'),
   ('Are the shirts fall protection or safety equipment?', 'No. They are branded work shirts. Always follow your employer\'s safety rules and use required protective equipment.')]),

T('auto-detailing-shirts',
  'Custom Auto Detailing Shirts and Shop Uniforms',
  'Custom auto detailing shirts and hoodies with your logo for detailers, car wash and ceramic coating shops. Free design in 24 hours, no setup fees.',
  'Custom auto detailing shirts with <em>your logo</em>',
  'A detailing shop sells trust and finish. Customers hand over a car they love, so a clean, matching, well-designed uniform helps them believe you will treat it well. Free design in 24 hours, no setup fees.',
  [('What detailing shops order', '''<ul>
<li>Tees and polos for the shop floor and customer handovers.</li>
<li>Long sleeves for outdoor mobile detailing in the sun.</li>
<li>Hoodies for cold bays and winter work.</li>
<li>Caps for outdoor mobile work.</li>
</ul>'''),
   ('Make the uniform part of the brand', '<p>Detailing is a visual business, and customers see photos of your work online. A black, grey or deep-colour uniform with a sharp logo photographs well beside a finished car, and the shirt appears in every video you post. Match your shop colours so the building, vans and crew all look like the same brand. Read <a href="/guides/how-to-design-a-work-uniform-for-your-business">how to design a work uniform for your business</a>.</p>'),
   ('Fabric for wet, hot work', '<p>Water, soap and sun are part of the job. Lightweight polyester dries quickly after splashes and handles repeated washing, and mid-tone colours hide watermarks. Avoid very heavy cotton for hot bays. See <a href="/guides/polyester-vs-cotton-work-shirts">polyester vs cotton work shirts</a>. No shirt is chemical proof, so keep strong products off the fabric and follow the care label.</p>'),
   ('Mobile detailers', '<p>If you work from a van at customers\' homes, a long sleeve with your phone number across the back advertises the business every time you kneel at a wheel. See <a href="/guides/what-to-put-on-the-back-of-a-work-shirt">what to put on the back of a work shirt</a>.</p>'),
   ('How to order', '<p><a href="#design">Send your logo</a> and headcount. You get a free design in 24 hours. ' + ORDER + '</p>')],
  [('Where can I get custom auto detailing shirts?', 'CrewWear Custom makes tees, polos, long sleeves and hoodies with your logo and phone number for auto detailing and car wash businesses. Send your logo for a free design.'),
   ('What should auto detailers wear?', 'A breathable shirt that dries quickly, durable pants and shoes with good grip, with your company logo visible so customers recognise the team.'),
   ('What colours work best for a detailing uniform?', 'Dark and mid-tone colours hide watermarks and look sharp in photos. Add a bright logo colour so the brand stands out.'),
   ('Can I get a hoodie for cold bays?', 'Yes. Hoodies with your logo are a common add-on to a summer shirt order.')]),

T('moving-company-shirts',
  'Custom Moving Company Shirts and Crew Uniforms',
  'Custom moving company shirts with your logo for movers and junk removal crews. Breathable tees, long sleeves and hoodies. Free design in 24 hours.',
  'Custom moving company shirts with <em>your logo</em>',
  'Customers let a moving crew carry everything they own out of the house. Matching shirts with your company name help them trust the crew before the first box moves. Free design in 24 hours, no setup fees.',
  [('What moving and junk removal companies order', '''<ul>
<li>Breathable tees for hard, hot days of lifting.</li>
<li>Long sleeves for outdoor loading and sun.</li>
<li>Hoodies for early and cold-season moves.</li>
<li>Caps, and polos for dispatchers and estimators.</li>
</ul>'''),
   ('Trust on the doorstep', '<p>Most people feel nervous handing their belongings to strangers. A crew arriving in matching uniforms looks like a real, accountable company. Customers also find it easier to tell the crew from neighbours or helpers. See <a href="/guides/do-trade-businesses-need-matching-uniforms">do trade businesses need matching uniforms</a>.</p>'),
   ('Fabric for heavy lifting', '<p>Moving is some of the sweatiest work there is. Lightweight moisture-wicking polyester moves sweat away from the skin and dries faster than heavy cotton, and a relaxed fit leaves room to bend and lift. See <a href="/guides/what-is-moisture-wicking-fabric">what moisture wicking fabric is</a>.</p>'),
   ('Hired helpers and seasonal crews', '<p>Many movers hire seasonal labour. Order a few extra shirts in common sizes so a new person starts the day in uniform, and keep a record of sizes. Read <a href="/guides/work-uniform-sizing-for-a-trade-crew">work uniform sizing for a trade crew</a>.</p>'),
   ('How to order', '<p><a href="#design">Send your logo</a> and crew size. You get a free design in 24 hours. ' + ORDER + '</p>')],
  [('Where can I get custom moving company shirts?', 'CrewWear Custom makes tees, long sleeves, polos and hoodies with your logo and phone number for moving and junk removal companies. Send your logo for a free design.'),
   ('What should movers wear?', 'Breathable shirts that wick sweat, flexible work pants and sturdy shoes with good grip. A branded shirt helps customers recognise the crew.'),
   ('Can I order extra shirts for seasonal workers?', 'Yes. Many companies order spare shirts in common sizes so new helpers can start in uniform.'),
   ('What should I print on moving company shirts?', 'The logo and company name on the chest, and your phone number and service area on the back.')]),

T('tree-service-shirts',
  'Custom Tree Service Shirts and Crew Uniforms',
  'Custom tree service shirts with your logo: long sleeves, tees and hoodies for tree trimming and arborist crews. Free design in 24 hours, no setup fees.',
  'Custom tree service shirts with <em>your logo</em>',
  'Tree crews work outdoors in the sun, heat and cold, and the truck and chipper in the driveway are a billboard. A matching shirt with your name and phone number completes that picture. Free design in 24 hours, no setup fees.',
  [('What tree service companies order', '''<ul>
<li>Lightweight long sleeves for sun and branches.</li>
<li>Tees for hot days and ground crews.</li>
<li>Hoodies for winter storm and cleanup work.</li>
<li>Caps and polos for estimators and sales staff.</li>
</ul>'''),
   ('Protective gear is separate', '<p>A branded shirt is not protective equipment. Chainsaw work needs the correct helmet, eye and ear protection, chaps and boots, chosen by your safety rules. Our shirts are branded workwear for the layers you wear under or alongside required gear.</p>'),
   ('Fabric for hot, dirty work', '<p>Lightweight polyester long sleeves cover arms from sun and scrapes and dry quickly after sweat or rain. Mid-tone and darker colours hide sap and dirt, and a bright logo keeps the brand visible on the ground. See <a href="/guides/why-construction-and-trade-crews-wear-long-sleeves">why trade crews wear long sleeves</a> and <a href="/guides/best-work-shirts-for-hot-weather">best work shirts for hot weather</a>.</p>'),
   ('What to print', '<p>Logo and company name on the chest, and your phone number, services and service area on the back. Neighbours watch tree jobs closely, and a clear phone number on the back is the thing they remember. See <a href="/guides/what-to-put-on-the-back-of-a-work-shirt">what to put on the back of a work shirt</a>.</p>'),
   ('How to order', '<p><a href="#design">Send your logo</a> and crew size. You get a free design in 24 hours. ' + ORDER + '</p>')],
  [('Where can I get custom tree service shirts?', 'CrewWear Custom makes long sleeves, tees, polos and hoodies with your logo and phone number for tree trimming and arborist companies. Send your logo for a free design.'),
   ('What should tree trimmers wear?', 'Lightweight long sleeves, durable pants, boots and the protective gear your safety rules require. A branded shirt helps customers recognise your crew.'),
   ('Are your shirts chainsaw protective?', 'No. They are branded work shirts. Use the protective gear your safety rules require.'),
   ('Can I order hoodies for winter cleanup work?', 'Yes. Hoodies with your logo are a common add-on to a summer shirt order.')]),

T('pool-service-shirts',
  'Custom Pool Service Shirts and Technician Uniforms',
  'Custom pool service shirts with your logo: lightweight long sleeves, tees, polos and caps for pool cleaning and maintenance technicians. Free design in 24 hours.',
  'Custom pool service shirts with <em>your logo</em>',
  'Pool technicians visit the same homes every week, so customers see the uniform again and again. A clean branded shirt makes the route feel professional and the company easy to recommend. Free design in 24 hours, no setup fees.',
  [('What pool service companies order', '''<ul>
<li>Lightweight long sleeves for hours in the sun beside the water.</li>
<li>Tees and polos for daily routes and customer visits.</li>
<li>Caps for sun protection.</li>
<li>Hoodies for cool early starts.</li>
</ul>'''),
   ('Sun, water and sweat', '<p>Pool techs spend the day in direct sun with reflected glare. Long sleeves in lightweight moisture-wicking polyester cover the arms and dry quickly after splashes. Light and mid-tone colours stay cooler than black. See <a href="/guides/what-is-moisture-wicking-fabric">what moisture wicking fabric is</a>. No shirt is chemical proof, so rinse after chemical splashes and follow the care label.</p>'),
   ('Weekly route, weekly advertising', '<p>A weekly visit means neighbours see your technician every week. A phone number on the back and a clear company name on the chest turn each stop into a quiet reminder, and a matching cap and truck make the route look established. See <a href="/guides/what-to-put-on-the-back-of-a-work-shirt">what to put on the back of a work shirt</a>.</p>'),
   ('Scaling with new hires', '<p>Pool companies often add routes in spring. Order a few extra shirts so new technicians start in uniform from their first route. Read <a href="/guides/how-to-uniform-a-trade-crew">how to uniform a trade crew</a>.</p>'),
   ('How to order', '<p><a href="#design">Send your logo</a> and technician count. You get a free design in 24 hours. ' + ORDER + '</p>')],
  [('Where can I get custom pool service shirts?', 'CrewWear Custom makes long sleeves, tees, polos and caps with your logo and phone number for pool cleaning and maintenance companies. Send your logo for a free design.'),
   ('What should pool technicians wear?', 'Lightweight long sleeves or tees in breathable fabric, a cap, sun protection and shoes with good grip. A branded shirt helps customers recognise the technician.'),
   ('Do light colours stay cooler?', 'Yes. Light and mid-tone shirts reflect more heat than black, which helps on long days in the sun.'),
   ('Can I add my company website to the shirt?', 'Yes. A website or phone number on the back is a common way to bring in neighbours as customers.')]),
]

# Two buying guides (guide pages, not root).
def G2(slug, title, desc, h1, intro, secs, faqs):
    return dict(slug=slug, title=title, desc=desc, h1=h1, intro=intro, sections=secs, faqs=faqs)

BUYING = [

G2('sublimation-vs-embroidery-for-work-uniforms',
   'Sublimation vs Embroidery for Work Uniforms',
   'Sublimation vs embroidery for work uniforms: look, durability, weight, colours and which suits your trade. A plain comparison for business owners.',
   'Sublimation vs embroidery for <em>work uniforms</em>',
   'Both can put your logo on a work shirt, but they look, feel and wear differently. Here is a plain comparison so you can pick the right one for your crew.',
   [('The short answer', '<p>Sublimation suits full-colour, full-coverage designs on polyester, such as a coloured shirt with a large back print. Embroidery suits small, classic logos on polos, jackets and caps and gives a stitched, textured look. Many companies use both: embroidery for the polo the estimator wears, sublimation for the crew\'s long sleeves.</p>'),
    ('How sublimation works', '<p>Dye is turned into gas with heat and bonds into polyester fibres, so the design becomes part of the fabric. It does not crack or peel, covers edge to edge, and handles gradients and many colours. It needs polyester, and it works best on white or light fabric. See <a href="/guides/dye-sublimation-shirts-explained">dye sublimation shirts explained</a>.</p>'),
    ('How embroidery works', '<p>A machine stitches your logo into the garment with thread. The result is raised and textured, with a premium look on polos, jackets and caps. It works on many fabrics, including cotton blends and heavier garments, but detail is limited by stitch size, large designs get heavy, and a big stitched design can feel stiff in hot weather.</p>'),
    ('Side by side in plain words', '''<ul>
<li><b>Look:</b> sublimation is flat, vibrant and edge to edge. Embroidery is raised and textured.</li>
<li><b>Best for:</b> sublimation suits big designs, many colours and photos. Embroidery suits small logos and names.</li>
<li><b>Feel:</b> a sublimated print adds no layer on the surface. Heavy embroidery adds weight and stiffness.</li>
<li><b>Fabric:</b> sublimation needs polyester. Embroidery works on many fabrics.</li>
<li><b>Hot weather:</b> lightweight polyester with a sublimated design stays cooler than heavily stitched fabric.</li>
</ul>'''),
    ('Which should your trade choose', '<p>Roofing, landscaping, pressure washing and other outdoor trades often favour sublimated long sleeves because the design runs across the back and sleeves and the fabric stays light. Estimators, managers and customer-facing staff often prefer a small embroidered logo on a polo or jacket. If you are comparing methods for a mixed crew, also read <a href="/guides/sublimation-vs-screen-print">sublimation vs screen print</a>.</p><p>CrewWear Custom is built around full-print sublimated polyester. If you want embroidery for a specific item, ask us and we will confirm what is possible before you order.</p>'+'<p><a href="#design">Send your logo</a> for a free design in 24 hours.</p>')],
   [('Is sublimation better than embroidery?', 'Neither is better in every case. Sublimation is better for large, colourful designs on polyester. Embroidery is better for small logos on polos, jackets and caps.'),
    ('Does sublimation fade like screen print?', 'Sublimation is part of the fabric, so it does not crack or peel like a surface print, though any print can fade with harsh washing. Follow the care label.'),
    ('Can you embroider a sublimated shirt?', 'Some companies add a small embroidered logo to a polyester garment, but results depend on the fabric. Ask before ordering.'),
    ('Which is cheaper, sublimation or embroidery?', 'It depends on the design size, quantity and garment. Ask for a quote on the specific design you want rather than comparing in general.')]),

G2('custom-hoodies-for-work-crews',
   'Custom Hoodies for Work Crews',
   'How to order custom hoodies for a work crew: fabric, fit, hood and pocket choices, logo placement, sizing and when to order before cold season.',
   'Custom hoodies for <em>work crews</em>',
   'A branded hoodie is the cold-season version of your shirt. Crews wear it all day, customers see it all winter, and it carries your logo longer than almost any other item.',
   [('Why crews order hoodies', '<p>Cold mornings, night shifts, storm cleanup and winter jobs all call for a layer. A matching hoodie keeps the crew warm and the brand visible. Many companies order hoodies together with summer shirts so the whole crew looks matched all year. See <a href="/guides/winter-work-gear-for-trade-crews">winter work gear for trade crews</a>.</p>'),
    ('What to decide before ordering', '''<ul>
<li><b>Fit:</b> relaxed enough to layer over a shirt, not so baggy it catches on ladders or equipment.</li>
<li><b>Style:</b> ask us which hoodie styles and details are available before you order, so the quote matches what you expect.</li>
<li><b>Colour:</b> darker colours hide dirt, and a bright logo keeps the brand readable.</li>
<li><b>Print placement:</b> logo on the chest or sleeve, and phone number or services on the back.</li>
</ul>'''),
    ('Where to put the logo', '<p>Most crews put a clear logo on the chest and a bigger design or phone number on the back. Hoods and sleeves can carry the company name or a short line, which is useful when the crew is seen from the side. See <a href="/guides/what-to-put-on-the-back-of-a-work-shirt">what to put on the back of a work shirt</a>.</p>'),
    ('Sizing a crew', '<p>Hoodies run differently from shirts, and layering changes the fit. Collect sizes from each person, ask whether they wear the hoodie over a work shirt, and order a few spares in common sizes for new hires. Read <a href="/guides/work-uniform-sizing-for-a-trade-crew">work uniform sizing for a trade crew</a>.</p>'),
    ('When to order', '<p>Order before the cold season starts, because delivery usually takes 15 to 20 days after approval and deposit. Read <a href="/guides/how-long-do-custom-uniforms-take">how long custom uniforms take</a>. <a href="#design">Send your logo</a> for a free design in 24 hours.</p>')],
   [('Where can I get custom hoodies for my crew?', 'CrewWear Custom makes custom hoodies with your logo for trade and service crews. Send your logo for a free design.'),
    ('What should I check before ordering hoodies?', 'Ask which styles are available, how the fit works over a work shirt, and the print placement for the logo and phone number.'),
    ('How many hoodies should I order for a crew?', 'Order one per person plus a few spares in common sizes for new hires.'),
    ('Can I put my phone number on a hoodie?', 'Yes. The back is the usual place for a phone number and services.')]),
]

INDUSTRIES = [dict(slug='industries', root=True,
 title='Custom Work Uniforms by Industry',
 desc='Custom work uniforms and shirts for HVAC, plumbing, roofing, landscaping, cleaning, towing, electrical, painting, solar and more. Free design in 24 hours.',
 h1='Custom work uniforms for <em>every trade</em>',
 intro='Pick your trade to see what crews like yours order, what to print and how to get a free design in 24 hours. No setup fees.',
 sections=[
 ('Home services and trades', '''<ul>
<li><a href="/hvac">HVAC uniforms</a></li>
<li><a href="/plumbing">Plumbing uniforms</a></li>
<li><a href="/roofing">Roofing shirts</a></li>
<li><a href="/electrician-uniforms">Electrician uniforms</a></li>
<li><a href="/painting-company-shirts">Painting company shirts</a></li>
<li><a href="/solar-installer-uniforms">Solar installer uniforms</a></li>
<li><a href="/construction-crew-shirts">Construction crew shirts</a></li>
</ul>'''),
 ('Outdoor and property services', '''<ul>
<li><a href="/landscaping">Landscaping and lawn care shirts</a></li>
<li><a href="/tree-service-shirts">Tree service shirts</a></li>
<li><a href="/pressure-washing">Pressure washing shirts</a></li>
<li><a href="/pool-service-shirts">Pool service shirts</a></li>
<li><a href="/pest-control-uniforms">Pest control uniforms</a></li>
</ul>'''),
 ('Cleaning, moving and vehicle services', '''<ul>
<li><a href="/cleaning-company-uniforms">Cleaning company uniforms</a></li>
<li><a href="/moving-company-shirts">Moving company shirts</a></li>
<li><a href="/towing-company-shirts">Towing company shirts</a></li>
<li><a href="/auto-detailing-shirts">Auto detailing shirts</a></li>
<li><a href="/mechanic-shirts">Mechanic shirts</a></li>
</ul>'''),
 ('Products and guides', '''<ul>
<li><a href="/long-sleeve-work-shirts">Long sleeve work shirts</a></li>
<li><a href="/custom-safety-vests">Custom safety vests</a></li>
<li><a href="/guides/custom-hoodies-for-work-crews">Custom hoodies for work crews</a></li>
<li><a href="/guides/sublimation-vs-embroidery-for-work-uniforms">Sublimation vs embroidery</a></li>
<li><a href="/guides/how-to-uniform-a-trade-crew">How to uniform a trade crew</a></li>
<li><a href="/uniform-planner">Crew uniform planner</a></li>
<li><a href="/areas">Areas we serve</a></li>
</ul>'''+'<p><a href="#design">Send your logo</a> for a free design in 24 hours.</p>')],
 faqs=[('What industries do you make work uniforms for?','HVAC, plumbing, roofing, electrical, painting, solar, landscaping, tree service, cleaning, moving, towing, pest control, auto detailing and more. If your trade is not listed, send your logo and we will help.'),
 ('Is there a setup fee?','No. The design is free with no obligation and there are no setup fees.')])]

PLANNER_HTML = '''<style>
.planner{display:grid;gap:14px;margin:8px 0 18px}
.planner label{display:block;font-weight:600;font-size:14px}
.planner select,.planner input[type=number]{display:block;width:100%;margin-top:6px;padding:11px 12px;border:1px solid #cfd6df;border-radius:10px;font:inherit;background:#fff;color:#111}
.planner .two{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media(max-width:560px){.planner .two{grid-template-columns:1fr}}
#plan-out{border:1px solid #cfd6df;border-radius:14px;padding:18px;margin:14px 0;background:#fff;color:#111}
#plan-out h3{margin:0 0 8px}
#plan-out ul{margin:8px 0 12px 18px}
</style>
<div class="planner" id="planner">
<div class="two">
<label>Your trade<select id="pl-trade"><option>HVAC</option><option>Plumbing</option><option>Roofing</option><option>Electrical</option><option>Painting</option><option>Solar</option><option>Landscaping</option><option>Tree service</option><option>Pressure washing</option><option>Pool service</option><option>Cleaning</option><option>Moving</option><option>Towing</option><option>Auto detailing</option><option>Pest control</option><option>Construction</option><option>Other</option></select></label>
<label>People on the crew<input id="pl-count" type="number" min="1" max="500" value="6"></label>
</div>
<div class="two">
<label>Your climate<select id="pl-climate"><option value="hot">Mostly hot</option><option value="mixed" selected>Hot summers, cold winters</option><option value="cold">Mostly cold</option><option value="mild">Mild all year</option></select></label>
<label>People who meet customers (estimators, managers)<input id="pl-leads" type="number" min="0" max="200" value="1"></label>
</div>
<button class="btn btn-p" type="button" id="pl-go">Build my crew plan</button>
</div>
<div id="plan-out" hidden aria-live="polite"></div>
<p style="font-size:14px;opacity:.8">This is a planning guide, not a quote. We confirm products, fit and details with your free design.</p>
<script src="/planner.js" defer></script>'''

PLANNER = [dict(slug='uniform-planner', root=True,
 title='Crew Uniform Planner: What Should My Crew Order?',
 desc='Free crew uniform planner: enter your trade, crew size and climate to get a suggested starter order of shirts, hoodies and caps, then request a free design.',
 h1='Crew <em>uniform planner</em>',
 intro='Not sure what to order for your crew? Enter your trade, headcount and climate and get a suggested starter kit with quantities, then ask for a free design based on it.',
 sections=[
 ('Build your plan', PLANNER_HTML),
 ('How the plan is worked out', '<p>We suggest one set per person, a few spares in common sizes for new hires, long sleeves where sun and heat are a factor, hoodies where winters are cold, and a cleaner polo for people who meet customers. It is a starting point you can change. Read <a href="/guides/how-to-uniform-a-trade-crew">how to uniform a trade crew</a> and <a href="/guides/work-uniform-sizing-for-a-trade-crew">work uniform sizing</a> for the details.</p>'),
 ('Next step', '<p>When your plan looks right, use the button under it. Your plan is added to the free design request so we can design around it. Delivery usually takes 15 to 20 days after approval and deposit.</p>')],
 faqs=[('Is the crew uniform planner a quote?','No. It is a planning guide. We confirm products, sizes and details with your free design.'),
 ('How many spares should I order?','A common rule is about one in seven people, at least one, in the most common sizes so new hires can start in uniform.')])]
