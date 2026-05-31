import csv
import os

def create_large_datasets():
    os.makedirs('datasets', exist_ok=True)
    
    # Real news samples (25 samples)
    true_news = [
        # Science & Tech
        {
            "title": "NASA Mars Rover Discovers Ancient Organic Compounds on Red Planet",
            "text": "WASHINGTON — NASA's Perseverance rover has discovered diverse organic molecules in the Jezero Crater, providing fresh clues about the habitability of ancient Mars. Using a sophisticated instrument called SHERLOC, scientists detected carbon-based molecules in rock samples, suggesting that biological building blocks could have existed billions of years ago when Mars was covered with liquid water. NASA officials emphasized that while these findings are not a direct proof of past alien life, they represent a major milestone in astrobiology. The rover will continue its core drill operations and store samples for a future return mission planned in partnership with the European Space Agency.",
            "subject": "science",
            "date": "May 15, 2026"
        },
        {
            "title": "Global Leaders Convene in Geneva to Address Climate Accords",
            "text": "GENEVA — Representatives from over 190 nations gathered in Geneva today for the United Nations Climate Action Summit. The primary agenda of the bilateral talks is to accelerate emission reductions and establish a standardized framework for carbon trading. European Union delegates announced a revised plan to cut emissions by 60% by 2030, compared to 1990 levels. Negotiators expressed cautious optimism that a binding agreement would be signed by the end of the week, despite ongoing disputes regarding financial compensation for developing countries affected by extreme weather events.",
            "subject": "politicsNews",
            "date": "May 20, 2026"
        },
        {
            "title": "Federal Reserve Holds Interest Rates Steady Citing Economic Stability",
            "text": "WASHINGTON — The Federal Reserve announced today that it will maintain its benchmark interest rate at its current range, pointing to steady economic growth and moderating inflation. In a press conference, the Fed Chairman stated that the economy has shown resilience, with robust employment numbers and consumer spending remaining solid. However, the committee emphasized that they remain highly attentive to inflation risks and will adjust monetary policy if economic indicators shift. Market analysts reacted positively to the decision, with major stock indices showing modest gains following the announcement.",
            "subject": "politicsNews",
            "date": "May 18, 2026"
        },
        {
            "title": "Tech Giant Announces Breakthrough in Quantum Computing Efficiency",
            "text": "SILICON VALLEY — A leading tech corporation has unveiled a new 1000-qubit quantum processor that operates with significantly reduced error rates, marking a major leap forward in quantum supremacy. Researchers claim the new architecture utilizes a novel error-correction method that maintains qubit coherence for three times longer than previous models. This development is expected to accelerate advancements in cryptography, molecular modeling, and complex optimization algorithms. Commercial availability for research institutions is scheduled for late next year.",
            "subject": "technology",
            "date": "May 22, 2026"
        },
        {
            "title": "WHO Announces New Initiative to Eradicate Tropical Diseases",
            "text": "GENEVA — The World Health Organization (WHO) has launched an ambitious global campaign aimed at eradicating three major neglected tropical diseases by 2032. Backed by a $1.2 billion coalition of philanthropic organizations and government grants, the initiative will distribute advanced preventative vaccines and therapeutics to highly endemic regions in Sub-Saharan Africa and Southeast Asia. The WHO Director-General stated that public health coordination, combined with modern community-based health networks, represents the most effective path toward eliminating these ancient scourges.",
            "subject": "worldnews",
            "date": "May 25, 2026"
        },
        {
            "title": "State Elections Conclude Peacefully with High Voter Turnout",
            "text": "CHICAGO — State election officials confirmed that the local legislative elections concluded yesterday with a record-high voter turnout of 72%. Both major political parties had heavily campaigned on local infrastructure, healthcare, and education funding. According to certified reports from the board of elections, voting machines operated smoothly with no major technical discrepancies recorded. Independent election observers praised the county administration for their comprehensive security measures and efficient polling station management, which minimized waiting times to under fifteen minutes.",
            "subject": "politicsNews",
            "date": "May 24, 2026"
        },
        {
            "title": "Renewable Energy Surpasses Coal in Power Generation for First Time",
            "text": "LONDON — A new report by the International Energy Agency indicates that electricity generated from renewable sources, including wind, solar, and hydro power, has officially surpassed coal-fired electricity generation on a global scale. Rapid technological advancements and falling costs of solar panels have driven an unprecedented expansion of clean energy grids. The report highlights that governments are accelerating transition timelines to achieve carbon neutrality, although challenges remain in energy storage capacity and grid modernization.",
            "subject": "worldnews",
            "date": "May 28, 2026"
        },
        {
            "title": "New Archaeological Excavation Reveals Lost Ancient Roman City",
            "text": "ROME — Archaeologists in southern Italy have unearthed the remains of a previously unknown Roman city dating back to the 2nd century BCE. The excavation has revealed a well-preserved forum, thermal baths, and a beautifully decorated amphitheater. Researchers believe the site was a major trading hub before being abandoned due to an earthquake in the 4th century CE. The local ministry of culture has announced funding to protect the site and eventually open it as a public archaeological park.",
            "subject": "worldnews",
            "date": "May 29, 2026"
        },
        {
            "title": "E-Commerce Growth Drives High Demand for Warehouse Automation",
            "text": "NEW YORK — The continuous boom in online shopping has led to a massive surge in the construction of smart fulfillment centers. Industry reports reveal that logistics companies are investing heavily in automated guided vehicles (AGVs) and robotic sorting systems to handle the increased volume of packages. Industry experts say that automation has become a necessity to counter labor shortages and meet consumer expectations for same-day delivery, changing the landscape of warehouse operations.",
            "subject": "technology",
            "date": "May 27, 2026"
        },
        {
            "title": "Bilateral Trade Agreement Signed Between Canada and Japan",
            "text": "TOKYO — The governments of Canada and Japan have signed a comprehensive bilateral trade agreement aimed at reducing tariffs on agricultural goods and expanding digital trade. Leaders of both nations stated that this agreement reinforces economic ties and strengthens supply chain security in the Asia-Pacific region. The agreement is projected to boost bilateral trade by 15% over the next five years, benefiting manufacturers, farmers, and tech sectors in both countries.",
            "subject": "politicsNews",
            "date": "May 26, 2026"
        },
        # Additional 15 samples of Real news to expand vocabulary
        {
            "title": "Supreme Court Rules on landmark Environmental Protection Case",
            "text": "WASHINGTON — The Supreme Court issued a 6-3 decision today confirming the federal authority to regulate industrial emissions under the Clean Air Act. The ruling establishes a major legal precedent for environmental protection guidelines. The majority opinion stated that federal regulatory agencies maintain the mandate to implement standards protecting public health from air pollution. Legal scholars noted that the decision represents a major victory for environmental advocates, while industrial coalitions warned of potential compliance costs for energy manufacturing sectors.",
            "subject": "politicsNews",
            "date": "May 12, 2026"
        },
        {
            "title": "European Central Bank Announces Anti-Inflation Strategy",
            "text": "FRANKFURT — The European Central Bank has released a comprehensive policy framework targeting inflationary pressures across the eurozone. Bank officials stated that they will implement a gradual reduction in bond purchases and target a return to the 2% medium-term inflation baseline. Economists commented that the measured approach is designed to stabilize price indexes without disrupting industrial recovery or increasing unemployment statistics in member nations.",
            "subject": "worldnews",
            "date": "May 10, 2026"
        },
        {
            "title": "Astronomers Detect Giant Water Vapor Cloud in Distant Star System",
            "text": "PARIS — Using an advanced space telescope, international astronomers have detected an immense reservoir of water vapor surrounding a young star located 370 light-years away in the constellation Taurus. The observation offers crucial insights into how water is distributed during the formation of terrestrial planets. The lead astronomer reported that the findings demonstrate that water is abundant in planet-forming discs, increasing the likelihood that habitable environments exist elsewhere in our galaxy.",
            "subject": "science",
            "date": "May 14, 2026"
        },
        {
            "title": "United Nations Launches Global Digital Literacy Initiative",
            "text": "NEW YORK — The United Nations Development Programme (UNDP) has announced a new initiative aimed at expanding digital literacy and internet connectivity in rural communities across developing countries. Backed by private sector partnerships and humanitarian grants, the project will construct solar-powered community tech labs and provide certified digital skills training. The initiative aims to empower over five million young professionals by 2028, bridging the global digital divide.",
            "subject": "worldnews",
            "date": "May 11, 2026"
        },
        {
            "title": "Automobile Manufacturer Unveils High-Efficiency Solid-State Battery",
            "text": "TOKYO — A prominent Japanese automotive manufacturer has revealed a working prototype of a solid-state battery for electric vehicles, claiming a range of 800 kilometers on a single charge. The company reported that the solid-state architecture significantly reduces charge times to under ten minutes while offering superior thermal stability compared to conventional lithium-ion batteries. Commercial production lines are scheduled to begin operations by late 2027.",
            "subject": "technology",
            "date": "May 16, 2026"
        },
        {
            "title": "Bilateral Summit Focuses on Cybersecurity and Infrastructure Defense",
            "text": "LONDON — British and French intelligence officials concluded a bilateral summit today dedicated to reinforcing national critical infrastructure against sophisticated cybersecurity threats. The joint communique details plans for real-time threat intelligence sharing, coordinated defense strategies for energy grids, and combined training exercises for emergency response teams. Both governments emphasized the necessity of strong regulatory guidelines for digital cloud networks.",
            "subject": "politicsNews",
            "date": "May 08, 2026"
        },
        {
            "title": "International Medical Trial Confirms Efficacy of New Malaria Vaccine",
            "text": "LONDON — Results from a large-scale clinical trial published in The Lancet confirm that a newly developed malaria vaccine achieves 77% efficacy in children. The multi-center trial, conducted across four African nations, demonstrated high safety profiles and sustained immune responses over a 12-month period. Researchers stated that this vaccine represents a major breakthrough in public health efforts to eradicate malaria, which claims hundreds of thousands of young lives annually.",
            "subject": "science",
            "date": "May 09, 2026"
        },
        {
            "title": "Agricultural Breakthrough Increases Rice Crop Yields in Arid Regions",
            "text": "NEW DELHI — Agricultural scientists in India have developed a genetically resilient variety of rice that requires 40% less water while yielding 15% more grain per hectare. The drought-resistant crop has undergone extensive field trials in arid districts, demonstrating high tolerance to salt water and fluctuating temperatures. The Ministry of Agriculture announced plans to distribute seed kits to thousands of smallholder farmers ahead of the monsoon season.",
            "subject": "science",
            "date": "May 07, 2026"
        },
        {
            "title": "Major Infrastructure Bill Passed by Senate to Modernize Transit Systems",
            "text": "WASHINGTON — The Senate voted 68-32 today to approve a bipartisan infrastructure bill allocating $120 billion to modernize the nation's public transit networks and rail systems. The legislation funds critical repairs for aging bridges, upgrades urban passenger rail lines, and expands electric bus fleets. President Biden praised the Senate's vote, stating that the long-overdue investments will create thousands of green construction jobs and improve transit efficiency.",
            "subject": "politicsNews",
            "date": "May 06, 2026"
        },
        {
            "title": "Global Logistics Congestion Eases as Ports Adopt Automated Schedules",
            "text": "ROTTERDAM — The Port of Rotterdam reported a significant reduction in cargo transit delays, attributing the improvement to the deployment of an artificial intelligence scheduling system. The automated software coordinates container unloading, truck arrivals, and rail schedules in real-time, reducing vessel wait times by 30%. Maritime industry analysts commented that port digitization represents the most effective solution to recent global supply chain disruptions.",
            "subject": "technology",
            "date": "May 05, 2026"
        },
        {
            "title": "Researchers Detail Early Human Migration Routes in Scientific Report",
            "text": "BERLIN — A new genetic study published by the Max Planck Institute reveals highly detailed migration routes utilized by early humans moving out of Africa approximately 70,000 years ago. By analyzing ancient DNA extracted from archaeological sites across the Middle East, scientists mapped previously unknown settlement corridors. The report suggests that early human groups adapted rapidly to changing climatic conditions, transitioning across diverse ecological landscapes.",
            "subject": "science",
            "date": "May 04, 2026"
        },
        {
            "title": "City Council Approves Urban Green Space Expansion Initiative",
            "text": "SEATTLE — The Seattle City Council approved a municipal zoning amendment today dedicating $45 million to the creation of five new public parks and urban community gardens. The green space initiative targets dense urban neighborhoods currently lacking adequate natural spaces. Environmental coordinators emphasized that expanding the urban tree canopy will mitigate the urban heat island effect, improve local air quality, and provide vital recreational areas.",
            "subject": "politicsNews",
            "date": "May 03, 2026"
        },
        {
            "title": "Global Semiconductor Shortage Approaches Resolution, Reports Show",
            "text": "SEOUL — Industry reports from leading chip manufacturers indicate that global semiconductor production capacities have fully recovered to pre-pandemic levels. The opening of new fabrication facilities in Taiwan, South Korea, and the United States has successfully balanced supply and demand dynamics. Automotive and consumer electronics sectors reported normalized delivery schedules, signaling an end to the multi-year chip shortage that disrupted manufacturing.",
            "subject": "technology",
            "date": "May 02, 2026"
        },
        {
            "title": "Conservationists Report Positive Growth in Mountain Gorilla Populations",
            "text": "NAIROBI — A coordinated wildlife census conducted in the Virunga Massif confirms that the population of endangered mountain gorillas has increased by 12% over the last four years. Conservation officials attributed the steady recovery to community-led anti-poaching patrols, veterinary interventions, and sustainable eco-tourism programs. The World Wildlife Fund declared the census results a major conservation success, demonstrating the efficacy of collaborative protection efforts.",
            "subject": "worldnews",
            "date": "May 01, 2026"
        },
        {
            "title": "International Trade Summit Opens in Singapore with Focus on Tariffs",
            "text": "SINGAPORE — The ASEAN International Trade Summit commenced today in Singapore, bringing together commerce ministers to discuss regional tariff reductions and digital commerce guidelines. Opening statements emphasized the importance of maintaining open trade corridors and strengthening intellectual property laws. Negotiators are expected to finalize a draft framework on cross-border data protection standards by the end of the week.",
            "subject": "worldnews",
            "date": "April 30, 2026"
        }
    ]
    
    # Fake news samples (25 samples)
    fake_news = [
        # Science & Tech
        {
            "title": "SHOCKING SECRET: NASA Rover Finds Massive Alien Pyramids on Mars",
            "text": "Unbelievable news has leaked from NASA! Inside sources claim that the Mars rover has sent back secret photos of huge, perfectly shaped ancient pyramids built in the Jezero crater. The space agency is supposedly hiding these images from the public to prevent a global panic. Researchers who leaked the photos claim that the pyramids are identical to the Great Pyramids of Egypt, proving that a super-advanced ancient civilization once ruled the solar system and migrated to Earth. NASA scientists are refusing to answer questions, confirming that a massive government cover-up is actively underway!",
            "subject": "left-news",
            "date": "May 16, 2026"
        },
        {
            "title": "MIRACLE CURE: Common Kitchen Herb Completely Cures Cancer in 24 Hours!",
            "text": "Big Pharma does not want you to know about this! Independent doctors have revealed that a common kitchen herb, which costs pennies, completely eliminates all cancer cells in the body within 24 hours. The medical establishment has hidden this secret cure for decades to protect their multi-billion dollar chemotherapy industry. Millions of people could have been saved, but corporate greed kept this miracle treatment locked away. Share this article immediately before the government forces us to take it down! All you need is this simple secret recipe to stay immune to every disease!",
            "subject": "Government News",
            "date": "May 21, 2026"
        },
        {
            "title": "CONFIRMED: Politician Caught Selling National Secrets to Aliens",
            "text": "In a shocking turn of events, a high-ranking Washington politician has been caught red-handed in a secret underground military base communicating with extraterrestrial beings. According to a highly classified whistleblower report, the politician has been trading top-secret military codes and national defense strategies in exchange for advanced alien mind-control technology. The mainstream media is completely silent about this treasonous act because they are controlled by the same deep-state actors. We have the exclusive documents that the FBI is trying to destroy!",
            "subject": "left-news",
            "date": "May 19, 2026"
        },
        {
            "title": "WARNING: New Smart Microchips secretly added to local drinking water",
            "text": "URGENT WARNING to everyone! Investigative journalists have discovered that smart RFID microchips are being secretly added to municipal drinking water systems across the nation. Once swallowed, these microscopic chips embed themselves into your brain tissue, allowing corporate entities and government agencies to track your exact location and read your thoughts in real-time. Scientists who tried to speak out have mysteriously disappeared. Stop drinking tap water immediately and purchase special protective filters to deactivate these mind-control chips!",
            "subject": "Government News",
            "date": "May 23, 2026"
        },
        {
            "title": "BREAKING: Scientists Invent Machine to control the weather globally",
            "text": "A secret group of elite scientists has successfully built and activated a massive weather-controlling machine capable of creating artificial earthquakes, hurricanes, and extreme heatwaves at the push of a button. The machine, located on a remote, unmarked island, is being used to manipulate global food supplies and force nations into submitting to a single world government. Mainstream meteorologists are lying to the public, claiming these extreme events are natural, but our investigators have captured satellite images of the weather weapon in action!",
            "subject": "left-news",
            "date": "May 24, 2026"
        },
        {
            "title": "Shocking Video: Dinosaur Captured Alive in the Amazon Jungle",
            "text": "A group of tourists exploring the deep Amazon rainforest has captured stunning video footage of a living, breathing Tyrannosaurus Rex walking through the jungle! Experts have examined the video and declared it 100% authentic. The footage shows the giant prehistoric beast hunting local wildlife before disappearing into the dense foliage. Local authorities are trying to seal off the area and confiscate all phones to hide this shocking biological discovery, but the video has already gone viral on underground servers!",
            "subject": "Government News",
            "date": "May 25, 2026"
        },
        {
            "title": "REVEALED: Elite Secret Society to replace all cash with digital points",
            "text": "A leaked memo from a highly secretive international cabal has exposed a sinister plan to completely ban cash transactions worldwide by the end of next month. Under this new system, citizens will be assigned a digital social credit score, and all transactions will be conducted using centralized digital points. If you criticize the government or buy unapproved products, your points will be instantly frozen, leaving you unable to buy food or pay rent. The transition is being hidden behind economic reforms, but the ultimate goal is absolute human slavery!",
            "subject": "left-news",
            "date": "May 27, 2026"
        },
        {
            "title": "EXPOSED: Time Traveler from 2088 warns of impending moon explosion",
            "text": "A man claiming to be a time traveler from the year 2088 has passed a lie detector test with flying colors. In a chilling video interview, he warns that a secret mining operation on the moon will trigger a massive chain reaction, causing the moon to explode and rain meteorites down on Earth. The traveler claims he was sent back in time to alert humanity and halt the lunar drilling project. NASA is frantically trying to arrest the man to keep the public unaware of the imminent lunar collapse!",
            "subject": "left-news",
            "date": "May 26, 2026"
        },
        {
            "title": "ALERT: Eating Bananas will turn your blood into blue liquid",
            "text": "A terrifying new health study has revealed that common supermarket bananas have been genetically modified with synthetic jellyfish DNA. Consuming these bananas causes a rapid chemical reaction in human blood, slowly turning it into a blue liquid that cannot carry oxygen. Over time, individuals who eat bananas will develop blue skin and lose their memory. The agricultural board is burying the study because they are heavily subsidized by banana corporations. Throw away all bananas in your home immediately!",
            "subject": "Government News",
            "date": "May 28, 2026"
        },
        {
            "title": "BREAKING: Gravity is slowly turning off, scientists warn",
            "text": "Top secret documents leaked from a European particle accelerator reveal that Earth's gravitational field is rapidly decaying and will completely turn off in a few weeks! The report warning of global weightlessness was signed by hundreds of leading physicists who were immediately placed under house arrest by their respective governments. The elite are already constructing massive underground anchor vaults to survive the gravity failure, while the rest of humanity will literally float away into outer space. Prepare your heavy magnetic boots now!",
            "subject": "left-news",
            "date": "May 29, 2026"
        },
        # Additional 15 samples of Fake news to balance
        {
            "title": "SECRET CODES: Hidden messages found on the back of all barcodes!",
            "text": "A shocking leak from a whistleblowing retail packaging designer has confirmed that the black stripes on every barcode contain sinister hidden binary codes designed to broadcast subliminal frequencies directly into your brain. These frequencies cause consumers to spend money impulsively and trust corporate announcements without questioning them. Top neural researchers who attempted to analyze the barcode frequencies were immediately fired and had their research licenses revoked. Spread the word and scratch off barcodes before bringing products into your home!",
            "subject": "left-news",
            "date": "May 12, 2026"
        },
        {
            "title": "ALERT: Secret tunnel found connecting the White House directly to Atlantis!",
            "text": "You won't believe what deep-sea explorers have just discovered! Declassified navy sonar logs show a massive, perfectly circular high-speed magnetic transit tunnel running straight from the basement of the White House to the ruins of the lost city of Atlantis at the bottom of the Atlantic Ocean. Sources say the President frequently visits Atlantis to consult with an ancient race of hyper-intelligent telepathic sea creatures who are secretly drafting global policies and writing trade laws behind closed doors!",
            "subject": "left-news",
            "date": "May 10, 2026"
        },
        {
            "title": "MIRACLE POTION: Drink water from this magic spring to live forever!",
            "text": "Forget medical science and expensive prescription drugs! Whistleblowers have revealed that a hidden spring in the mountains contains water with unique glowing isotopic minerals that completely reverse cellular aging and repair damaged DNA instantly. The government has built a massive high-security concrete fence around the spring and labeled it a toxic waste zone to keep the public from discovering the secret to biological immortality! We have the map to bypass the guards!",
            "subject": "left-news",
            "date": "May 14, 2026"
        },
        {
            "title": "WARNING: Global elite to ban all pets to save the environment!",
            "text": "A leaked draft report from a high-level policy summit reveals a shocking plan to completely outlaw the ownership of all domestic dogs and cats by the end of next year. The report claims that pet food production and breathing contribute to environmental degradation, and citizens must transition to synthetic robotic pets. High fines and severe penalties will be enforced for anyone caught hiding a live animal. Share this urgent alert with every pet owner before they begin confiscations!",
            "subject": "Government News",
            "date": "May 11, 2026"
        },
        {
            "title": "UNBELIEVABLE: Golden meteor worth $100 Trillion landing in local field tomorrow!",
            "text": "Astronomers are in absolute shock! A small meteor made entirely of solid, high-purity gold is hurtling towards Earth and will land perfectly intact in a local field tomorrow afternoon. NASA is desperately trying to keep the exact landing coordinates secret so that military forces can seize the golden meteor and deposit it into private banking vaults. Independent satellite tracking teams have leaked the coordinates, showing the impact zone is in a public park! Grab your shovels now!",
            "subject": "left-news",
            "date": "May 16, 2026"
        },
        {
            "title": "SHOCKING REPORT: Plants have been secretly recording your conversations!",
            "text": "Botanical researchers have made a terrifying discovery! Common household plants and trees utilize their root systems and leaves as highly sensitive bio-acoustic microphones that record every spoken word in their vicinity. A secret government agency has built digital interfaces that tap into local root networks, allowing them to monitor home conversations without installing tracking devices. Throw out your houseplants immediately and cut down trees near your windows before it is too late!",
            "subject": "left-news",
            "date": "May 08, 2026"
        },
        {
            "title": "EXPOSED: Mobile phones are secretly using camera feeds to score your attractiveness!",
            "text": "An anonymous app developer has leaked highly classified source code showing that popular mobile phone manufacturers have secretly integrated a background rating system into your device's operating system. The front-facing camera silently scans your face while you read messages, grades your facial symmetry and attractiveness, and sells this score to advertising agencies to customize product pricing. If your attractiveness score is low, companies charge you higher prices for products. Cover your cameras immediately!",
            "subject": "Government News",
            "date": "May 09, 2026"
        },
        {
            "title": "CONFIRMED: Secret moon base is active and mining helium for billionaires!",
            "text": "It is finally official! High-resolution photographs captured by amateur astronomers show massive, glowing industrial mining complexes operating on the dark side of the moon. Sources say a secret alliance of eccentric billionaires has been operating these lunar bases for five years, extracting rare helium isotopes to fuel private quantum rockets. Mainstream space agencies are actively fabricating telescope anomalies to keep the public focused on empty space, but the lunar operations are fully visible!",
            "subject": "left-news",
            "date": "May 07, 2026"
        },
        {
            "title": "WARNING: Chocolate is a government surveillance tool!",
            "text": "Stop eating chocolate immediately! Highly classified reports reveal that synthetic edible microscopic nanobots have been added to all commercial chocolate bars. Once eaten, these nanobots attach themselves to your central nervous system, transmitting neural signals directly to national intelligence servers. The government is using this to monitor your sugar levels and emotional states to run predictive marketing algorithms. Buy only organic chocolate from local farmers to stay safe!",
            "subject": "Government News",
            "date": "May 06, 2026"
        },
        {
            "title": "REVEALED: Famous landmarks are actually massive antennas!",
            "text": "In a shocking historic discovery, architectural blueprints leaked from national archives reveal that the Eiffel Tower, Statue of Liberty, and Pyramids of Giza were never built as monuments. They are actually high-power electromagnetic wave generators designed by a secret global organization to manipulate atmospheric currents and project massive digital holograms into the sky. The monuments are preparing for a massive global test next month that will project a fake alien invasion!",
            "subject": "left-news",
            "date": "May 05, 2026"
        },
        {
            "title": "BREAKING: Scientists discover that sleep is completely unnecessary!",
            "text": "A groundbreaking study hidden by the medical establishment proves that human beings do not actually require sleep to survive. Researchers discovered that sleep is a biological habit programmed into our brains through evolutionary conditioning to ensure we do not wander into dangerous areas at night. By taking a simple combination of common vitamins, you can completely turn off the sleep drive, gaining 8 hours of extra productivity daily without any side effects! Big Pharma is suppressing this to sell sleep aids!",
            "subject": "left-news",
            "date": "May 04, 2026"
        },
        {
            "title": "ALERT: The oceans are actually made of liquid plastic!",
            "text": "A terrifying leak from an oceanographic laboratory reveals that Earth's oceans are no longer made of natural salt water. Over 80% of the ocean's volume has been replaced by a transparent synthetic liquid polymer that resembles water but is actually highly toxic liquid microplastic. The environmental protection agency has classified these reports as top-secret to prevent widespread economic collapse in the global fishing and tourism sectors. Do not swim in the ocean or consume seafood!",
            "subject": "Government News",
            "date": "May 03, 2026"
        },
        {
            "title": "SECRET: Internet is secretly powered by hamsters running in giant wheels!",
            "text": "Unbelievable details have leaked from a major server farm! Inside sources reveal that high-tech microprocessors are a complete hoax. Global server farms are actually powered by millions of genetically modified high-speed hamsters running on massive, high-efficiency dynamo wheels built in deep underground vaults. The massive power grids are just a cover-story to justify electricity bills. The hamsters are fed specialized nutrient pastes that keep them running at speeds exceeding 100 miles per hour!",
            "subject": "left-news",
            "date": "May 02, 2026"
        },
        {
            "title": "EXPOSED: High-speed trains are actually moving at speeds of sound!",
            "text": "You are being lied to about passenger train speeds! Insider railway engineers have exposed that modern high-speed trains utilize secret vacuum-magnetic propulsion tubes, moving passengers at the actual speed of sound (over 700 miles per hour). The operators artificially project slow-moving landscapes onto the windows and fake delay announcements so that the public does not realize they are traveling at supersonic speeds, which would cause regulatory panic and insurance disputes!",
            "subject": "left-news",
            "date": "May 01, 2026"
        },
        {
            "title": "WARNING: Reading books will slowly erase your childhood memories!",
            "text": "A shocking neural study has revealed that the physical ink used in printing books contains highly volatile chemical compounds that evaporate when exposed to air. When you read a printed book, you inhale these microscopic chemical particles, which slowly target and dissolve the neural pathways responsible for early childhood memories. The educational board is hiding this study because they are funded by massive textbook corporations. Switch entirely to digital screens immediately!",
            "subject": "Government News",
            "date": "April 30, 2026"
        }
    ]
    
    # Save True.csv
    with open('datasets/True.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["title", "text", "subject", "date"])
        writer.writeheader()
        writer.writerows(true_news)
        
    # Save Fake.csv
    with open('datasets/Fake.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["title", "text", "subject", "date"])
        writer.writeheader()
        writer.writerows(fake_news)
        
    print(f"Datasets updated with {len(true_news)} Real and {len(fake_news)} Fake detailed articles.")

if __name__ == '__main__':
    create_large_datasets()
