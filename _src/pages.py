"""Content for the industry, local and Simpro pages.

Each page is built by _src/build.py into its own folder, in the same style as
/facts/. Rules, as for data.py:
- Australian spelling, no em dashes.
- No figure or rule without a source we have read (listed in "sources").
- No invented client results. Mattick Air is the only named client.
- Answer first. Every page must pass the doorway test: if you could swap the
  trade or place name and nothing else needed to change, rewrite it.
"""


def L(url, text):
    return f'<a href="{url}" rel="noopener" target="_blank">{text}</a>'


# Sources, read October 2026
ARC_RTA = "https://arctick.org/information/faqs/rta/"
ARC_CONDITIONS = "https://www.arctick.org/business-authorisation/conditions-of-authorisation/"
VIC_COOLING = "https://health.vic.gov.au/water/section-4-cooling-tower-risk-management-plans-legal-responsibilities"
BPC_ESM = "https://www.bpc.vic.gov.au/resource-hub/safety-guides/essential-safety-measures"
BPC_CERTS = "https://www.bpc.vic.gov.au/plumbers/delivering-safe-and-compliant-plumbing/compliance-certificates"
BPC_CLASSES = "https://www.bpc.vic.gov.au/plumbers/plumber-classes-and-categories"
CAV_RENTAL_GAS = "https://www.consumer.vic.gov.au/housing/renting/repairs-alterations-safety-and-pets/gas-electrical-and-water-safety-standards/rental-providers-gas-and-electrical-safety"
YVW_BACKFLOW = "https://yvw.com.au/help-advice/backflow-prevention/testing-and-reporting"
SEW_BACKFLOW = "https://southeastwater.com.au/content/dam/web/building-and-development/builders-and-plumbers/Backflow%20Test%20Report%20Form.pdf"
VIC_ELECTRIFY = "https://www.energy.vic.gov.au/households/electric-and-efficiency-standards-for-buildings"
ESV_GAS_BPC = "https://www.energysafe.vic.gov.au/about-us/our-organisation/working-others/victorian-building-authority"
ESV_COES = "https://www.energysafe.vic.gov.au/certificates-electrical-safety/certificates-electrical-safety-consumers"
ESV_PRESCRIBED = "https://www.energysafe.vic.gov.au/certificates-electrical-safety/obligations-and-guidelines/prescribed-and-non-prescribed-work"
ESV_CONNECT = "https://www.energysafe.vic.gov.au/certificates-electrical-safety/esvconnect-certificates-electrical-safety"
ESV_REC = "https://www.energysafe.vic.gov.au/licensing/electrical-licences/licence-types/registered-electrical-contractors-rec"
SOLAR_VIC = "https://www.solar.vic.gov.au/node/72"
SOP_CLAIM = "https://www.bpc.vic.gov.au/builders/security-of-payment/making-a-payment-claim-under-the-sop-act"
SOP_CHANGES = "https://www.bpc.vic.gov.au/builders/security-of-payment/changes-to-the-sop-act/changes-to-the-sop-scheme"
SOP_RESPOND = "https://www.bpc.vic.gov.au/builders/security-of-payment/responding-to-a-payment-claim-under-the-sop-act"
SOP_OVERVIEW = "https://www.bpc.vic.gov.au/builders/security-of-payment/overview-of-security-of-payment"
CAV_VARIATIONS = "https://consumer.vic.gov.au/licensing-and-registration/builders-and-tradespeople/checklists/working-with-your-building-client"
CAV_NEW_LAWS = "https://www.consumer.vic.gov.au/latest-news/new-domestic-building-contract-laws-passed-in-victoria"
WORKSAFE_SWMS = "https://worksafe.vic.gov.au/safe-work-method-statements-swms"
NHVR_PRIMARY = "https://www.nhvr.gov.au/safety-accreditation-compliance/chain-of-responsibility/regulatory-advice/the-primary-duty"
NHVR_LAW = "https://www.nhvr.gov.au/law-policies/heavy-vehicle-national-law-and-regulations"
NHVR_RECORDS = "https://www.nhvr.gov.au/safety-accreditation-compliance/fatigue-management/record-keeping-requirements"
NHVR_FALSE = "https://www.nhvr.gov.au/safety-accreditation-compliance/chain-of-responsibility/regulatory-advice/providing-false-or-misleading-information-to-the-nhvr"
NTC_HVNL = "https://ntc.gov.au/laws-and-regulations/heavy-vehicle-national-law"
ADG_VIC = "https://ablis.business.gov.au/service/vic/australian-code-for-the-transport-of-dangerous-goods-by-road-and-rail-adg-code-/24496"
CARIO_SURCHARGES = "https://cario.com.au/resources/hidden-freight-costs-where-to-look"
ECON_HB = "https://economy.id.com.au/hobsons-bay"
ECON_HB_JOBS = "https://economy.id.com.au/hobsons-bay/employment-by-industry"
VIC_WIP = "https://www.planning.vic.gov.au/__data/assets/pdf_file/0033/637836/western_chapter04_productivity.pdf"
POM = "https://www.portofmelbourne.com/?p=9119"
WGT = "https://www.premier.vic.gov.au/west-gate-tunnel-now-open"
ASBAS = "https://business.gov.au/expertise-and-advice/digital-solutions-australian-small-business-advisory-services"
HB_BUSINESS = "https://www.hobsonsbaybusiness.com.au/Do-Business/Workshops-and-Events"
LEADWEST = "https://leadwest.com.au"
WYNDHAM_IGNITE = "https://www.wyndham.vic.gov.au/node/23919"
SIMPRO_API_FAQ = "https://helpguide.simprogroup.com/Content/Service-and-Enterprise/API-FAQs.htm"
SIMPRO_API_DOCS = "https://developer.simprogroup.com/apidoc/"
SIMPRO_LIMITS = "https://developer.simprogroup.com/apidoc/?page=ed8457e003ba0f6197756eca5a61fde9"
SIMPRO_PAGING = "https://developer.simprogroup.com/apidoc/?page=07adc9c3c19b7c17e7309e86c22161a2"
SIMPRO_AUTH = "https://developer.simprogroup.com/apidoc/?page=b0d64c044a432c8e0f9f01e0641d5596"
SIMPRO_LIGHTNING_PR = "https://www.simprogroup.com/company/press/simpro-group-unveils-lightning"
SIMPRO_LIGHTNING = "https://www.simprogroup.com/lightning"
SIMPRO_RAIN = "https://www.simprogroup.com/rain"
SIMPRO_RAIN_PR = "https://www.simprogroup.com/company/press/simpro-group-announces-rain"
SIMPRO_PRICING = "https://www.simprogroup.com/au/pricing"
SIMPRO_STAGES = "https://helpguide.simprogroup.com/Content/Service-and-Enterprise/Managing-Existing-Jobs.htm"
SIMPRO_QUOTES = "https://helpguide.simprogroup.com/Content/Service-and-Enterprise/View-Quotes.htm"
SIMPRO_GLOSSARY = "https://helpguide.simprogroup.com/articles/help-guide/simpro-glossary"
SIMPRO_ABOUT = "https://www.simprogroup.com/company/about-us"
ZAPIER_SIMPRO = "https://zapier.com/apps/simpro/integrations"
ZAPIER_SIMPRO_PARTNER = "https://www.simprogroup.com/partners/integration-partners/zapier"
ZAPIER_MCP = "https://zapier.com/mcp/simpro"
VIASOCKET_MCP = "https://viasocket.com/mcp/simpro"
TUGGER = "https://marketplace.simprogroup.com/apps/tugger"
TUGGER_BLOG = "https://tuggerapp.com/Blogs/Blog/how-to-connect-simpro-to-ai"
SIMPRO_JUSTDO = "https://www.simprogroup.com/features/justdo"
SIMPRO_JUSTDO_BLOG = "https://www.simprogroup.com/blog/manual-data-entry-rekeying-jobs-field-service"
SIMPRO_JUSTDO_WEBINAR = "https://www.simprogroup.com/resources/webinars/justdo-anz"
ITBRIEF_JUSTDO = "https://itbrief.com.au/story/simpro-launches-justdo-ai-agent-for-trade-businesses"
# Read November 2026, for the ChatGPT and Claude connection steps
OPENAI_MCP_APPS = "https://help.openai.com/en/articles/12584461-developer-mode-and-mcp-apps-in-chatgpt"
CLAUDE_CONNECTORS = "https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp"

# Sources for the ServiceM8, Tradify and AroFlo pages, read November 2026
SM8_AI = "https://www.servicem8.com/ai-job-management-software-for-trade-contractors"
SM8_UPDATE = "https://www.servicem8.com/september-2025-update"
SM8_MCP = "https://support.servicem8.com/help-center/tips-trick-more/more/how-to-connect-servicem8-to-chatgpt-with-mcp.md"
SM8_DEV_MCP = "https://developer.servicem8.com/docs/mcp"
SM8_AUTH = "https://developer.servicem8.com/docs/authentication"
SM8_LIMITS = "https://developer.servicem8.com/docs/http-response-codes"
SM8_STATUS = "https://support.servicem8.com/help-center/desktop/basics/what-does-job-status-mean.md"
SM8_QUEUES = "https://support.servicem8.com/questions/jobs/use-queues-track-status-jobs.md"
ZAPIER_SM8_MCP = "https://zapier.com/mcp/servicem8"
VIASOCKET_SM8 = "https://viasocket.com/mcp/servicem8"
TRADIFY_SMART = "https://tradifyhq.com/au/features/smarttools"
TRADIFY_ACCESS = "https://tradifyhq.com/blog/tradify-joins-access-group"
TRADIFY_ACCOUNTING = "https://www.tradifyhq.com/blog/connect-quickbooks-with-job-management-software"
TRADIFY_XERO = "https://help.tradifyhq.com/hc/en-us/articles/360019239014-Integrating-with-Xero"
XERO_APP_TRADIFY = "https://apps.xero.com/collection/apps-101/app/tradify"
TRADIFY_EXPORT = "https://help.tradifyhq.com/hc/en-us/sections/47880181274649-Import-Export-and-Download-FAQs"
XERO_MCP = "https://github.com/XeroAPI/xero-mcp-server"
OAIC_AI = ("https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/"
           "guidance-on-privacy-and-the-use-of-commercially-available-ai-products")
SIMPRO_K1 = "https://www.simprogroup.com/au/blog/k1-growth-investment"
AROFLO_2021 = "https://siliconangle.com/2021/11/23/simpro-raises-350m-boost-field-service-management-platform/"
AROFLO_LIGHTNING = "https://aroflo.com/lightning"
AROFLO_LIGHTNING_BLOG = "https://aroflo.com/blog/aroflo-lightning-ai-field-service-management"
AROFLO_PRICING = "https://aroflo.com/pricing"
AROFLO_RAIN = "https://aroflo.com/rain"
AROFLO_REWRITE = "https://aroflo.com/blog/february-2026-product-updates"
AROFLO_API_DOCS = "https://apidocs.aroflo.com/view/metadata/RWgqUe1k"
AROFLO_API_HELP = "https://help.aroflo.com/en_AU/aroflo-api-v30-documentation"
AROFLO_API_KEY = "https://aroflo.helpjuice.com/en_AU/aroflo-api"
AROFLO_COMPLETE = "https://help.aroflo.com/office-completing-a-task"
AROFLO_COMPLETED_LIST = "https://help.aroflo.com/en_AU/office-completed-task-list"
AROFLO_QUOTE_STATUS = "https://help.aroflo.com/x/GY3cAw"
ZAPIER_AROFLO = ("https://zapier.com/templates/details/"
                 "1b06c7eedde2d2012fdde65e31c3965fbaaa115f813207468c22a8d7e8a6ac21")


# ---------------------------------------------------------------------------
XERO_CLAUDE_HELP = "https://central.xero.com/0/article/Connect-Xero-using-the-Xero-connector-in-Claude"
XERO_CLAUDE_PAGE = "https://www.xero.com/my/ai-in-accounting/claude/"
XERO_ANTHROPIC_PR = "https://www.xero.com/us/media-releases/xero-and-anthropic-collaborate/"
XERO_CLAUDE_LIVE_PR = "https://www.xero.com/us/media-releases/xero-delivers-claude-integration-to-advance-ai-powered-financial-intelligence/"
XERO_CHATGPT_BLOG = "https://blog.xero.com/product-updates/claude-for-small-business-chatgpt-ai-integrations-launch/"
XERO_REMOTE_MCP = "https://developer.xero.com/documentation/guides/remote-mcp/overview/"
XERO_REMOTE_MCP_GA = "https://devblog.xero.com/the-xero-remote-mcp-is-now-generally-available-06008f6ab2a7"
CLAUDE_M365_CONNECT = "https://support.claude.com/en/articles/15183774-connect-to-microsoft-365"
CLAUDE_M365_SETUP = "https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector"
CLAUDE_M365_ORG = "https://claude.com/docs/connectors/microsoft/365-setup"
CLAUDE_M365_WRITE = "https://claude.com/changelog/microsoft-365-connector-write-tools"


# Sources for the landscaping, cost and connector register pages, read December 2026
BPC_LANDSCAPING = "https://www.bpc.vic.gov.au/home-owners/home-renovation-and-building-essentials/landscaping"
CAV_CONTRACT_WORK = ("https://www.consumer.vic.gov.au/licensing-and-registration/builders-and-tradespeople/"
                     "running-your-business/domestic-building-contracts/what-work-requires-a-building-contract")
AGVIC_COL = "https://agriculture.vic.gov.au/farm-management/chemicals/licences-and-permits/commercial-operator-licence-for-contractors"
AGVIC_RECORDS = ("https://agriculture.vic.gov.au/farm-management/chemicals/keeping-records-of-chemical-use/"
                 "agricultural-chemical-use-records")
FERGUS_CHATGPT = "https://help.fergus.com/en/articles/15442174-setting-up-the-fergus-mcp-server-with-chatgpt"
FERGUS_CLAUDE = "https://help.fergus.com/en/articles/15439691-setting-up-the-fergus-mcp-server-with-claude"
BUILDXACT_BLU = "https://help.buildxact.com/en/articles/11324156-what-is-blu"
BUILDXACT_API = "https://developer.buildxact.com/"
MYOB_CHATGPT = "https://www.myob.com/support/myob-business/product-account/connecting-chatgpt-to-myob"
MYOB_CLAUDE = "https://claude.com/connectors/myob"
OPENAI_OUTLOOK = "https://help.openai.com/en/articles/12512241-outlook-email-and-calendar-connectors-for-chatgpt"
CLAUDE_PRICING = "https://claude.com/pricing"
CHATGPT_PRICING = "https://chatgpt.com/pricing"
OPENAI_DEV_MODE = "https://developers.openai.com/api/docs/guides/developer-mode"

# The cost page lists the services straight from data.py, so the prices can't drift.
from data import SERVICES  # noqa: E402
_SERVICE_ITEMS = "\n".join(f"<li><strong>{n}, {p}.</strong> {u}. {summ}</li>" for n, p, _num, u, summ in SERVICES)

PAGES = [

# ============================================================== HVAC
{
"slug": "ai-for-hvac",
"short": "HVAC and refrigeration",
"audience": "HVAC, air conditioning and refrigeration businesses",
"title": "AI for HVAC and refrigeration businesses, Melbourne | Workshop AI",
"description": ("How HVAC and refrigeration businesses use AI for work orders, maintenance reports, refrigerant records and quotes. Works with Simpro, AroFlo and ServiceM8."),
"eyebrow": "AI for HVAC and refrigeration",
"h1": "AI for HVAC and refrigeration businesses",
"lede": ("In an HVAC business, AI earns its keep in the office: turning emailed work orders into jobs, "
         "writing up maintenance reports for commercial clients, keeping refrigerant and cooling tower "
         "records in order, and drafting quotes from technicians' notes. Here's where it fits, where it "
         "doesn't, and what we built for a Melbourne commercial air conditioning business."),
"sections": [
("where-time-goes", "Where the time goes", "Five office jobs AI handles well in HVAC", """
<ul>
<li><strong>Work orders.</strong> Facility managers, builders and agents send work orders by email in every format: PDFs, portal notifications, a line in the body of an email. AI reads each one, pulls out the site, asset, fault, priority and order number, and sets up the job for a person to check.</li>
<li><strong>Planned maintenance.</strong> Commercial maintenance contracts mean recurring visits across many sites. AI can check the schedule against what each contract promises, flag sites that are overdue, and draft service reports from technicians' notes, readings and photos.</li>
<li><strong>Customer reporting.</strong> Facility managers want regular reports on their plant: what was serviced, readings taken, faults found and what you recommend replacing. AI can produce them from live job data, in your branding, every month.</li>
<li><strong>Quotes from service notes.</strong> A technician's note such as "condenser fan motor seized, unit 3" becomes a clear quote description with your standard inclusions, exclusions and terms. Prices come from your own price book, and a person checks every quote before it goes out.</li>
<li><strong>Breakdown peaks.</strong> When the weather turns, breakdown calls and emails spike. AI can sort the inbox and after-hours messages into breakdowns, routine service and quote requests, so urgent jobs reach a person first.</li>
</ul>
"""),
("compliance", "Compliance records", "What AI can prepare, and what stays with you", f"""
<p>HVAC carries more record-keeping than most trades. AI is good at keeping those records complete and on time. It can't hold the licence or make the safety call.</p>
<h3>Refrigerant records</h3>
<p>A business that buys, stores or disposes of refrigerant needs a Refrigerant Trading Authorisation from the {L(ARC_RTA, 'Australian Refrigeration Council')}. The {L(ARC_CONDITIONS, 'authorisation conditions')} require records of refrigerant bought, recovered, sold and disposed of, equipment checks and maintenance, the technicians who handled your refrigerant and cylinder test dates, supplied within 14 days if ARC asks. Your authorisation number also has to appear on documents such as quotes and invoices.</p>
<p>AI can compile those records from job and stock data each quarter and flag the gaps, such as a job that used refrigerant with no recovery recorded, or a cylinder due for testing. The authorisation holder stays responsible for them.</p>
<h3>Cooling towers</h3>
<p>In Victoria, cooling towers fall under the Public Health and Wellbeing Regulations 2019. According to the {L(VIC_COOLING, 'Department of Health')}, each system needs a risk management plan that is reviewed and independently audited every year, monthly inspections and colony count tests, and Legionella testing every three months, with action required when results exceed set levels.</p>
<p>If you look after cooling towers for clients, AI can track every test due date, read lab results as they arrive, flag any result above an action level the moment it lands, and draft the records for the responsible person to check. The response to a failed test belongs to people, following the site's risk management plan.</p>
<h3>Essential safety measures and compliance certificates</h3>
<p>Owners of buildings other than houses must prepare an annual essential safety measures report, and the {L(BPC_ESM, 'Building and Plumbing Commission')} says an agent such as the maintenance contractor can complete it. Air handling systems used for smoke control and mechanical ventilation with a cooling tower are on the list. AI can assemble your maintenance records into the format each owner needs.</p>
<p>Mechanical services and refrigerated air-conditioning are {L(BPC_CLASSES, 'plumbing classes in Victoria')}, so {L(BPC_CERTS, 'compliance certificate rules')} apply: any job over $750 including materials, labour and GST, and any cooling tower work regardless of value. AI can flag which completed jobs need one and pre-fill it. Only the licensed practitioner can issue and lodge it.</p>
"""),
("example", "Client example", "Mattick Air, Melbourne", """
<div class="card">
<p><strong>Mattick Air</strong> is a Melbourne commercial air conditioning business. Work orders arrived by email all day in a dozen different formats, and every one was read by a person and retyped into the job system by hand.</p>
<p>Workshop AI built an agent that reads every work order and lands the job ready to go, with a person staying on the trigger. Workshop AI has also built branded monthly reports for Mattick Air's own customers, produced from live Simpro data.</p>
</div>
"""),
("software", "Systems", "Works with the HVAC software you already run", """
<p>Simpro, AroFlo, ServiceM8, Fergus, Tradify and Ascora all sell versions of their job management software to Australian HVAC businesses, several with refrigerant logging and maintenance planning built in. AI doesn't replace them. It reads from them, writes to them where that's safe, and connects them to your email and accounts.</p>
<p>Running Simpro? See <a href="/simpro-ai/">using AI with Simpro</a>, including what Simpro's own AI does and doesn't cover. There are also guides for <a href="/servicem8-ai/">ServiceM8</a>, <a href="/aroflo-ai/">AroFlo</a> and <a href="/tradify-ai/">Tradify</a>.</p>
"""),
],
"faqs": [
("work-order-portals", "Can AI read work orders from facility management portals as well as email?",
 """<p>Usually, yes. Most portals send an email or PDF for each new work order, and AI reads those the same way it reads any other email. Where a portal offers an export or API, AI can read from that directly.</p>
<p>Start with a person confirming each job before it's created. Once the extraction is reliable, the person moves to checking exceptions only.</p>"""),
("refrigerant-records", "Can AI keep our refrigerant records for ARC?",
 f"""<p>It can do the compiling. AI can pull refrigerant use, recovery and disposal from job and stock records each quarter and flag missing entries, so the records the {L(ARC_CONDITIONS, 'authorisation conditions')} require are ready if ARC asks for them within 14 days.</p>
<p>The authorisation holder is still responsible for the records being accurate, so someone should check each quarter's figures before they're filed.</p>"""),
("service-reports", "Can AI write our maintenance and service reports?",
 """<p>Yes, as drafts. AI turns a technician's notes, readings and photos into a consistent report in your format, and can roll individual visits into a monthly report for each commercial client.</p>
<p>The technician or a supervisor should check anything that records a fault, a reading or a recommendation before it goes to the client.</p>"""),
("cooling-tower-results", "Should AI decide what to do about a failed cooling tower test?",
 f"""<p>No. AI should flag the result immediately and start the response steps from the site's risk management plan, but the decisions belong to the people responsible under Victoria's {L(VIC_COOLING, 'cooling tower rules')}.</p>
<p>Where AI earns its keep is cutting the risk of a result sitting unread in an inbox or a test date slipping past.</p>"""),
("hvac-cost", "What does it cost to start using AI in an HVAC business?",
 """<p>Workshop AI's Claude for Owners starts at A$1,500 and Claude for Business at A$2,500, both fixed price. Custom builds, such as a work order agent connected to your job system, are scoped and quoted as a fixed-price project, and most first builds land between A$5,000 and A$20,000. All prices exclude GST.</p>"""),
],
},

# ============================================================== Plumbing
{
"slug": "ai-for-plumbing",
"short": "Plumbing and gas",
"audience": "plumbing and gasfitting businesses",
"title": "AI for plumbing and gas businesses, Melbourne | Workshop AI",
"description": ("How Victorian plumbing and gas businesses use AI for missed calls, quotes, compliance certificates and gas safety checks. Licensed work stays with the plumber."),
"eyebrow": "AI for plumbing and gas",
"h1": "AI for plumbing and gas businesses",
"lede": ("For plumbing and gas businesses, AI helps most with the calls you can't answer, the quotes you "
         "write at night, and the certificates and test reports that pile up after the job. Licensed "
         "work and sign-offs stay with the licensed plumber."),
"sections": [
("where-time-goes", "Where the time goes", "Five office jobs AI handles well in plumbing", f"""
<ul>
<li><strong>Missed and after-hours calls.</strong> An AI assistant can take the caller's name, address, the problem and how urgent it is, then send it to whoever is on call. Burst pipes and suspected gas leaks are set up to go straight to a person.</li>
<li><strong>Quotes from photos and voice notes.</strong> A photo of a failed hot water unit or a voice memo from a blocked drain becomes a clear quote description with your standard inclusions and exclusions. Prices come from your price book, checked by a person.</li>
<li><strong>Rental gas safety checks.</strong> Victorian rental providers must have a {L(CAV_RENTAL_GAS, 'gas safety check every two years')} by a gasfitter licensed or registered for Type A appliance servicing. For plumbers who do this work, AI can manage the cycle: due dates, booking access with tenants and property managers, and sending the report.</li>
<li><strong>Backflow testing.</strong> Testable backflow devices at the meter must be {L(YVW_BACKFLOW, 'tested every 12 months')}, with results reported on the water corporation's form, and a failed device must be repaired and retested within {L(SEW_BACKFLOW, '20 business days')}. AI can track due dates, pre-fill the forms from test data and flag failures so the retest is booked.</li>
<li><strong>Chasing quotes.</strong> Hot water and drainage quotes often go quiet while the customer shops around. AI drafts follow-ups in your voice and keeps a list of who needs a call, so fewer quotes stall for want of a reminder.</li>
</ul>
"""),
("compliance", "Compliance certificates", "What AI can do, and what stays with the licence holder", f"""
<p>In Victoria, a {L(BPC_CERTS, 'compliance certificate')} is required for any plumbing job over $750, counting materials, labour and GST. It's required regardless of value for Type A gas appliance installation, relocation or replacement, fuel conversions, consumer gas piping, below-ground sanitary drains and cooling tower work.</p>
<p>Only a licensed plumber can issue one. The customer must get it within five days of the work being completed, and it must be lodged with the Building and Plumbing Commission within five days, through VBA360. Certificates bought from 22 September 2025 expire 12 months after purchase.</p>
<p>That's a lot of five-day deadlines. AI can check every completed job against the rules, list the certificates due each day, pre-fill them from the job record, chase technicians for missing details, and flag unused certificates before they expire. The licensed plumber reviews, signs and lodges. More complex Type B gas work needs {L(ESV_GAS_BPC, 'Energy Safe Victoria')}'s acceptance before gas is supplied, and AI can assemble the paperwork for that too.</p>
"""),
("whats-changing", "What's changing", "Gas hot water questions are coming", f"""
<p>The Victorian Government says that from 1 March 2027, gas water heaters in existing homes will need to be {L(VIC_ELECTRIFY, 'replaced with electric ones at the end of their life')}, with some exemptions. Customers will ask what that means for them.</p>
<p>AI can help you answer consistently: drafting clear quote options for electric replacements, a short explainer in your own words, and replies to the questions you hear every week. Check the current rules and rebates before anything goes out, because the details and exemptions are set by government and can change.</p>
"""),
("first-project", "A sensible first project", "A compliance certificate tracker", """
<div class="card">
<p>Every completed job is checked overnight against the certificate rules. Each morning the office gets a short list: certificates due, with the deadline, a pre-filled draft for each, and any job missing details the plumber needs to supply.</p>
<p>It's narrow, it uses data you already have, and it reduces a deadline risk. Once it works, the same pattern extends to backflow due dates and rental gas safety checks.</p>
</div>
"""),
("software", "Systems", "Works with the plumbing software you already run", """
<p>Simpro, ServiceM8, Fergus, Tradify, AroFlo and Ascora all sell to Australian plumbing businesses. Simpro and ServiceM8 both advertise compliance certificates in the app, and Simpro includes backflow testing in its maintenance planning. AI works alongside them rather than replacing them. If you run Simpro, see <a href="/simpro-ai/">using AI with Simpro</a>. There are also guides for <a href="/servicem8-ai/">ServiceM8</a>, <a href="/aroflo-ai/">AroFlo</a> and <a href="/tradify-ai/">Tradify</a>.</p>
"""),
],
"faqs": [
("ai-receptionist-emergencies", "Can an AI receptionist handle emergency plumbing calls?",
 """<p>It can take the details and route the call, but emergencies should reach a person straight away. Set it up so a burst pipe, flooding or a suspected gas leak is put through or escalated immediately, never queued.</p>
<p>Tell callers they're speaking with an AI assistant. The <a href="https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/guidance-on-privacy-and-the-use-of-commercially-available-ai-products" rel="noopener" target="_blank">OAIC</a> recommends clearly identifying public-facing AI tools as AI.</p>"""),
("certificate-prefill", "Can AI fill in a plumbing compliance certificate?",
 f"""<p>It can pre-fill one from the job record and check nothing is missing, which is most of the typing. The licensed plumber must check, issue and lodge it, within the {L(BPC_CERTS, 'five-day timeframes')}.</p>"""),
("backflow-reports", "Can AI help with backflow test reports?",
 f"""<p>Yes. AI can keep the register of devices and due dates, pre-fill each water corporation's form from the tester's results, and flag any failed device so the repair and retest happen within the {L(SEW_BACKFLOW, '20 business days')} allowed. The tester and the licensed plumber still sign.</p>"""),
("hot-water-electrification", "How should we handle customers asking about replacing gas hot water?",
 f"""<p>Give them a consistent, accurate answer. AI can draft your quote options and a plain-English explainer, but check it against the {L(VIC_ELECTRIFY, "government's current rules")} and rebate information before sending, and update it when they change.</p>"""),
("plumbing-cost", "What does it cost to start using AI in a plumbing business?",
 """<p>Workshop AI's Claude for Owners starts at A$1,500 and Claude for Business at A$2,500, both fixed price. Custom builds, such as a certificate tracker connected to your job system, are scoped and quoted as a fixed-price project, and most first builds land between A$5,000 and A$20,000. All prices exclude GST.</p>"""),
],
},

# ============================================================== Electrical
{
"slug": "ai-for-electrical",
"short": "Electrical",
"audience": "electrical contractors",
"title": "AI for electrical contractors, Melbourne | Workshop AI",
"description": ("How Victorian electrical contractors use AI for quotes, variations, payment claims and Certificates of Electrical Safety, with sign-off left to the electrician."),
"eyebrow": "AI for electrical contractors",
"h1": "AI for electrical contractors",
"lede": ("Electrical contractors spend their office hours on quotes, builder emails and variations, "
         "progress claims, and Certificates of Electrical Safety with legal deadlines. AI can draft and "
         "track all of it. Testing, certification and sign-off stay with the licensed electrician."),
"sections": [
("where-time-goes", "Where the time goes", "Five office jobs AI handles well for sparkies", f"""
<ul>
<li><strong>Quotes and scopes.</strong> AI reads specifications, scope documents and builder emails, lists inclusions and exclusions, spots items the scope doesn't cover, and drafts the quote letter. Counting fittings from drawings is still best done in estimating software, and prices come from your own rates.</li>
<li><strong>Builder instructions and variations.</strong> Site instructions arrive by email, text and in conversation. AI captures each one against the job, drafts the variation the same day, and keeps a register so less work gets done and never billed.</li>
<li><strong>Progress claims.</strong> As a subcontractor you're usually covered by Victoria's {L(SOP_OVERVIEW, 'security of payment laws')}. AI can draft each month's claim from job data with the wording the Act requires, and track when the builder's payment schedule is due.</li>
<li><strong>Solar and battery paperwork.</strong> Jobs under Solar Victoria programs come with {L(SOLAR_VIC, 'their own requirements')}, including installer accreditation and the customer's QR code. AI can run a checklist on every job so missing paperwork is caught before it holds up the rebate.</li>
<li><strong>Technical questions from your own documents.</strong> AI can answer from your procedures, manufacturer instructions and past jobs, pointing to the document it used, so apprentices get an answer without ringing the boss.</li>
</ul>
"""),
("coes", "Certificates of Electrical Safety", "What AI can prepare, and what stays with the electrician", f"""
<p>In Victoria a Certificate of Electrical Safety is a legal document recording the electrical work done, and {L(ESV_COES, 'Energy Safe')} says failing to meet the certificate requirements is a criminal offence. Certificates are completed electronically through {L(ESV_CONNECT, 'ESVConnect')}, and work done for profit is certified under a registered electrical contractor.</p>
<p>{L(ESV_PRESCRIBED, 'Prescribed work')}, which includes consumer mains, solar and battery systems, high-voltage work and hazardous areas, must also be inspected by a licensed electrical inspector before it's connected. For non-prescribed work, copies go to the customer and Energy Safe within a month of completion.</p>
<p>AI can list which completed jobs need a certificate, pre-fill the details from the job record, chase the electrician for anything missing, and track every deadline. It must never invent a test result. The licensed electrician enters the results, completes the certificate and submits it.</p>
"""),
("payment-claims", "Getting paid", "Security of payment claims, on time and in the right form", f"""
<p>Under Victoria's Security of Payment Act, a {L(SOP_CLAIM, 'payment claim')} must identify the work, state the amount and say it is a payment claim under the Building and Construction Industry Security of Payment Act 2002. Since {L(SOP_CHANGES, '15 April 2026')} you can make one claim a month, served from the last day of the month.</p>
<p>If the builder doesn't give a {L(SOP_RESPOND, 'payment schedule')} within 10 business days, they become liable for the full amount claimed. That makes on-time, correctly worded claims worth real money. AI can draft them from your job data each month and remind you when a schedule is overdue. This is general information, not legal advice.</p>
"""),
("first-project", "A sensible first project", "A variations and claims register", """
<div class="card">
<p>Every builder email and site instruction is read into one register against the right job. Variations are drafted the same day for you to approve, and at the end of the month the register becomes a draft payment claim with the required wording.</p>
<p>It's narrow, it uses information you already receive, and it cuts the chance of work slipping through unbilled. Once it's working, the same register can track which jobs still need a Certificate of Electrical Safety.</p>
</div>
"""),
("software", "Systems", "Works with the software electricians already run", f"""
<p>{L(SIMPRO_ABOUT, 'Simpro')} was started in 2002 by an electrical business owner and a software engineering student, and it still sells to electrical contractors, as do AroFlo, Fergus, ServiceM8 and Tradify. AI works with these systems rather than replacing them. If you run Simpro, see <a href="/simpro-ai/">using AI with Simpro</a>. There are also guides for <a href="/servicem8-ai/">ServiceM8</a>, <a href="/aroflo-ai/">AroFlo</a> and <a href="/tradify-ai/">Tradify</a>.</p>
"""),
],
"faqs": [
("coes-ai", "Can AI fill in a Certificate of Electrical Safety?",
 f"""<p>It can pre-fill the job details and check for gaps, but the licensed electrician must enter the test results, complete it and submit it through {L(ESV_CONNECT, 'ESVConnect')}. AI should never generate test results.</p>"""),
("quote-from-drawings", "Can AI quote from electrical drawings?",
 """<p>Partly. AI is good at reading specifications and scope documents, finding gaps and drafting the quote. Counting symbols on drawings is more reliable in estimating software built for takeoffs. Combine the two, and price from your own rates.</p>"""),
("payment-claims-ai", "Can AI write our progress claims to builders?",
 f"""<p>Yes, as drafts. AI can build each month's claim from job data and include the wording the {L(SOP_CLAIM, 'Act requires')}, so claims go out on time and in the right form. Check each claim before it's served. This is general information, not legal advice.</p>"""),
("standards-questions", "Can AI answer technical questions about the Wiring Rules?",
 """<p>Use it carefully. AI tools can be wrong on clause-level detail. Point AI at your own procedures and the manufacturer documents you hold, have it show where each answer came from, and check the standard itself for anything that matters.</p>"""),
("electrical-cost", "What does it cost to start using AI in an electrical business?",
 """<p>Workshop AI's Claude for Owners starts at A$1,500 and Claude for Business at A$2,500, both fixed price. Custom builds, such as a variations and claims register connected to your job system, are scoped and quoted as a fixed-price project, and most first builds land between A$5,000 and A$20,000. All prices exclude GST.</p>"""),
],
},

# ============================================================== Construction
{
"slug": "ai-for-construction",
"short": "Construction and building",
"audience": "builders and construction companies",
"title": "AI for builders and construction firms, Melbourne | Workshop AI",
"description": ("How Victorian builders use AI to search job files, draft variations, RFIs and site reports, keep SWMS current and prepare security of payment claims."),
"eyebrow": "AI for builders and construction",
"h1": "AI for builders and construction companies",
"lede": ("For builders and construction companies, AI is best at the document load: finding what was "
         "agreed across job folders, drafting variations, RFIs and site reports, keeping SWMS current, and "
         "getting payment claims and schedules out on time. Site decisions, prices and sign-offs stay "
         "with your people."),
"sections": [
("where-time-goes", "Where the time goes", "Five document jobs AI handles well in construction", f"""
<ul>
<li><strong>Finding what was agreed.</strong> Drawings, RFIs, variations, contracts and emails sit across folders and inboxes. AI can answer "what did we agree about the window change on that job?" and point to the document it came from.</li>
<li><strong>Variations.</strong> For domestic work in Victoria, a variation generally has to be {L(CAV_VARIATIONS, 'agreed in writing')} on a variation notice, with the new price and completion date, before the work is done. AI drafts the notice from site notes, and a register shows which variations are still waiting on a price or a signature before anyone starts.</li>
<li><strong>Payment claims and schedules.</strong> Whether you're claiming or receiving claims, the {L(SOP_OVERVIEW, 'security of payment')} timeframes are tight. AI can draft claims in the required form and list every claim you've received with the date its payment schedule is due.</li>
<li><strong>Site diaries, RFIs and defects.</strong> A supervisor's voice note and photos become a diary entry, an RFI or a defect item, filed against the job. Defect lists are tracked to close-out, which often decides when you get paid.</li>
<li><strong>Tenders.</strong> AI reads tender documents for scope gaps, special conditions, insurance requirements and deadlines, so they're in front of you when you price.</li>
</ul>
"""),
("rules", "The rules AI helps you keep", "Variations, payment claims and SWMS", f"""
<h3>Security of payment</h3>
<p>Victoria's security of payment scheme covers most construction contracts, including subcontracts, but not a builder's contract with a home owner. A {L(SOP_CLAIM, 'payment claim')} must identify the work, state the amount and say it's made under the Building and Construction Industry Security of Payment Act 2002. Since {L(SOP_CHANGES, '15 April 2026')}, claims are monthly, served from the last day of the month, and can be made for up to six months after practical completion.</p>
<p>If you receive a claim, a {L(SOP_RESPOND, 'payment schedule')} is due within 10 business days, or you become liable for the full amount. An AI register of incoming claims with their deadlines is cheap insurance.</p>
<h3>Domestic building contracts</h3>
<p>Changes to Victoria's domestic building contract laws, including a single variation process, were {L(CAV_NEW_LAWS, 'passed in 2025')}, with the start date set by the government. AI-drafted templates are easy to update when the rules change, provided someone owns that job. Check Consumer Affairs Victoria for when the new rules apply.</p>
<h3>SWMS</h3>
<p>Under Victoria's OHS Regulations, a Safe Work Method Statement must be prepared {L(WORKSAFE_SWMS, 'before high-risk construction work starts')}, such as work with a risk of falling more than two metres, trenches deeper than 1.5 metres, demolition or work involving asbestos. It must be kept for the duration of the work and reviewed when the work changes or after an incident.</p>
<p>AI can draft a SWMS from your templates and the job details, and flag when a change on site means one needs reviewing. The hazard assessment, and the consultation with the workers involved, stay with your people.</p>
<p>This is general information, not legal advice.</p>
"""),
("first-project", "A sensible first project", "Ask the job", """
<div class="card">
<p>Pick one live project. Give AI read-only access to its folders and the project inbox. Your supervisors and office team can then ask questions in plain English, such as "what's outstanding from the last site meeting?" or "which variations aren't signed yet?", and get answers that link to the source document.</p>
<p>It works best when job files are organised consistently, and setting that up is often half the value. Once one project works, the same setup rolls out to the next.</p>
</div>
"""),
("software", "Systems", "Works with the construction software you already run", """
<p>Software sold to Australian builders includes Buildxact, Databuild and Procore, and Simpro is built for trade contractors. Buildxact covers estimating, variations and invoicing for residential builders, and Procore is aimed at head contractors and subcontractors. AI connects these to your email, folders and accounts rather than replacing them.</p>
"""),
],
"faqs": [
("variation-notice", "Can AI write a variation notice?",
 f"""<p>It can draft one from site notes in seconds, with the description, price and change to the completion date. For domestic work the variation generally has to be {L(CAV_VARIATIONS, 'agreed in writing before the work is done')}, so the builder checks the draft and the owner signs it first.</p>"""),
("sop-claims-ai", "Can AI prepare our security of payment claims?",
 f"""<p>Yes, as drafts. AI can prepare each month's claim from your job data with the {L(SOP_CLAIM, 'required wording')} and keep a register of claims you receive, with the 10-business-day deadline for each payment schedule. Check every claim and schedule before it's served. This is general information, not legal advice.</p>"""),
("swms-changes", "Can AI keep our SWMS up to date when the work changes?",
 f"""<p>It can flag when it should happen. If site notes or a variation show the work has changed, AI can mark the affected SWMS for review and draft the changes. {L(WORKSAFE_SWMS, 'WorkSafe Victoria')} requires a SWMS to be reviewed when the work changes, and the review itself needs the people who know the site.</p>"""),
("job-folders", "Can AI find things across our job folders and emails?",
 """<p>Yes, and it's often the biggest win for builders. With read-only access to a project's folders and inbox, AI can answer questions and link to the drawing, RFI or email the answer came from. It works much better when files are named and filed consistently.</p>"""),
("construction-cost", "What does it cost to start using AI in a construction business?",
 """<p>Workshop AI's Claude for Owners starts at A$1,500 and Claude for Business at A$2,500, both fixed price. Discovery, which maps how the business really runs before anything is built, is A$3,600. Custom builds are scoped and quoted as a fixed-price project, and most first builds land between A$5,000 and A$20,000. All prices exclude GST.</p>"""),
],
},

# ============================================================== Logistics
{
"slug": "ai-for-logistics",
"short": "Logistics and transport",
"audience": "logistics, freight, transport and warehousing businesses",
"title": "AI for logistics and transport firms, Melbourne | Workshop AI",
"description": ("How transport, freight and warehousing businesses use AI for run sheet costing, driver pay, manifests into bookings, shared inboxes and reports. Real examples."),
"eyebrow": "AI for logistics and transport",
"h1": "AI for logistics and transport businesses",
"lede": ("In transport and logistics, AI is strongest on the paperwork and messages around the freight: "
         "costing run sheets and working out driver and subcontractor pay, turning emailed manifests into "
         "bookings and bills, keeping a shared inbox under control, and getting reports out of systems that "
         "won't send them on their own. Routing and dispatch decisions are better left to dedicated software "
         "and your people."),
"sections": [
("what-we-have-built", "Real work", "What we've built for transport businesses", """
<ul>
<li><strong>Run sheets into driver and subcontractor pay.</strong> For a container transport and warehousing business in Melbourne's west, driver run sheets are costed each week against the business's own rate card and rules. Subcontractor pay is worked out, jobs that don't fit a rule are listed on a review page for a person, and the bills are prepared for the accounting system. The rules are the business's own, written down with the person who used to hold them in their head.</li>
<li><strong>Manifests into bookings and bills.</strong> For a Melbourne distribution business, customer manifests arrive by email in each customer's own layout. Each is read, priced by pallet and carton from that customer's rates, and turned into billing lines and a customer email. Anything that can't be checked against the manifest is held for a person.</li>
<li><strong>A shared inbox with an owner for every email.</strong> A transport inbox handled by several people needs a record of who picked up what. An end-of-day sweep lists what is still unanswered, so nothing waits overnight unnoticed.</li>
</ul>
<p>These are bounded agents: one job each, with a person approving anything that pays someone or goes to a customer. See <a href="/ai-agents/">how we build agents</a>.</p>
"""),
("where-time-goes", "Where the time goes", "Five more office jobs AI handles well in logistics", f"""
<ul>
<li><strong>Bookings from email.</strong> Booking requests arrive as emails, spreadsheets and PDFs. AI reads them, sets up the booking in your transport management system for a person to confirm, and asks the customer for anything missing.</li>
<li><strong>Proof of delivery against invoices.</strong> AI checks that every delivered job has a POD attached and that the invoice matches what was delivered, then lists the exceptions for a person to chase.</li>
<li><strong>Surcharges.</strong> Waiting time, detention, tail lifts, futile pick-ups and redeliveries are {L(CARIO_SURCHARGES, 'common freight surcharges')}, and they're easy to miss. AI can read driver notes and POD comments and flag jobs where a surcharge should have been billed.</li>
<li><strong>Customer updates.</strong> Same-day changes, delays and failed deliveries mean a stream of messages. AI drafts them from the job status in your tone, and a person sends or approves.</li>
<li><strong>Reporting.</strong> Late and failed deliveries by customer, lane and reason, written up in plain English each week rather than assembled by hand.</li>
</ul>
"""),
("cor", "Chain of Responsibility", "Records AI can keep in order", f"""
<p>The Heavy Vehicle National Law {L(NTC_HVNL, 'applies in Victoria')}, and the amended law {L(NHVR_LAW, 'started on 1 August 2026')}, including updated fatigue rules and simpler work diary record-keeping. Under Chain of Responsibility, parties such as employers, operators, schedulers, consignors, loaders and unloaders each have a {L(NHVR_PRIMARY, 'primary duty')} to ensure the safety of their transport activities so far as is reasonably practicable. That duty can't be handed to anyone else, including software.</p>
<p>What AI can do is keep the records behind it complete. Fatigue records, such as work diaries for work 100 kilometres or more from base and local records such as daily run sheets, must be {L(NHVR_RECORDS, 'kept for three years')}, and the NHVR expects all work records to be {L(NHVR_FALSE, 'truthful, factual and complete')}. AI can check run sheets and records for gaps and inconsistencies every day and list them for a person to resolve.</p>
<p>For dangerous goods, the {L(ADG_VIC, 'ADG Code applies in Victoria')} under regulations administered by WorkSafe Victoria. AI can check transport documents against your checklist before the load leaves. It doesn't replace your dangerous goods training or your responsibility.</p>
<p>This is general information, not legal advice.</p>
"""),
("container-transport", "Wharf cartage and 3PL", "Container transport and warehousing", """
<p>Container carriers work to terminal time slots, free-time windows and empty returns, with penalties when a slot is missed or a box sits too long. Much of that work still runs on people watching screens and inboxes at night and on weekends.</p>
<p>AI is useful around the booking systems: reading delivery requests and notes, checking which containers are ready, preparing the next day's slot plan for a person to book, and sending the end-of-shift report. For a 3PL, the same approach covers receipts, orders and storage charges that arrive as emails and spreadsheets.</p>
"""),
("first-project", "A sensible first project", "Cost one week of run sheets", """
<div class="card">
<p>Take one past week of run sheets and your rate card. Write the pay and charge rules down with the person who knows them, have AI cost the week, and compare the result with what was actually paid and billed.</p>
<p>It uses data you already have, the answer is in dollars, and the differences show you where the rules are unclear. Finding unbilled surcharges, such as waiting time and futile pick-ups, works the same way.</p>
</div>
"""),
("software", "Systems", "Works with the transport software you already run", """
<p>Systems sold to Australian transport and logistics businesses include CartonCloud, MachShip, Transvirtual, FreightTracker and Teletrac Navman, usually alongside Xero or MYOB for accounts and Microsoft 365 for email. AI reads from and writes to these where they allow it, and connects them to the inboxes where the work actually arrives.</p>
<p>Many transport systems are older and have no open way in. That doesn't stop the work. Where there's no connection, we use the reports, exports and emails the system already produces, and keep everything inside your own Microsoft 365 or Google account.</p>
<p>Based in the west? Workshop AI is in Hobsons Bay, next to the western freight precincts. See <a href="/ai-in-melbournes-west/">AI help in Melbourne's west</a>.</p>
"""),
],
"faqs": [
("run-sheet-costing", "Can AI cost driver run sheets and work out subcontractor pay?",
 """<p>Yes. This is work we've built. The pay and charge rules are written down with the person who knows them, each run sheet is costed against those rules, and anything that doesn't fit is listed for a person to review before anyone is paid. Start with one past week and compare the result with what was actually paid.</p>"""),
("tms-no-api", "Our transport system has no API. Can AI still help?",
 """<p>Usually, yes. AI can work from the reports and exports your system already produces and from the emails it sends, and can schedule reports the system won't schedule itself. It's slower to set up than a direct connection, and it needs checks that tell you when a report fails to arrive.</p>"""),
("shared-inbox", "Can AI manage a shared transport inbox?",
 """<p>It can keep it accountable. AI can sort incoming email by type, show who has picked up what, and list anything still unanswered at the end of the day. Replies that commit the business, such as prices or delivery times, should still be written or approved by a person.</p>"""),
("route-planning", "Can AI plan our routes?",
 """<p>That's usually a job for dedicated routing and dispatch software, which is built for it. AI is more useful around it: reading bookings in, updating customers, checking PODs and reporting on what went wrong.</p>"""),
("bookings-into-tms", "Can AI read booking emails into our transport management system?",
 """<p>If your system has an API or an import, usually yes. AI reads the email or attachment, builds the booking and a person confirms it. Start with one customer's bookings, measure the accuracy, then widen it.</p>"""),
("cor-ai", "Can AI help with Chain of Responsibility?",
 f"""<p>It can help with the records, not the duty. AI can check fatigue records and run sheets for gaps, keep documents complete and flag inconsistencies, but the {L(NHVR_PRIMARY, 'primary duty')} stays with each party in the chain and can't be delegated.</p>"""),
("unbilled-surcharges", "Can AI find surcharges we forgot to bill?",
 """<p>Yes, and it's a good first project. AI compares driver notes and POD comments with invoices and lists jobs where waiting time, tail lifts, futile pick-ups or redeliveries were recorded but not charged.</p>"""),
("logistics-cost", "What does it cost to start using AI in a logistics business?",
 """<p>Workshop AI's Claude for Owners starts at A$1,500 and Claude for Business at A$2,500, both fixed price. Custom builds, such as run sheet costing or a manifest reader connected to your systems, are scoped and quoted as a fixed-price project, and most first builds land between A$5,000 and A$20,000. All prices exclude GST.</p>"""),
],
},

# ============================================================== Melbourne's west
{
"slug": "ai-in-melbournes-west",
"short": "Melbourne's west",
"audience": "trade, industrial and logistics businesses in Melbourne's western suburbs",
"title": "AI consultant, Melbourne's west and Hobsons Bay | Workshop AI",
"description": ("Workshop AI is based in Hobsons Bay and works with trade, industrial and logistics businesses across Melbourne's west, from Williamstown to Werribee."),
"eyebrow": "Local to Melbourne's west",
"h1": "AI help for businesses in Melbourne's west",
"lede": ("Workshop AI is based in Hobsons Bay. We work with trade, industrial and logistics businesses, and "
         "meet in person anywhere across Melbourne's west, from Williamstown, Newport and Altona to Brooklyn, Derrimut, "
         "Laverton North, Truganina, Sunshine, Footscray and Werribee."),
"sections": [
("why-the-west", "Why the west", "A region built on trades, making things and moving freight", f"""
<p>The west's economy looks different from the rest of Melbourne, and so does its office work.</p>
<ul>
<li>Hobsons Bay alone has {L(ECON_HB, '8,709 local businesses and about 47,000 local jobs')}. Its largest employers are {L(ECON_HB_JOBS, 'construction, manufacturing, and transport, postal and warehousing')}, and transport, postal and warehousing employs about 11 per cent of local workers, more than twice the Victorian share.</li>
<li>The Western Industrial Precinct is {L(VIC_WIP, "one of Melbourne's largest state-significant industrial precincts")} and a centre for logistics, with major precincts at Derrimut, Brooklyn and Altona North, and Truganina emerging.</li>
<li>The {L(POM, 'Port of Melbourne')} handles more than a third of Australia's container trade, and the {L(WGT, 'West Gate Tunnel')}, open since December 2025, has changed how trucks reach it.</li>
</ul>
<p>That means a lot of businesses whose office runs on work orders, job sheets, compliance records, bookings and PODs. That's the work AI is good at.</p>
"""),
("what-we-do", "What we do here", "Hands-on, in person, close by", """
<p>Being local matters for this kind of work. The first conversation can be at your place, with the people who do the admin, or by video. Once we're working together, we sit with the office team, watch how a job moves from the first email to the final invoice, and find the steps that eat the hours.</p>
<p>From there, the work depends on the business:</p>
<ul>
<li>Trades: <a href="/ai-for-hvac/">HVAC and refrigeration</a>, <a href="/ai-for-plumbing/">plumbing and gas</a>, <a href="/ai-for-electrical/">electrical</a> and <a href="/ai-for-construction/">construction</a>.</li>
<li>Freight and warehousing: <a href="/ai-for-logistics/">logistics and transport</a>.</li>
<li>Manufacturers and wholesalers: quotes from specifications, purchase orders, supplier documents and quality records.</li>
</ul>
"""),
("suburbs", "Where we visit", "Suburbs across the west", """
<div class="table-scroll"><table class="facts">
<tr><th scope="row">Hobsons Bay</th><td>Williamstown, Newport, Spotswood, South Kingsville, Altona, Altona North, Altona Meadows, Seaholme, and parts of Laverton and Brooklyn</td></tr>
<tr><th scope="row">Wyndham</th><td>Laverton North, Truganina (shared with Melton), Point Cook, Hoppers Crossing and Werribee</td></tr>
<tr><th scope="row">Brimbank</th><td>Sunshine, Derrimut, Deer Park and Ardeer</td></tr>
<tr><th scope="row">Maribyrnong</th><td>Footscray, Yarraville, Seddon, West Footscray and Braybrook</td></tr>
</table></div>
<p>We also visit businesses anywhere else around Melbourne, and work remotely anywhere in Australia.</p>
"""),
("local-help", "Local help worth knowing", "Free and low-cost support in the west", f"""
<ul>
<li><strong>Digital Solutions.</strong> The Australian Government's {L(ASBAS, 'Digital Solutions program')}, delivered in Victoria by Melbourne Innovation Centre, offers businesses with fewer than 20 staff free workshops and up to five hours of low-cost one-to-one advice, including on AI.</li>
<li><strong>Council business programs.</strong> Hobsons Bay City Council runs {L(HB_BUSINESS, 'business workshops and events')}, which have included an introduction to AI for business. Wyndham City offers {L(WYNDHAM_IGNITE, 'free IGNITE mentoring')} for local businesses.</li>
<li><strong>LeadWest.</strong> {L(LEADWEST, 'LeadWest')} is the alliance of Brimbank, Hobsons Bay, Maribyrnong, Melton and Wyndham councils working on the region's economy.</li>
</ul>
<p>If one of these is the right first step for you, we'll say so.</p>
"""),
],
"faqs": [
("local-consultant", "Is there an AI consultant near Altona or Williamstown?",
 """<p>Yes. Workshop AI is based in Hobsons Bay, close to Altona, Williamstown, Newport and the western industrial areas, and works with trade, industrial and logistics businesses across Melbourne's west.</p>"""),
("in-person", "Do you visit businesses in person?",
 """<p>Yes. We visit businesses anywhere around Melbourne, and the west is home ground. We can meet on site, with the people who do the admin, or by video.</p>"""),
("free-help-west", "Is there free or low-cost AI help for small businesses in the west?",
 f"""<p>Some. The {L(ASBAS, 'Digital Solutions program')} offers businesses with fewer than 20 staff free workshops and up to five hours of low-cost advice, delivered in Victoria by Melbourne Innovation Centre. Local councils, including {L(HB_BUSINESS, 'Hobsons Bay')}, also run business workshops.</p>"""),
("west-businesses", "What kinds of businesses in the west does Workshop AI work with?",
 """<p>Trade, construction, industrial and logistics businesses, typically with about 10 to 30 staff, where the office work is growing faster than the team can keep up with: work orders, quotes, compliance records, bookings and invoices.</p>"""),
],
},

# ============================================================== Simpro
{
"slug": "simpro-ai",
"short": "Simpro and AI",
"audience": "trade businesses that run Simpro",
"reviewed": "2026-12-18",
"reviewed_human": "18 December 2026",
"checked": "October and November 2026",
"title": "AI with Simpro: Claude, ChatGPT and Simpro's own AI | Workshop AI",
"description": ("How to connect ChatGPT and Claude to Simpro, step by step, plus Simpro's own AI (Lightning, JustAsk, JustDo), its API and how to start safely."),
"eyebrow": "Simpro and AI",
"h1": "Using AI with Simpro",
"lede": ("Yes, AI can work with your Simpro data. Simpro has an open API, its own AI in the Lightning "
         "platform, and third-party connectors that let tools such as Claude and ChatGPT read it, and "
         "sometimes write to it. The right route depends on what you want to ask, what you want "
         "automated and what you want to spend. Here's a plain guide from a Melbourne team that has built "
         "on Simpro."),
"section_faqs": ["connect-chatgpt"],   # also listed as a question in the FAQPage structured data
"sections": [
("connect-chatgpt", "Step by step", "How to connect ChatGPT to Simpro", f"""
<p>ChatGPT connects to Simpro through an MCP server, the standard way AI assistants use other software. Simpro doesn't offer an official Simpro MCP server yet, so you use a third-party connector that signs in to your Simpro build and gives ChatGPT a web address to talk to. Choose the connector first, because it decides what ChatGPT can see and change: {L(TUGGER_BLOG, 'Tugger gives AI read-only access')} to a synced copy of your data, which suits questions and reports, while the Simpro actions {L(ZAPIER_MCP, 'Zapier MCP')} lists mostly create records, such as service jobs, quotes and customers.</p>
<div class="pair">
<div class="card">
<h3>In ChatGPT</h3>
<ol>
<li>Set up the connector and copy its MCP server URL.</li>
<li>Check your plan. {L(OPENAI_DEV_MODE, 'OpenAI lists developer mode')} for Plus, Pro, Business, Enterprise and Education accounts on the web. In a Business, Enterprise or Edu workspace, {L(OPENAI_MCP_APPS, 'only an admin or owner')} can turn it on.</li>
<li>In ChatGPT's settings, open Apps and choose Create. Paste the MCP server URL, pick how it signs in, click Scan Tools, then Create.</li>
<li>Start a new chat, choose the app from the tools menu or mention it by name, and ask a read-only question first.</li>
<li>Check each change before you confirm it. ChatGPT asks for confirmation based on the app's permissions.</li>
</ol>
</div>
<div class="card">
<h3>In Claude</h3>
<ol>
<li>Set up the same connector and copy its MCP server URL.</li>
<li>{L(CLAUDE_CONNECTORS, 'Custom connectors')} work on every Claude plan, including one on the Free plan. On Team and Enterprise, an Owner adds the connector in Organization settings, then each person connects with their own login.</li>
<li>On your own plan, go to Customize, then Connectors, and click Add custom connector.</li>
<li>Paste the MCP server URL, choose the sign-in settings, click Add, then Connect.</li>
<li>Ask a read-only question first, such as which jobs are sitting in Complete but not yet invoiced.</li>
</ol>
</div>
</div>
<p class="note">Give the connector its own Simpro credentials, start read-only and keep a person approving anything it creates. Each Zapier MCP tool call uses two tasks from your {L(ZAPIER_MCP, 'Zapier plan')}, so check your usage in the first few weeks.</p>
"""),
("three-routes", "Three routes", "How AI connects to Simpro", f"""
<h3>1. Simpro's own AI</h3>
<p>Simpro launched {L(SIMPRO_LIGHTNING_PR, 'Lightning')} in May 2026, describing it as an AI-native operating platform. Its AI, called Cooper, comes with four agents (FieldReady, JobReady, JobScribe and JobBrief), and {L(SIMPRO_LIGHTNING, 'JustAsk')} answers plain-English questions about things like technician margins, overdue invoices and customer history. A {L(SIMPRO_RAIN_PR, 'July 2026 release')} added an AI scheduler and expanded JustAsk. At launch, Lightning was priced as an extra 15 per cent on existing contracts, rising to 25 per cent after 31 May 2026.</p>
<p>In November 2026 Simpro added {L(SIMPRO_JUSTDO, 'JustDo')}, an AI office agent inside Simpro Lightning. You type or say what needs doing, or attach an email, photo, PDF or spreadsheet, and it prepares the job, customer or quote for your team to review and approve. Nothing is saved until someone approves it, and it {L(SIMPRO_JUSTDO_WEBINAR, "works within each user's existing permissions")}. Early Access opened on 9 November 2026, with general access rolling out after that, and {L(ITBRIEF_JUSTDO, 'IT Brief reports')} it runs on credits.</p>
<p><strong>Good for:</strong> questions and tasks inside Simpro, with nothing to connect. <strong>Limit:</strong> it works inside Simpro. JustDo can read an email you hand it, but Simpro's AI doesn't watch your inbox, your accounts or your shared drive.</p>
<h3>2. Ready-made connectors</h3>
<p>{L(ZAPIER_SIMPRO, 'Zapier')} connects to Simpro with triggers such as new or updated jobs and quotes, and actions such as creating a service job or quote, and {L(ZAPIER_SIMPRO_PARTNER, 'Simpro charges nothing')} for the Zapier connection. Several services also offer MCP connectors, the standard way AI assistants such as Claude and ChatGPT use other software: {L(ZAPIER_MCP, 'Zapier MCP')}, {L(VIASOCKET_MCP, 'viaSocket')} and {L(TUGGER, 'Tugger')}, which is listed on the Simpro Marketplace and {L(TUGGER_BLOG, 'gives AI read-only access')} to a synced copy of your data.</p>
<p><strong>Good for:</strong> quick wins and simple automations. <strong>Limit:</strong> you're bound by what each connector exposes, and some connect with write access by default.</p>
<h3>3. A custom build on the API</h3>
<p>Simpro's {L(SIMPRO_API_DOCS, 'REST API')} can view, create and modify records across customers, sites, jobs, cost centres, recurring jobs, quotes, invoices, schedules, stock, purchase orders and assets, and it can send webhooks when a job changes stage. Simpro's {L(SIMPRO_PRICING, 'Australian pricing page')} lists Open API on the base plan. Simpro doesn't offer one-on-one API support, and points people to its forum or a partner.</p>
<p><strong>Good for:</strong> joining Simpro to email, Xero and documents, branded reporting, and agents that do a defined job. <strong>Limit:</strong> it needs building and looking after.</p>
"""),
("what-to-ask", "Once it's connected", "Questions worth asking your Simpro data", f"""
<ul>
<li>"What's sitting in Complete but not yet invoiced, and for how long?" Simpro's {L(SIMPRO_STAGES, 'job stages')} run Pending, Progress, Complete, Invoiced and Archived, and Complete means the work is done and waiting to be invoiced.</li>
<li>"Which quotes in Open or Progress haven't been followed up in a fortnight?" ({L(SIMPRO_QUOTES, 'Quote stages')} run Open, Progress, Complete, Approved and Closed or Archived.)</li>
<li>"Which recurring jobs fall due next month, and which maintenance customers don't have one set up?"</li>
<li>"Which cost centres on this project are running over?"</li>
<li>"Draft this month's maintenance report for this customer, in our branding."</li>
</ul>
"""),
("safely", "Start safely", "Read-only first, then earn the right to write", f"""
<ul>
<li><strong>Start read-only.</strong> Let AI look before it's allowed to change anything. Add write access one action at a time, with a person approving.</li>
<li><strong>Treat API keys like master keys.</strong> Simpro's {L(SIMPRO_AUTH, 'developer documentation')} describes an API key as a single access token that never expires. Give each integration its own credentials, limit who holds them, and remove them when they're no longer needed.</li>
<li><strong>Mind the limits.</strong> The API returns {L(SIMPRO_PAGING, 'at most 250 records per request')} and {L(SIMPRO_LIMITS, 'rejects bursts above 10 requests a second')} to one build, so well-built integrations page through data patiently.</li>
<li><strong>Keep a person on the trigger.</strong> Anything sent to a customer, any price and any job created should have a person approving it until the results have earned trust.</li>
</ul>
"""),
("example", "Client example", "Mattick Air: monthly reports from live Simpro data", """
<div class="card">
<p><strong>Mattick Air</strong> is a Melbourne commercial air conditioning business that runs Simpro. Workshop AI built branded monthly reports for Mattick Air's own customers, produced from live Simpro data, and an agent that reads every emailed work order and lands the job ready to go, with a person staying on the trigger.</p>
</div>
"""),
],
"faqs": [
("claude-connect-simpro", "Can Claude or ChatGPT connect directly to Simpro?",
 f"""<p>Yes, through a connector. Third-party MCP connectors from services such as {L(ZAPIER_MCP, 'Zapier')}, {L(VIASOCKET_MCP, 'viaSocket')} and {L(TUGGER, 'Tugger')} let Claude and ChatGPT read Simpro data, and some can also create or update records. A custom connection built on Simpro's API gives you full control over what the AI can see and do.</p>"""),
("need-lightning", "Do we need Simpro Lightning to use AI?",
 f"""<p>No. {L(SIMPRO_LIGHTNING_PR, 'Lightning')} is Simpro's own route, built in and priced as a percentage on top of your contract. Connectors and custom builds work through Simpro's API instead. Many businesses will use both: Simpro's AI inside Simpro, and a connected assistant for work that spans email, accounts and documents.</p>"""),
("official-mcp", "Is there an official Simpro MCP server?",
 """<p>We haven't found one from Simpro itself as of November 2026. The MCP connectors available come from third parties, including independent open-source projects. Check what each one can read and write before you connect it. The steps to connect one are under <a href="#connect-chatgpt">How to connect ChatGPT to Simpro</a>.</p>"""),
("simpro-justdo", "What is Simpro JustDo?",
 f"""<p>{L(SIMPRO_JUSTDO_BLOG, 'JustDo')} is Simpro's AI office agent inside Simpro Lightning, introduced in November 2026. Your team tells it what needs doing, or hands it an email, photo or spreadsheet, and it drafts the job, customer or quote for a person to check. It's built for the re-keying work in the office. A connected assistant such as Claude covers the work that spans email, accounts and documents.</p>"""),
("ai-create-jobs", "Can AI create jobs and quotes in Simpro?",
 f"""<p>Yes. Simpro's own {L(SIMPRO_JUSTDO, 'JustDo')} drafts jobs and quotes for a person to approve, and the {L(SIMPRO_API_FAQ, 'API')} and connectors such as {L(ZAPIER_SIMPRO, 'Zapier')} can create them too. Start with AI preparing them for a person to approve, and only let it act on its own once you trust the results.</p>"""),
("simpro-ai-cost", "What does it cost to connect AI to Simpro?",
 """<p>It depends on the route. Simpro's Lightning is priced as a percentage of your Simpro contract, ready-made connectors charge their own subscriptions or usage fees, and a custom build costs what it takes to build and run. With Workshop AI, custom builds are scoped and quoted as a fixed-price project (most first builds land between A$5,000 and A$20,000), excluding GST.</p>"""),
],
},

# ============================================================== ServiceM8
{
"slug": "servicem8-ai",
"short": "ServiceM8 and AI",
"audience": "trade businesses that run ServiceM8",
"reviewed": "2026-11-20",
"reviewed_human": "20 November 2026",
"checked": "November 2026",
"title": "AI with ServiceM8: its own AI, Claude and ChatGPT | Workshop AI",
"description": ("Can AI work with your ServiceM8 data? Yes. A plain guide to ServiceM8's own AI, its official connector for Claude and ChatGPT, the API and how to start safely."),
"eyebrow": "ServiceM8 and AI",
"h1": "Using AI with ServiceM8",
"lede": ("Yes, AI can work with your ServiceM8 data, and ServiceM8 makes it easier than most. It has AI "
         "built in, its own connector that plugs straight into Claude and ChatGPT, and an open API for "
         "anything custom. The catch is that the connector can do more than read, including sending "
         "messages to your customers, so it needs setting up with care. Here's a plain guide from a "
         "Melbourne team that sets up AI for trade businesses."),
"sections": [
("three-routes", "Three routes", "How AI connects to ServiceM8", f"""
<h3>1. ServiceM8's own AI</h3>
<p>ServiceM8 has {L(SM8_AI, 'AI built into the app')}: a writing helper for emails, texts, quotes and invoice descriptions, AI quoting and an AI invoice generator. Its {L(SM8_UPDATE, 'September 2025 update')} added an Office Agent that handles routine admin such as chasing quotes, drafting replies and flagging overdue tasks, with you approving or declining what it suggests. The same update added a Phone Agent that answers business calls, and a Smart Report Helper that builds a custom report from a plain-English description.</p>
<p><strong>Good for:</strong> writing, quoting, calls and reports inside ServiceM8, with nothing to connect. <strong>Limit:</strong> it sees ServiceM8, not your inbox, your accounts or your shared drive.</p>
<h3>2. ServiceM8's own connector</h3>
<p>ServiceM8 runs its own MCP server, the standard way AI assistants such as Claude and ChatGPT use other software. You {L(SM8_MCP, 'add it as a connector')} at api.servicem8.com/mcp and sign in to ServiceM8, with no developer needed. It can search clients and jobs, read job details, diary notes and staff availability, and it can also create jobs from templates, schedule them, change job status and send job-linked emails and SMS. Third-party connectors also exist, including {L(ZAPIER_SM8_MCP, 'Zapier MCP')} and {L(VIASOCKET_SM8, 'viaSocket')}.</p>
<p><strong>Good for:</strong> asking questions and doing quick jobs from the AI tool you already use. <strong>Limit:</strong> the same connector can message your customers, so decide what it's allowed to do before you switch it on.</p>
<h3>3. A custom build on the API</h3>
<p>ServiceM8's {L(SM8_AUTH, 'REST API')} uses an API key, created under Settings, then API Keys, for a business's own integrations, and OAuth for add-ons sold to other businesses. It allows {L(SM8_LIMITS, '180 requests a minute and 20,000 a day')}, so integrations that sync a lot of history need to pace themselves.</p>
<p><strong>Good for:</strong> joining ServiceM8 to email, Xero and documents, and agents that run on a schedule rather than waiting to be asked. <strong>Limit:</strong> it needs building and looking after.</p>
"""),
("what-to-ask", "Once it's connected", "Questions worth asking your ServiceM8 data", f"""
<p>ServiceM8's four {L(SM8_STATUS, 'job statuses')} are Quote, Work Order, Completed and Unsuccessful, and Completed means the work is finished and the job is ready to invoice. The statuses can't be customised, so ServiceM8 uses {L(SM8_QUEUES, 'queues')} for jobs that are waiting on something.</p>
<ul>
<li>"Which jobs are Completed but not yet invoiced, and for how long?"</li>
<li>"Which jobs are still at Quote after a fortnight, and who were they for?"</li>
<li>"Which jobs have been sitting in a queue the longest, and what are they waiting on?"</li>
<li>"What did we mark Unsuccessful last quarter, and is there a pattern in why?"</li>
<li>"Draft a follow-up email for each quote older than 14 days, for me to check before anything is sent."</li>
</ul>
"""),
("safely", "Start safely", "Decide what it may do before you connect it", f"""
<ul>
<li><strong>Know what the connector can change.</strong> ServiceM8's {L(SM8_MCP, 'connector')} can change job status and send emails and SMS to customers. Your AI tool may ask before running these, depending on its settings, so check them before the first real request.</li>
<li><strong>On business plans, an owner goes first.</strong> On Claude's Team and Enterprise plans, an Owner adds ServiceM8 for the organisation before staff can connect their own accounts.</li>
<li><strong>Treat API keys like master keys.</strong> A private integration connects straight to your account with an {L(SM8_AUTH, 'API key')}. Give each integration its own key, limit who holds them, and remove them when they're no longer needed.</li>
<li><strong>Mind the limits.</strong> Past {L(SM8_LIMITS, '180 requests a minute or 20,000 a day')}, the API refuses requests, so well-built integrations pace themselves.</li>
<li><strong>Keep a person on the trigger.</strong> Anything sent to a customer, any price and any job created should have a person approving it until the results have earned trust.</li>
</ul>
"""),
("where-we-fit", "Where we fit", "The connection is quick. The set-up is the work.", """
<div class="card">
<p>Adding ServiceM8's connector is quick. The work is in deciding what it may do, writing the instructions your team will use, and joining ServiceM8 to the parts of the business it can't see, such as the inbox, Xero and shared files. Workshop AI sets that up, then builds on the API where the connector stops.</p>
</div>
"""),
],
"faqs": [
("claude-connect-servicem8", "Can Claude or ChatGPT connect directly to ServiceM8?",
 f"""<p>Yes. ServiceM8 runs its own {L(SM8_MCP, 'MCP connector')}, which you add to Claude as a custom connector or to ChatGPT, then sign in with your ServiceM8 account. Third-party connectors from {L(ZAPIER_SM8_MCP, 'Zapier')} and {L(VIASOCKET_SM8, 'viaSocket')} also work.</p>"""),
("official-mcp-servicem8", "Is there an official ServiceM8 MCP server?",
 f"""<p>Yes. ServiceM8 hosts its own, and announced it in its {L(SM8_UPDATE, 'September 2025 update')}. A separate {L(SM8_DEV_MCP, 'developer MCP server')} helps developers who are building ServiceM8 integrations search its API and documentation.</p>"""),
("servicem8-ai-messages", "Can AI send emails and texts to our customers from ServiceM8?",
 f"""<p>Yes, which is why it needs care. The official {L(SM8_MCP, 'connector')} can compose and send job-linked emails and SMS. Start with AI drafting and a person sending, and only let it send on its own once you trust the results.</p>"""),
("servicem8-own-ai", "Do we still need ServiceM8's own AI if we connect Claude or ChatGPT?",
 """<p>They do different jobs. ServiceM8's AI works inside ServiceM8, on its screens and its phone line. A connected assistant works across ServiceM8, your email, accounts and documents. Many businesses will use both.</p>"""),
("servicem8-ai-cost", "What does it cost to connect AI to ServiceM8?",
 """<p>It depends on the route. ServiceM8's own connector needs no developer, though your AI tool's plan has to allow connectors. Third-party connectors charge their own subscriptions or usage fees, and a custom build costs what it takes to build and run. With Workshop AI, setting Claude up for an owner starts at A$1,500, and custom builds are scoped and quoted as a fixed-price project (most first builds land between A$5,000 and A$20,000), excluding GST.</p>"""),
],
},

# ============================================================== Tradify
{
"slug": "tradify-ai",
"short": "Tradify and AI",
"audience": "trade businesses that run Tradify",
"reviewed": "2026-11-20",
"reviewed_human": "20 November 2026",
"checked": "November 2026",
"title": "AI with Tradify: SmartTools, Claude and ChatGPT | Workshop AI",
"description": ("Can AI work with your Tradify data? Partly. A plain guide to Tradify's SmartTools, the routes in through Xero, email and exports, and how to start safely."),
"eyebrow": "Tradify and AI",
"h1": "Using AI with Tradify",
"lede": ("Partly. Tradify has its own AI, called SmartTools, but we haven't found a public API, a Zapier "
         "app or an MCP connector for it, so tools such as Claude and ChatGPT can't plug straight in the "
         "way they can with some other job software. There are still useful routes in, through your "
         "accounting software, your inbox and Tradify's own exports. Here's a plain guide to what works "
         "today."),
"sections": [
("four-routes", "Four routes", "How AI can work with Tradify today", f"""
<h3>1. Tradify's own AI: SmartTools</h3>
<p>Tradify's {L(TRADIFY_SMART, 'SmartTools')} are two features. SmartRead pulls the details off a photo of a supplier bill, so costs land on the job without retyping. SmartWrite fixes spelling, grammar and formatting, writes descriptions from quote and invoice line items, and offers a friendly or professional tone.</p>
<p><strong>Good for:</strong> costs and customer-facing wording inside Tradify. <strong>Limit:</strong> they don't answer questions about the business or work across your other systems.</p>
<h3>2. Through your accounting software</h3>
<p>Tradify connects to {L(TRADIFY_ACCOUNTING, 'Xero, MYOB, QuickBooks Online and Sage')}, and its {L(XERO_APP_TRADIFY, 'Xero connection')} shares invoices in both directions. Xero publishes an {L(XERO_MCP, 'official MCP server')}, the standard way AI assistants such as Claude and ChatGPT use other software, so once invoices reach Xero, AI can read them there.</p>
<p><strong>Good for:</strong> money questions, such as who owes what and which invoices are overdue. <strong>Limit:</strong> Xero doesn't hold your schedule, job notes or quotes still in progress.</p>
<h3>3. Through your inbox</h3>
<p>Much of what happens around a Tradify job passes through email: customer enquiries, supplier bills and quote follow-ups. An AI assistant connected to your inbox can sort enquiries, draft replies and pull out bills to snap with SmartRead.</p>
<p><strong>Good for:</strong> the admin around Tradify. <strong>Limit:</strong> someone still enters or checks things in Tradify itself.</p>
<h3>4. Through exports</h3>
<p>Tradify can {L(TRADIFY_EXPORT, 'download reports and exports as CSV files')}. Drop an export into Claude or ChatGPT and ask questions of it.</p>
<p><strong>Good for:</strong> monthly reviews and one-off questions. <strong>Limit:</strong> it's a snapshot, not live, and someone has to run the export.</p>
"""),
("what-to-ask", "Once you're set up", "Questions worth asking", """
<ul>
<li><strong>Through Xero:</strong> "Which invoices are more than 30 days overdue, and who should I call first?"</li>
<li><strong>From an export:</strong> "Which customers have we done the most work for this year, and which have gone quiet?"</li>
<li><strong>In your inbox:</strong> "Which enquiries from this week haven't had a reply yet?"</li>
<li><strong>In your inbox:</strong> "Draft a polite follow-up for each quote I sent more than a fortnight ago, for me to check before anything is sent."</li>
</ul>
"""),
("safely", "Start safely", "Keep each system the source of truth for its own data", f"""
<ul>
<li><strong>Start read-only.</strong> Xero's {L(XERO_MCP, 'MCP server')} can create and update invoices and contacts as well as read them. Choose read-only permissions where the connection allows, and add write access one action at a time.</li>
<li><strong>Watch the Xero sync.</strong> Logging back in to Xero from Tradify {L(TRADIFY_XERO, 're-imports customers, suppliers and price list items')}, and can overwrite details stored only in Tradify. If AI edits contacts in Xero, those edits can flow back into Tradify.</li>
<li><strong>Treat exports like customer lists.</strong> A CSV export holds customer details. Use AI tools in line with the {L(OAIC_AI, "OAIC's guidance on commercially available AI products")}, and delete files you no longer need.</li>
<li><strong>Keep a person on the trigger.</strong> Anything sent to a customer and any price should have a person approving it until the results have earned trust.</li>
</ul>
"""),
],
"faqs": [
("claude-connect-tradify", "Can Claude or ChatGPT connect directly to Tradify?",
 """<p>Not directly, as far as we can find in November 2026. We haven't found a public API, a Zapier app or an MCP connector for Tradify. The practical routes are through Xero or another accounting connection, your inbox and CSV exports.</p>"""),
("tradify-api", "Does Tradify have an API?",
 f"""<p>Not a public one that we've found. Tradify connects to {L(TRADIFY_ACCOUNTING, 'accounting software')} instead. It's part of {L(TRADIFY_ACCESS, 'The Access Group')}, which agreed to acquire it in October 2024. We'll update this page if a public API arrives.</p>"""),
("tradify-smarttools", "What do Tradify's SmartTools do?",
 f"""<p>Two things. {L(TRADIFY_SMART, 'SmartRead')} captures costs from a photo of a supplier bill, and SmartWrite writes and tidies customer-facing text, including descriptions built from quote and invoice line items.</p>"""),
("tradify-switch", "Should we switch job software to get better AI?",
 """<p>Not for AI alone. Switching job software is a big project, and the routes above cover a lot. If you're already weighing a move for other reasons, add how each option connects to AI to your list. ServiceM8, for example, runs its own connector for Claude and ChatGPT: see <a href="/servicem8-ai/">using AI with ServiceM8</a>.</p>"""),
("tradify-ai-cost", "What does it cost to use AI with Tradify?",
 """<p>SmartTools come with Tradify, so check which of its plans include them. The inbox route needs an AI tool connected to your email. With Workshop AI, setting Claude up for an owner, connected to files, email and calendar, starts at A$1,500, and custom builds are scoped and quoted as a fixed-price project (most first builds land between A$5,000 and A$20,000), excluding GST.</p>"""),
],
},

# ============================================================== AroFlo
{
"slug": "aroflo-ai",
"short": "AroFlo and AI",
"audience": "trade businesses that run AroFlo",
"reviewed": "2026-11-20",
"reviewed_human": "20 November 2026",
"checked": "November 2026",
"title": "AI with AroFlo: Lightning, JustAsk and Claude | Workshop AI",
"description": ("Can AI work with your AroFlo data? Yes. A plain guide to AroFlo Lightning and JustAsk, the API and its limits, Claude and ChatGPT, and how to start safely."),
"eyebrow": "AroFlo and AI",
"h1": "Using AI with AroFlo",
"lede": ("Yes, AI can work with your AroFlo data. AroFlo is part of Simpro Group and now shares its AI, "
         "called Cooper, through AroFlo Lightning. It also has an open API, though its daily limits shape "
         "what you can build on it. Here's a plain guide from a Melbourne team that has built on Simpro "
         "Group's software."),
"sections": [
("three-routes", "Three routes", "How AI connects to AroFlo", f"""
<h3>1. AroFlo's own AI: Lightning</h3>
<p>AroFlo has been part of {L(SIMPRO_K1, 'Simpro Group')} since {L(AROFLO_2021, 'November 2021')}. In May 2026 Simpro Group launched {L(SIMPRO_LIGHTNING_PR, 'Lightning')} across its products, including AroFlo Lightning in Australia and New Zealand, with an AI called Cooper at the centre. {L(AROFLO_LIGHTNING, 'JustAsk')} answers plain-English questions about your business, such as {L(AROFLO_LIGHTNING_BLOG, 'which jobs are running over on labour')} or who owes you money.</p>
<p>AroFlo's {L(AROFLO_PRICING, 'pricing page')} lists JustAsk, FieldReady, JobReady, JobScribe and JobBrief among the AI features all plans include. AroFlo also added {L(AROFLO_REWRITE, 'AI Rewrite')} in February 2026, which can write an invoice description from the task. Its {L(AROFLO_RAIN, 'RAIN release')} lists Smart Import, which brings work orders and quote requests from emails and portals into AroFlo, though AroFlo says the timing may shift. {L(ITBRIEF_JUSTDO, 'IT Brief reported')} in November 2026 that Simpro Group's JustDo office agent, which drafts jobs and quotes for a person to approve, is rolling out to AroFlo Lightning customers too.</p>
<p><strong>Good for:</strong> questions and tasks inside AroFlo, with nothing to connect. <strong>Limit:</strong> it sees AroFlo, not your inbox, your accounts or your shared drive.</p>
<h3>2. Ready-made connectors</h3>
<p>AroFlo works with {L(ZAPIER_AROFLO, 'Zapier')}, for example to update a task's details and status from a mobile form. We haven't found an official AroFlo MCP connector for Claude or ChatGPT as of November 2026, though we've seen at least one small community-built one.</p>
<p><strong>Good for:</strong> simple automations between AroFlo and other apps. <strong>Limit:</strong> you're bound by what each connector exposes.</p>
<h3>3. A custom build on the API</h3>
<p>AroFlo's {L(AROFLO_API_DOCS, 'API')} uses HMAC-SHA512 signed requests and returns XML by default, or JSON on request. Its limits are tight: 1 request a second, 60 a minute and 2,000 a day. AroFlo {L(AROFLO_API_HELP, "doesn't offer coding support")} for the API, so you'll need a developer or a partner.</p>
<p><strong>Good for:</strong> joining AroFlo to email, Xero and documents, branded reporting, and agents that do a defined job. <strong>Limit:</strong> it needs building around the daily limit, and looking after.</p>
"""),
("what-to-ask", "Once it's connected", "Questions worth asking your AroFlo data", f"""
<p>In AroFlo, jobs are tasks. Setting a task to {L(AROFLO_COMPLETE, 'Completed')} means the work is done and it's ready for invoicing or archiving, and the {L(AROFLO_COMPLETED_LIST, 'Completed Tasks list')} shows closed tasks waiting to be invoiced. Quotes carry their own {L(AROFLO_QUOTE_STATUS, 'status and acceptance status')}.</p>
<ul>
<li>"Which tasks are Completed but not yet invoiced, and for how long?"</li>
<li>"Which approved quotes still have no acceptance recorded after a fortnight?"</li>
<li>"Which work orders came in by email this week that aren't in AroFlo yet?"</li>
<li>"Which tasks are running over on labour this month?"</li>
<li>"Draft this month's maintenance summary for this customer, in our branding."</li>
</ul>
"""),
("safely", "Start safely", "Read-only first, and design for the daily limit", f"""
<ul>
<li><strong>Start read-only.</strong> Let AI look before it's allowed to change anything. Add write access one action at a time, with a person approving.</li>
<li><strong>Guard the secret key.</strong> Generating a new key means {L(AROFLO_API_KEY, 'updating every integration')} that uses it, so share it with as few people as possible and keep a record of where it's used.</li>
<li><strong>Design for 2,000 calls a day.</strong> At {L(AROFLO_API_DOCS, '2,000 requests a day')}, a build can't ask AroFlo live every time someone has a question. Sync changes on a schedule, work from a copy, and spread large history pulls out.</li>
<li><strong>Keep a person on the trigger.</strong> Anything sent to a customer, any price and any task created should have a person approving it until the results have earned trust.</li>
</ul>
"""),
("example", "Related client work", "Mattick Air, on Simpro", """
<div class="card">
<p><strong>Mattick Air</strong> is a Melbourne commercial air conditioning business that runs Simpro, AroFlo's sister product. Workshop AI built branded monthly reports for Mattick Air's own customers from live Simpro data, and an agent that reads every emailed work order and lands the job ready to go, with a person staying on the trigger. AroFlo has its own API, but the same patterns apply.</p>
</div>
"""),
],
"faqs": [
("aroflo-simpro-same", "Is AroFlo the same as Simpro now?",
 f"""<p>No. Both belong to Simpro Group, which said at the time of the purchase that {L(SIMPRO_K1, 'the leadership teams would operate independently')}, and they remain separate products with separate APIs. Since May 2026 they share the same AI layer, {L(SIMPRO_LIGHTNING_PR, 'Lightning')}, and the same AI, Cooper. If you're comparing, see <a href="/simpro-ai/">using AI with Simpro</a>.</p>"""),
("claude-connect-aroflo", "Can Claude or ChatGPT connect directly to AroFlo?",
 """<p>Not through an official connector that we've found as of November 2026. A custom connection built on AroFlo's API gives you control over what the AI can see and do, within AroFlo's daily request limit.</p>"""),
("need-aroflo-lightning", "Do we need AroFlo Lightning to use AI?",
 f"""<p>No. Lightning is AroFlo's own route, and its {L(AROFLO_PRICING, 'pricing page')} lists JustAsk and several agents among the AI features in all plans. Connectors and custom builds work through the API instead. Many businesses will use both: AroFlo's AI inside AroFlo, and a connected assistant for work that spans email, accounts and documents.</p>"""),
("aroflo-api-limit", "Is 2,000 API calls a day enough?",
 f"""<p>It can be, if the build syncs changes on a schedule and works from a copy rather than calling AroFlo every time someone asks a question. Pulling years of history at once may need spreading over several days. The {L(AROFLO_API_DOCS, 'limits')} also cap requests at one a second.</p>"""),
("aroflo-ai-cost", "What does it cost to connect AI to AroFlo?",
 """<p>It depends on the route. AroFlo lists its Lightning features in its plans, ready-made connectors charge their own subscriptions or usage fees, and a custom build costs what it takes to build and run. With Workshop AI, custom builds are scoped and quoted as a fixed-price project (most first builds land between A$5,000 and A$20,000), excluding GST.</p>"""),
],
},


# ============================================================== Xero and AI
{
"slug": "xero-ai",
"checked": "December 2026",
"short": "Xero and AI",
"audience": "trade, construction and logistics businesses that run their accounts on Xero",
"title": "AI with Xero: JAX, Claude, ChatGPT and job costing | Workshop AI",
"description": ("Can AI work with your Xero data? Yes. A plain guide to Xero's JAX, the Claude connector, the ChatGPT plugin, Xero's MCP server and getting job costing out."),
"eyebrow": "Xero and AI",
"h1": "Using AI with Xero",
"lede": ("Yes, AI can work with your Xero data, and Xero now supports it officially. There are three routes: "
         "Xero's own assistant inside Xero, a connector that lets Claude or ChatGPT answer questions from your "
         "books, and a developer route for custom agents. Which one you need depends on whether you want "
         "answers, or work done."),
"sections": [
("three-routes", "The options", "Three ways AI reaches your Xero data", f"""
<ul>
<li><strong>JAX, inside Xero.</strong> JAX (Just Ask Xero) is {L(XERO_ANTHROPIC_PR, "Xero's own AI assistant")}. It works inside Xero on Xero's own tasks.</li>
<li><strong>The Xero connector for Claude, and the ChatGPT plugin.</strong> Xero's integration with Claude {L(XERO_CLAUDE_LIVE_PR, 'went live in May 2026')}, and its {L(XERO_CHATGPT_BLOG, 'ChatGPT plugin followed in September 2026')}. You {L(XERO_CLAUDE_HELP, 'connect Xero from inside Claude')} and ask questions in plain English. Xero says the Claude connector is {L(XERO_CLAUDE_PAGE, 'free to add and read-only at launch')}: it answers questions and can't change your books.</li>
<li><strong>Xero's MCP server, for custom agents.</strong> Xero runs an {L(XERO_REMOTE_MCP, 'official hosted MCP server')}, {L(XERO_REMOTE_MCP_GA, 'generally available since October 2026')}, which lets an AI agent read and write accounting data in an organisation that has approved it, using Xero's normal sign-in and permissions. This is the route for an agent that does work, not just answers.</li>
</ul>
<p>Products change quickly. Check the linked Xero pages for what each route can do today.</p>
"""),
("what-to-ask", "Once it's connected", "What a trade business should ask", """
<ul>
<li>Who owes us money, how old is it, and who should we chase this week?</li>
<li>Which supplier bills are due in the next fortnight, and can we cover them?</li>
<li>What did we spend on equipment hire last quarter, by supplier and by job?</li>
<li>Which jobs have costs coded to them but no invoice raised?</li>
<li>How does this month's wages bill compare with the same month last year?</li>
</ul>
<p>The answers are only as good as the coding. If bills and wages aren't tracked against jobs, AI can tell you what the business spent, but it can't tell you which job spent it.</p>
"""),
("job-costing", "The real prize", "Job costing and profitability from Xero", """
<p>Most owners we speak with want one thing from their accounts: to see what each job is really costing while it's still running. Xero holds the bills, the payroll and the invoices. The budget usually lives in a spreadsheet or a job system.</p>
<p>A bounded agent can bring the two together every week: read the costs from Xero, compare them with the budget, and report each job's position with the reasons. The figures come from Xero and your budget rules. AI explains them and flags what to check. See <a href="/ai-agents/">how we build agents</a> and <a href="/ai-for-project-contractors/">AI for project contractors</a>.</p>
<p>Getting there usually starts with tidying how costs are coded, using tracking categories or a job reference on every bill. That part isn't glamorous, and nothing else works without it.</p>
"""),
("safely", "Starting safely", "Four rules before you connect your books", """
<ul>
<li><strong>Start read-only.</strong> Let AI answer questions for a few weeks before anything is allowed to create or change a record.</li>
<li><strong>Use business accounts.</strong> Connect Xero to a business AI plan under a named person's login, not a shared or personal one.</li>
<li><strong>Keep a person on payments.</strong> AI can prepare a bill run or a batch of invoices. A person approves it.</li>
<li><strong>Tell your accountant or bookkeeper.</strong> They'll want to know what is connected, and they can help fix the coding.</li>
</ul>
"""),
],
"faqs": [
("xero-claude", "Can Claude read our Xero data?",
 f"""<p>Yes. Xero provides a connector for Claude that you {L(XERO_CLAUDE_HELP, 'turn on from inside Claude')}, then ask questions about your organisation in plain English. Xero describes it as {L(XERO_CLAUDE_PAGE, 'read-only at launch')}, so it can answer but can't change your books.</p>"""),
("xero-chatgpt", "Can ChatGPT read our Xero data?",
 f"""<p>Yes. Xero's {L(XERO_CHATGPT_BLOG, 'plugin for ChatGPT went live in September 2026')}, so Xero data can be used inside ChatGPT.</p>"""),
("xero-write", "Can AI create invoices or bills in Xero?",
 f"""<p>Through Xero's {L(XERO_REMOTE_MCP, 'official MCP server')}, an agent can read and write accounting data in an organisation that has approved it. We'd start any agent on drafts that a person approves, and keep payments with a person.</p>"""),
("xero-job-costing", "Can AI give us live job costing from Xero?",
 """<p>Yes, if costs are coded to jobs. AI reads bills, payroll and invoices from Xero, compares them with your budgets and reports each job every week. If costs aren't coded to jobs yet, that comes first.</p>"""),
("xero-jax-or-claude", "Should we use JAX, or connect Xero to Claude?",
 """<p>Both have a place. JAX is built into Xero for Xero's own tasks. Connecting Xero to Claude is useful when the answer needs more than your accounts: your emails, your job folders, your budget sheets and your job system alongside the numbers.</p>"""),
("xero-cost", "What does it cost to set this up?",
 """<p>Workshop AI's Claude for Owners is A$1,500 and Claude for Business is A$2,500, both fixed price, and both include connecting your everyday tools. Custom builds, such as weekly job costing from Xero, are quoted as a fixed-price project, and most first builds land between A$5,000 and A$20,000. All prices exclude GST.</p>"""),
],
},

# ============================================================== Microsoft 365 and AI
{
"slug": "microsoft-365-ai",
"checked": "December 2026",
"short": "Microsoft 365 and AI",
"audience": "trade, construction and logistics businesses that run on Microsoft 365 and Outlook",
"title": "Microsoft 365 and Outlook AI: Copilot and Claude | Workshop AI",
"description": ("How a business on Microsoft 365 uses AI: Copilot in Outlook and Excel, Claude connected to Outlook, OneDrive and SharePoint, and what IT has to approve."),
"eyebrow": "Microsoft 365 and AI",
"h1": "Using AI with Microsoft 365 and Outlook",
"lede": ("If your business runs on Outlook, Excel and a shared drive, you already have most of what AI needs. "
         "You have two main choices: Microsoft's own Copilot inside the Office apps, and an assistant such as "
         "Claude connected to your mail and files. Many businesses end up using both, for different jobs."),
"sections": [
("two-choices", "The options", "Copilot inside Office, or Claude connected to it", f"""
<ul>
<li><strong>Microsoft 365 Copilot.</strong> Copilot is Microsoft's assistant inside Outlook, Word, Excel and Teams. It suits work that starts and ends in those apps, such as summarising a long email thread or drafting a reply. It's licensed per person through your Microsoft plan.</li>
<li><strong>Claude with the Microsoft 365 connector.</strong> Claude's connector lets it {L(CLAUDE_M365_CONNECT, 'search and work with Outlook email and calendar, OneDrive, SharePoint and Teams')}, and is available on every Claude plan. It suits work that crosses systems, such as checking an email against a job folder, your accounts and your job system in one go.</li>
</ul>
<p>We set up whichever fits the job. Data stays inside your own Microsoft 365 account either way.</p>
"""),
("permissions", "Who can see what", "How access works with Claude", f"""
<p>Each person connects their own work account, and Claude {L(CLAUDE_M365_ORG, "can reach or change only what that person's Microsoft 365 account can already reach or change")}. A project manager's Claude sees the project manager's mailbox and folders, not the director's.</p>
<p>For a business, an owner adds the connector in Claude and {L(CLAUDE_M365_SETUP, 'a Microsoft administrator approves it')}. If you have an outside IT provider, they're usually the administrator, so we bring them in at the start.</p>
<p>Reading comes first. {L(CLAUDE_M365_WRITE, 'Write tools')}, which let Claude draft and send email, manage calendar events and create or update files, are a separate setting that your administrator chooses to turn on.</p>
"""),
("what-it-does", "In practice", "What this does for a trade or logistics office", """
<ul>
<li><strong>Finds things.</strong> "What did we agree with the builder about the roof access?" is answered from the email thread and the job folder, with a link to the source.</li>
<li><strong>Sorts the inbox.</strong> Work orders, purchase orders, quote requests and supplier invoices are recognised and filed against the right job.</li>
<li><strong>Keeps a shared mailbox honest.</strong> An end-of-day list of what is still unanswered, and who picked up what.</li>
<li><strong>Works from Excel.</strong> Budget sheets, rate cards and run sheets in Excel can be read, checked and updated by rule, without replacing them.</li>
<li><strong>Prepares the day.</strong> Tomorrow's meetings, the emails that need a reply and the documents behind them, in one summary.</li>
</ul>
"""),
("folders", "Getting ready", "Tidy folders beat clever tools", """
<p>AI finds things far more reliably when every job folder is laid out the same way. If your jobs already follow one structure, you're most of the way there. If they don't, agreeing one and applying it to new jobs is the cheapest improvement you can make.</p>
<p>For years of existing files, we build an index agent that refreshes an index of your folders each day, so the assistant goes straight to the right document. See <a href="/ai-agents/">the agents we've built</a>.</p>
"""),
],
"faqs": [
("claude-outlook", "Can Claude read our Outlook email and files?",
 f"""<p>Yes. Claude's Microsoft 365 connector {L(CLAUDE_M365_CONNECT, 'covers Outlook email and calendar, OneDrive, SharePoint and Teams')}. Each person connects their own work account and Claude sees only what that person can already see.</p>"""),
("claude-send-email", "Can Claude send emails from Outlook for us?",
 f"""<p>Only if your administrator turns on {L(CLAUDE_M365_WRITE, 'write tools')}. We leave them off to begin with, then turn on drafting before sending, and keep a person approving anything that goes to a customer.</p>"""),
("copilot-or-claude", "Should we use Copilot or Claude?",
 """<p>Use Copilot for work that lives inside Outlook, Word, Excel and Teams. Use Claude when the job needs your accounts, job system or other tools as well, or when you want an agent built around a specific workflow. They work side by side, and we set up both.</p>"""),
("it-provider", "Does our IT provider need to be involved?",
 f"""<p>Yes, briefly. A Microsoft administrator has to {L(CLAUDE_M365_SETUP, 'approve the connector')} for the business and choose which permissions to allow. We prepare what they need so it takes one short session.</p>"""),
("m365-data-safe", "Is it safe to connect our mailboxes and files?",
 """<p>It's safe when it's set up deliberately: business plans with data protections, each person signing in as themselves, read access first, and written rules for client information. Every Workshop AI setup includes those.</p>"""),
("m365-cost", "What does it cost to set this up?",
 """<p>Workshop AI's Claude for Business is A$2,500, fixed price, and covers set-up for your team, the Microsoft 365 connection, AI standards and two team sessions. Custom builds on top are quoted as fixed-price projects, and most first builds land between A$5,000 and A$20,000. All prices exclude GST.</p>"""),
],
},

# ============================================================== AI agents
{
"slug": "ai-agents",
"short": "AI agents",
"audience": "trade, construction and logistics businesses that want a custom AI agent",
"title": "AI agents for trades, builders and logistics | Workshop AI",
"description": ("What an AI agent is, what a bounded agent does, the agents Workshop AI has built for HVAC and transport businesses, what they cost and who stays in charge."),
"eyebrow": "Custom AI agents",
"h1": "AI agents for trade, construction and logistics businesses",
"lede": ("An AI agent is software that does a defined job for you, start to finish, using your own systems: "
         "reading the work order and setting up the job, costing the run sheets, finding the right file. "
         "Workshop AI builds custom agents around how your business already works. We don't sell an "
         "off-the-shelf agent, because no two businesses run the same way."),
"sections": [
("what-an-agent-is", "Plain terms", "What an AI agent is, and isn't", """
<p>A chat assistant such as Claude or ChatGPT answers when you ask. An agent goes a step further: it's given a job, the information it needs and a set of rules, and it does the job without being asked each time. It might run every time an email arrives, at the end of every day or every Monday morning.</p>
<p>An agent isn't a robot employee and it isn't magic. It's only as good as the data it can see and the rules it has been given. An agent pointed at messy data produces confident mess, which is why agents sit at level four of <a href="/#levels">our five-level path</a>, after the tools are set up and connected.</p>
"""),
("bounded-agents", "How we build them", "Bounded agents: one job, on rails", """
<p>Every agent we build is a bounded agent. That means three things.</p>
<ul>
<li><strong>One job.</strong> Each agent does one defined piece of work, with a written definition of done. A second job is a second agent.</li>
<li><strong>Limited reach.</strong> It can read and write only what that job needs. Access starts read-only.</li>
<li><strong>A person on the trigger.</strong> Anything that spends money, changes a price or goes to a customer is approved by a person.</li>
</ul>
<p>Trust is earned in three steps. First the agent only alerts a person. Then it prepares a draft for a person to approve. Only when the drafts have been right for long enough does it act on its own, and only on the steps you choose.</p>
"""),
("agents-we-have-built", "Real work", "Agents we've built", """
<ul>
<li><strong>Work orders into jobs, for Mattick Air.</strong> Mattick Air is a Melbourne commercial air conditioning business. Work orders arrived by email all day in a dozen formats and were retyped into the job system by hand. The agent reads every work order and sets the job up ready to go, and a person confirms it. See <a href="/ai-for-hvac/">AI for HVAC</a>.</li>
<li><strong>Run sheets into driver pay, for a container transport business.</strong> In Melbourne's west, driver run sheets are costed against the business's own rate rules each week, subcontractor pay is worked out, and anything that doesn't fit the rules is listed for a person to review before the bills are raised. See <a href="/ai-for-logistics/">AI for logistics</a>.</li>
<li><strong>Manifests into bookings and bills, for a distribution business.</strong> Customer manifests arrive by email. Each one is read, priced by pallet and carton from that customer's rates, and turned into billing lines and a customer email. Anything that can't be checked is held for a person.</li>
</ul>
"""),
("what-agents-should-not-do", "Limits", "What we don't hand to an agent", """
<ul>
<li><strong>Making up numbers.</strong> Your rules and your accounting system work out the figures. The agent explains them, flags what looks wrong and suggests what to check.</li>
<li><strong>Final prices and approvals.</strong> An agent can draft a quote from your price book. A person sends it.</li>
<li><strong>Licensed or safety decisions.</strong> Certificates, sign-offs and the response to a failed test belong to the licensed person.</li>
<li><strong>Jobs nobody can describe.</strong> If the team can't explain how the work is done today, an agent won't work it out for them. We map the job first.</li>
</ul>
"""),
("agent-systems", "Systems", "Agents work inside the software you already run", """
<p>We build on Claude and connect agents to the systems where the work already lives: Xero and MYOB, Microsoft 365 and Outlook, Google Workspace, spreadsheets, and job systems such as <a href="/simpro-ai/">Simpro</a>, <a href="/servicem8-ai/">ServiceM8</a> and <a href="/aroflo-ai/">AroFlo</a>. Where a system has no way in, we work from the reports, exports and emails it already produces.</p>
"""),
],
"faqs": [
("off-the-shelf-agents", "Do you sell ready-made AI agents?",
 """<p>No. Workshop AI builds each agent around one business's own workflow, rules and systems. Ready-made agents suit generic jobs such as answering the phone. The jobs that cost a trade or transport business real money are usually specific to how that business runs, and a generic agent doesn't fit them.</p>"""),
("agent-cost", "How much does a custom AI agent cost?",
 """<p>Each agent is quoted as a fixed price before work starts, against a written definition of done. Most first builds land between A$5,000 and A$20,000, excluding GST. The running cost afterwards is the AI subscription your team already uses plus any hosting, which we set out in the quote.</p>"""),
("agent-without-a-person", "Can an AI agent run without a person checking it?",
 """<p>For some steps, yes, once it has earned it. We start every agent on alerts only, move it to drafts a person approves, and let it act alone only on steps where a mistake is cheap and easy to undo. Money, prices and messages to customers stay with a person.</p>"""),
("agent-vs-automation", "What's the difference between an AI agent and ordinary automation?",
 """<p>Ordinary automation follows fixed steps and breaks when the input changes shape. An agent can read things that arrive in different formats, such as emails, PDFs and photos, and still do the job. Most of what we build is a mix: fixed rules for the calculations, and AI for the reading and writing around them.</p>"""),
("agent-which-first", "Which job should our first agent do?",
 """<p>Pick a job that happens every day or every week, follows rules the team can explain, and costs money when it slips. Good first agents read incoming work, check one set of records against another, or chase something that is overdue. We'll tell you in a free chat if your business needs its data connected first.</p>"""),
],
},

# ============================================================== Roofing and sheetmetal
{
"slug": "ai-for-roofing-sheetmetal",
"short": "Roofing and sheetmetal",
"audience": "roofing, roof plumbing and sheetmetal fabrication businesses",
"title": "AI for roofing and sheetmetal businesses, Melbourne | Workshop AI",
"description": ("How Victorian roofing and sheetmetal businesses use AI for plan take-offs, quotes, flashing and material orders, scheduling, timesheets and Xero job costing."),
"eyebrow": "AI for roofing and sheetmetal",
"h1": "AI for roofing and sheetmetal businesses",
"lede": ("A roofing business quotes from plans, orders metal to the millimetre and makes or loses its margin "
         "on labour and wastage. AI helps most in the office around that work: drafting take-offs and quotes "
         "for an estimator to check, turning a won job into flashing and material orders, and showing what "
         "each job is really costing while it's still running."),
"sections": [
("where-time-goes", "Where the time goes", "Five office jobs AI handles well in roofing and sheetmetal", f"""
<ul>
<li><strong>Take-offs and quotes.</strong> AI reads the roof plan and specification and drafts the take-off: sheet lengths, flashings, gutters, downpipes and fixings. Your estimator checks it against the drawings and prices it from your own rates. Test it on jobs you've already quoted before you trust it on a live one.</li>
<li><strong>Flashing and material orders.</strong> Once a job is won, the same take-off becomes the cutting list for the folder and the order for the supplier, without anyone retyping it. Sketches and site measures sent from a phone can be turned into a clean flashing order for a person to confirm.</li>
<li><strong>Scheduling and timesheets.</strong> Crews, weather and site access change daily. AI can draft tomorrow's run from the job list, send each crew what they need, and collect hours against each job from a text or a voice note.</li>
<li><strong>Job costing.</strong> Hours, supplier invoices in Xero and metal used are compared with what was quoted, job by job, every week, so an overrun shows up while there is still time to act.</li>
<li><strong>The inbox.</strong> Builder emails, plan revisions, purchase orders and variation requests are sorted against the right job, with the changes between plan revisions pointed out.</li>
</ul>
"""),
("rules", "The rules AI helps you keep", "Compliance certificates and work at height", f"""
<p>In Victoria, roofing (stormwater) is one of the {L(BPC_CLASSES, 'classes of plumbing work')}, so the {L(BPC_CERTS, 'compliance certificate rules')} apply to roof plumbing jobs over $750 including materials, labour and GST. AI can flag which finished jobs need a certificate and pre-fill the details. Only the licensed practitioner can issue and lodge it.</p>
<p>Roofing almost always carries a risk of a fall of more than two metres, which makes it high-risk construction work that needs a {L(WORKSAFE_SWMS, 'safe work method statement')}. AI can draft a SWMS from your template for the site in front of you, and flag when the job has changed enough that it needs reviewing. The people doing the work still have to review it and work to it.</p>
<p>This is general information, not legal advice.</p>
"""),
("fabrication", "In the workshop", "Sheetmetal ordering and material use", """
<p>If you fold your own flashings or run a sheetmetal shop alongside the roofing crews, the paperwork between the two is where time goes: orders arriving as photos and hand sketches, cutting lists typed up twice, and coil bought job by job.</p>
<p>AI can read incoming orders into one consistent cutting list, group work by material and colour so coil is used across jobs, and tell you what stock a week's orders will need. Working out the best cutting pattern for a sheet is a job for dedicated nesting software. AI's part is getting clean, complete orders into it.</p>
"""),
("first-project", "A sensible first project", "Test the take-off against jobs you've already won", """
<div class="card">
<p>Take ten jobs you quoted last year. Give AI the same plans your estimator had and compare its take-off with what you quoted and what you actually used.</p>
<p>You'll know within a fortnight how close it gets, which roof types it handles well and where your estimator still needs to do it by hand. It costs little and it uses jobs where you already know the answer.</p>
</div>
"""),
("software", "Systems", "Works with what you already run", """
<p>Most roofing businesses we speak with run on Xero, Outlook or Gmail, spreadsheets and a shared drive of plans, sometimes with a job system such as <a href="/simpro-ai/">Simpro</a> or <a href="/aroflo-ai/">AroFlo</a>. You don't need to change any of it to start. AI connects to what's there.</p>
<p>We come to you: Workshop AI visits businesses in person across Melbourne, including the eastern and south-eastern suburbs, and regional Victoria.</p>
"""),
],
"faqs": [
("roof-takeoff", "Can AI do a roof take-off from plans?",
 """<p>It can draft one. AI reads the roof plan, sections and specification and lists sheet lengths, flashings, gutters and downpipes for your estimator to check. Accuracy depends on the quality of the drawings and the type of roof, so test it against past jobs first and keep a person checking every take-off.</p>"""),
("roof-quote", "Can AI write our roofing quotes?",
 """<p>Yes, as drafts. From a checked take-off and your own rates, AI builds the quote in your format with your standard inclusions, exclusions and terms. A person checks the price and sends it.</p>"""),
("sheetmetal-optimisation", "Can AI cut down sheetmetal wastage?",
 """<p>Indirectly. AI gets orders into one clean cutting list and groups them by material and colour, which lets you plan coil across jobs. The cutting pattern itself is better left to nesting software built for it.</p>"""),
("roof-job-costing", "Can AI show live job costing from Xero?",
 """<p>Yes, if costs are coded to jobs. AI reads supplier bills and payroll from Xero, compares them with the quote and reports each job's position every week. If bills aren't coded to jobs yet, fixing that is the first step.</p>"""),
("roofing-cost", "What does it cost to start using AI in a roofing business?",
 """<p>Workshop AI's Claude for Owners starts at A$1,500 and Claude for Business at A$2,500, both fixed price. Custom builds, such as a take-off and quoting agent or weekly job costing from Xero, are scoped and quoted as a fixed-price project, and most first builds land between A$5,000 and A$20,000. All prices exclude GST.</p>"""),
],
},

# ============================================================== Project contractors
{
"slug": "ai-for-project-contractors",
"short": "Project contractors",
"audience": "mechanical, electrical, fire, hydraulic and other subcontractors on commercial construction projects",
"title": "AI for commercial and mechanical contractors | Workshop AI",
"description": ("How mechanical, electrical, fire and hydraulic subcontractors use AI on commercial jobs: tenders, budgets against actuals, labour, hire, variations and claims."),
"eyebrow": "AI for project contractors",
"h1": "AI for mechanical and commercial project contractors",
"lede": ("If you win work by tender and deliver it over months, your risk sits in the gap between the budget "
         "and what the job is really costing. AI can watch that gap every day across every job: hours against "
         "the allowance, hire still on site, variations done but not approved, and claims that don't cover costs."),
"sections": [
("where-time-goes", "Where the money leaks", "Six checks AI can run on every job", f"""
<ul>
<li><strong>Tender read-out.</strong> AI reads the tender documents and lists the scope, exclusions, key dates, special conditions and anything unusual, so the estimator starts from a summary and not from page one.</li>
<li><strong>Budget against actuals.</strong> Purchase orders, supplier bills and payroll from your accounting system are compared with the job budget, line by line, every week.</li>
<li><strong>Labour hours.</strong> Hours used against hours allowed, by stage, with a plain warning when a job is on track to run over.</li>
<li><strong>Equipment hire.</strong> Scissor lifts, booms and cranes are easy to order and easy to forget. AI matches each hire order to its off-hire and tells the project manager what is still on site and what it's costing each day.</li>
<li><strong>Variations.</strong> Work done before a variation is approved is money at risk. AI keeps a register of what has been requested, priced, approved and built, and chases the ones that are open.</li>
<li><strong>Progress claims.</strong> AI drafts each month's claim from the job data and checks whether the claim, after retention, covers what the job has cost so far.</li>
</ul>
"""),
("sop", "Getting paid", "Payment claims under security of payment", f"""
<p>In Victoria, the Building and Plumbing Commission sets out {L(SOP_CLAIM, 'how to make a payment claim')} under the security of payment Act and {L(SOP_RESPOND, 'how a respondent must reply')}. Dates matter, and a claim or a payment schedule that goes out late can cost you the right to be paid or to dispute.</p>
<p>AI can prepare each claim on time with the required details, keep a register of claims made and schedules received, and warn you before a deadline. Check every claim before it's served. This is general information, not legal advice.</p>
"""),
("rules-not-guesses", "How we build it", "Rules do the sums. AI explains them.", """
<p>Job figures have to be right, so AI doesn't work them out by itself. The numbers come from your budget sheets and your accounting system, using rules you set. AI reads the result, explains why two figures differ, and tells the right person what to check.</p>
<p>This is also how the knowledge in the owner's head gets into the business. The checks an experienced owner runs by instinct on a Monday morning are written down once and then run on every job, every day, so a project manager can act on them.</p>
"""),
("first-project", "A sensible first project", "The hire sweep", """
<div class="card">
<p>Every afternoon, AI checks the day's hire orders, invoices and emails against what has been off-hired, and sends the project manager a short list: what is on site, how long it has been there and what to send back.</p>
<p>It needs only email and your accounts, it pays for itself the first time it catches a lift left on site, and it shows the team how a bounded agent works before anything bigger is built.</p>
</div>
"""),
("software", "Systems", "Works with spreadsheets, Xero and Microsoft 365", """
<p>Plenty of project contractors run on budget spreadsheets, Xero or MYOB, Outlook and a well-organised set of job folders, with no job management system at all. That's enough to start. AI connects to those and to the folders, and an index agent keeps track of where everything is. See <a href="/ai-agents/">the agents we've built</a>.</p>
<p>If you tender through a portal or run <a href="/simpro-ai/">Simpro</a> or another job system, AI reads from those too.</p>
"""),
],
"faqs": [
("tender-readout", "Can AI read tender documents for us?",
 """<p>Yes. AI reads the drawings list, specification and contract conditions and produces a read-out of scope, exclusions, dates and unusual terms. An estimator should still read anything the summary flags as unusual, and the pricing stays with your people.</p>"""),
("job-profitability", "Can AI tell us which jobs are losing money?",
 """<p>Yes, if costs are coded to jobs. AI compares budget with purchase orders, bills and payroll and reports each job's position every week, with the reasons. It can't fix source data that isn't there, so cost coding comes first.</p>"""),
("hire-tracking", "Can AI track equipment hire so it doesn't get left on site?",
 """<p>Yes, and it's a good first project. AI reads hire orders and invoices from email and accounts, matches them to off-hire confirmations and lists what is still out each day. It works best when hires are ordered by email, so there's a record to read.</p>"""),
("no-job-system", "We run on spreadsheets. Do we need a job system first?",
 """<p>No. Consistent job folders and budget sheets are enough to start, and many of the checks above can run on those plus your accounting system. If a job system would help later, you'll know exactly what you need from it.</p>"""),
("project-contractor-cost", "What does it cost to start?",
 """<p>Workshop AI's Claude for Business is A$2,500, fixed price, and gets the team set up and connected. Custom builds, such as a hire sweep or weekly job costing, are quoted as a fixed-price project with a written definition of done, and most first builds land between A$5,000 and A$20,000. All prices exclude GST.</p>"""),
],
},

# ============================================================== Landscaping and garden maintenance
{
"slug": "ai-for-landscaping",
"checked": "December 2026",
"short": "Landscaping",
"audience": "landscaping, garden maintenance and outdoor construction businesses",
"title": "AI for landscapers and garden maintenance, Melbourne | Workshop AI",
"description": ("How Victorian landscaping and garden maintenance businesses use AI for maintenance rounds, rain days, quotes, chemical records and Xero."),
"eyebrow": "AI for landscaping",
"h1": "AI for landscaping and garden maintenance businesses",
"lede": ("A landscaping business runs two kinds of work at once: regular maintenance rounds that live and die "
         "on the weather, and design-and-construct jobs that are quoted from a site visit and won or lost on the "
         "quote. AI helps most in the office around both: keeping the rounds moving when it rains, turning site "
         "notes into quotes, and keeping the records the rules ask for."),
"sections": [
("where-time-goes", "Where the time goes", "Five office jobs AI handles well in landscaping", """
<ul>
<li><strong>Maintenance rounds and rain days.</strong> When a day is washed out, AI redrafts the week's runs from the job list, keeps each site on its usual cycle and drafts a message to every client affected, for someone to check and send.</li>
<li><strong>Quotes from site visits.</strong> Photos, measurements and a voice note from the site become a draft scope and materials list, priced from your own rates, for the person who saw the site to check.</li>
<li><strong>Supplier orders and invoices.</strong> Soil, rock, pavers and plants are ordered against the job, and supplier invoices in Xero are matched back to the job they belong to, so you can see what each job really cost.</li>
<li><strong>Chemical-use records.</strong> A crew member says what was sprayed, where and at what rate, and AI turns it into a complete record on the job, the same day.</li>
<li><strong>Reports for clients who never see the work.</strong> Owners corporations, property managers and commercial clients get a short monthly update with before-and-after photos sorted by site.</li>
</ul>
"""),
("rules", "The rules AI helps you keep", "Building contracts, registration and chemical records", f"""
<p>Some landscaping counts as domestic building work in Victoria. The {L(BPC_LANDSCAPING, "Building and Plumbing Commission's landscaping guidance")} lists verandahs, attached pergolas, decks associated with a home, retaining structures and fencing as generally domestic building work, while planting, garden beds, paving and water features under a contract limited to those generally aren't. Once a contract includes domestic building work and is worth more than $10,000, a registered building practitioner is needed, even if the building part is small, and the work needs a {L(CAV_CONTRACT_WORK, 'major domestic building contract')}. AI can flag quotes that cross that line before they go out.</p>
<p>Spraying herbicide, insecticide or fungicide for a fee needs a {L(AGVIC_COL, 'commercial operator licence')} from Agriculture Victoria, unless the business works only in gardens of residential premises and the person has completed a recognised chemical-use course. Users of agricultural chemical products must also {L(AGVIC_RECORDS, 'make records of use within 48 hours and keep them for two years')}, with some exceptions. AI can turn a voice note from the crew into that record and show which sites are missing one.</p>
<p>This is general information, not legal advice.</p>
"""),
("first-project", "A sensible first project", "Start with the rain-day reshuffle", """
<p>Pick the job that hurts most in a wet week. For most maintenance businesses that's the reshuffle: working out which sites slip, what that does to the rest of the week, and telling every client. A first build reads the job list when you mark a day as lost, drafts the new runs and the client messages, and leaves a person to approve and send them.</p>
<p>Measure it simply: the time spent reshuffling in a wet week, before and after, and how many clients ring to ask where the crew is.</p>
"""),
("software", "Your software", "Working with ServiceM8, Tradify, Fergus and Xero", """
<p>If you run your jobs in ServiceM8, Tradify or Fergus, and your accounts in Xero or MYOB, AI connects to what's already there. ServiceM8 and Fergus run their own connectors for Claude and ChatGPT, and Xero has both. The <a href="/ai-connectors-trade-software/">connector register</a> shows where each system stands, and <a href="/servicem8-ai/">using AI with ServiceM8</a> has the detail for ServiceM8.</p>
<p>You don't need job software to start. A shared calendar, a spreadsheet of sites and Xero are enough for a first build.</p>
"""),
],
"faqs": [
("landscaping-rain", "Can AI reschedule our maintenance rounds when it rains?",
 """<p>Yes, with a person approving. AI can redraft the week's runs from your job list when a day is lost, keep each site on its usual cycle and draft a message to each client affected. Someone checks the new runs and sends the messages, at least until you trust it.</p>"""),
("landscaping-quotes", "Can AI write our landscape quotes?",
 """<p>It can draft them. From site photos, measurements and notes, AI drafts the scope and a materials list priced from your own rates. The person who saw the site checks quantities, access and anything the photos don't show. Test it on jobs you've already quoted before you rely on it.</p>"""),
("landscaping-registered-builder", "Which landscaping jobs need a registered builder in Victoria?",
 f"""<p>Work such as verandahs, attached pergolas, decks associated with a home, retaining structures and fencing is generally domestic building work, and a registered building practitioner is needed once the contract is worth more than $10,000, even if the building part is small. Planting, garden beds, paving and water features under a contract limited to those generally aren't. Check the {L(BPC_LANDSCAPING, 'BPC landscaping guidance')} for your job.</p>"""),
("landscaping-chemical-records", "Do we need to keep records when we spray?",
 f"""<p>Generally, yes. In Victoria, users of agricultural chemical products must {L(AGVIC_RECORDS, 'make records of use within 48 hours and keep them for two years')}, with some exceptions such as home garden products. AI can turn a voice note from the crew into a complete record on the job.</p>"""),
("landscaping-reports", "Can AI send reports to owners corporations and property managers?",
 """<p>Yes. AI sorts the crew's photos by site and drafts a short monthly update of what was done and what's coming, for a person to check before it goes out. Clients who never see the crew at work get to see the value.</p>"""),
("landscaping-cost", "What does it cost to start?",
 """<p>Workshop AI's Claude for Owners is A$1,500 and Claude for Business is A$2,500, both fixed price. Custom builds, such as a rain-day reshuffle, are quoted as a fixed price against an agreed spec, and most first builds land between A$5,000 and A$20,000. All prices exclude GST. See <a href="/ai-implementation-cost/">what AI implementation costs</a>.</p>"""),
],
},

# ============================================================== What AI implementation costs
{
"slug": "ai-implementation-cost",
"checked": "December 2026",
"short": "What AI costs",
"audience": "trade, construction and logistics businesses budgeting for AI",
"title": "What AI implementation costs a trade business | Workshop AI",
"description": ("What AI implementation costs an Australian trade business: Workshop AI's fixed prices, what drives the price of a build, running costs and payback."),
"eyebrow": "AI implementation cost",
"h1": "What AI implementation costs a trade business",
"lede": ("Most of what you pay for AI is skilled time: setting the tools up properly, connecting them to your "
         "systems and building the pieces that do real work. Here's what Workshop AI charges, what moves the "
         "price of a build up or down, and what to budget for once it's running. All prices are in Australian "
         "dollars and exclude GST."),
"sections": [
("prices", "Fixed prices", "What Workshop AI charges", f"""
<p>Every price is fixed and agreed before work starts.</p>
<ul>
{_SERVICE_ITEMS}
</ul>
"""),
("what-drives-cost", "Custom builds", "What moves the price of a build", """
<ul>
<li><strong>How many systems it touches.</strong> A build that reads one system costs less than one that reads email, the job system and the accounts and keeps them in step.</li>
<li><strong>How the software connects.</strong> Software with an official connector or a well-documented API is quicker to build on than software that only exports spreadsheets. The <a href="/ai-connectors-trade-software/">connector register</a> shows where each trade system stands.</li>
<li><strong>Reading or writing.</strong> An agent that reports is simpler than one that creates jobs, invoices or orders, because anything that writes needs approvals, limits and testing on real cases.</li>
<li><strong>How tidy the data is.</strong> If jobs are coded consistently, a build can trust them. If not, part of the work is agreeing the rules and tidying up first.</li>
<li><strong>How many people rely on it.</strong> A tool for the owner is quicker than one the whole office relies on, with training and handover for each role.</li>
</ul>
<p>Each build is a fixed price against an agreed spec, with a clear definition of done, so these are worked through before you commit, not discovered halfway.</p>
"""),
("running-costs", "After it's live", "Running costs to plan for", f"""
<ul>
<li><strong>AI subscriptions.</strong> Claude, ChatGPT and Microsoft Copilot are billed by their makers, usually per person, per month. Plans and prices change often, so check {L(CLAUDE_PRICING, "Claude's plans")} and {L(CHATGPT_PRICING, "ChatGPT's plans")} for current figures.</li>
<li><strong>Usage for agents.</strong> An agent that runs on its own, without a person in a chat, is usually billed by usage through an API account. We estimate it with you before the build and set a spending limit.</li>
<li><strong>Your software's own AI.</strong> Some job systems charge for their built-in AI. {L(SIMPRO_LIGHTNING_PR, 'Simpro Lightning')}, for example, was priced at launch as a percentage on top of the existing contract. Include it if you're comparing routes.</li>
<li><strong>Support.</strong> Optional and quoted separately. You can run what's built yourselves, or have us look after it and fix things when your other software changes. Nothing we build depends on a subscription to Workshop AI.</li>
</ul>
"""),
("payback", "Is it worth it?", "How to work out payback", """
<p>Count the hours first. Take one task, such as re-keying supplier invoices or chasing timesheets, work out the hours a week it takes, and multiply by what those hours cost you, including on-costs.</p>
<p class="note">Example figures, not a client result: 6 hours a week at $55 an hour is $330 a week, or $16,500 a year over 50 weeks. A build quoted at A$10,000 that removes most of that pays for itself inside a year.</p>
<p>Then count what doesn't show up in hours: quotes that go out faster, invoices that stop slipping, and work that no longer depends on one person being in the office. We work this sum through with you in the first chat, using your numbers.</p>
"""),
],
"faqs": [
("cost-cheapest-start", "What's the cheapest way to start with AI?",
 """<p>Claude for Owners, at A$1,500: AI set up properly on the owner's desk first, connected to files, email and calendar, and credited in full if the business goes further within 60 days. If you'd rather try on your own first, the guides on this site are free to read.</p>"""),
("cost-fixed-price", "Why fixed prices rather than hourly rates?",
 """<p>So you know the cost before you commit. Each build is quoted as a fixed price against an agreed spec, with a clear definition of done, before work starts.</p>"""),
("cost-included", "What's included in a custom build price?",
 """<p>The build itself, testing on real cases, and handover and training for the people who'll use it. Support after that is optional and quoted separately.</p>"""),
("cost-ongoing-fees", "Are there ongoing fees?",
 """<p>Not from Workshop AI, unless you choose support. AI subscriptions and any usage for agents are billed by the vendors, and you hold those accounts.</p>"""),
("cost-gst", "Do Workshop AI's prices include GST?",
 """<p>No. All prices are in Australian dollars and exclude GST.</p>"""),
],
},

# ============================================================== Connector register
{
"slug": "ai-connectors-trade-software",
"checked": "December 2026",
"short": "Connector register",
"audience": "trade businesses connecting job and accounting software to AI",
"title": "Trade software that connects to ChatGPT and Claude | Workshop AI",
"description": ("Which trade software connects to ChatGPT and Claude, checked December 2026: Simpro, ServiceM8, AroFlo, Tradify, Fergus, Buildxact, Xero, MYOB and Microsoft 365."),
"eyebrow": "Connector register, December 2026",
"h1": "Which trade software connects to ChatGPT and Claude",
"lede": ("A plain register of how the job, estimating and accounting software trade businesses run connects to "
         "AI assistants, checked in December 2026. Each row says whether ChatGPT and Claude can connect, through "
         "whose connector, and what AI the software has built in. Vendors change these often, so check the "
         "vendor's page before you rely on a row."),
"sections": [
("register", "The register", "Trade software and AI, at a glance", f"""
<div class="table-scroll"><table class="facts register">
<thead><tr><th scope="col">Software</th><th scope="col">ChatGPT</th><th scope="col">Claude</th><th scope="col">Built-in AI</th></tr></thead>
<tbody>
<tr><th scope="row"><a href="/simpro-ai/">Simpro</a></th><td>No official connector found. Third-party connectors such as {L(ZAPIER_MCP, 'Zapier MCP')} and {L(TUGGER, 'Tugger')}</td><td>The same third-party connectors</td><td>{L(SIMPRO_LIGHTNING, 'Lightning, with JustAsk')} and {L(SIMPRO_JUSTDO, 'JustDo')}</td></tr>
<tr><th scope="row"><a href="/servicem8-ai/">ServiceM8</a></th><td>{L(SM8_MCP, 'Official MCP connector')}</td><td>Official MCP connector, added as a custom connector</td><td>{L(SM8_AI, 'ServiceM8 AI')}</td></tr>
<tr><th scope="row"><a href="/aroflo-ai/">AroFlo</a></th><td>No official connector found. {L(ZAPIER_AROFLO, 'Zapier')}, or a custom build on the {L(AROFLO_API_DOCS, 'API')}</td><td>The same routes</td><td>{L(AROFLO_LIGHTNING, 'Lightning, with JustAsk')}</td></tr>
<tr><th scope="row"><a href="/tradify-ai/">Tradify</a></th><td>No direct route found. Through Xero, the inbox or CSV exports</td><td>The same routes</td><td>{L(TRADIFY_SMART, 'SmartTools')}</td></tr>
<tr><th scope="row">Fergus</th><td>{L(FERGUS_CHATGPT, 'Official MCP server')}, added in developer mode</td><td>{L(FERGUS_CLAUDE, 'Official MCP server')}, added as a custom connector</td><td>Not checked</td></tr>
<tr><th scope="row">Buildxact</th><td>No connector found. A custom build on the {L(BUILDXACT_API, 'developer API')}</td><td>The same route</td><td>{L(BUILDXACT_BLU, 'Blu')}</td></tr>
<tr><th scope="row"><a href="/xero-ai/">Xero</a></th><td>{L(XERO_CHATGPT_BLOG, 'Official plugin')}</td><td>{L(XERO_CLAUDE_HELP, 'Official connector')}, plus an {L(XERO_REMOTE_MCP, 'official MCP server')} for agents</td><td>JAX</td></tr>
<tr><th scope="row">MYOB</th><td>{L(MYOB_CHATGPT, 'Official connector, read-only')}</td><td>{L(MYOB_CLAUDE, 'Official plugin, read-only, in beta')}</td><td>Not checked</td></tr>
<tr><th scope="row"><a href="/microsoft-365-ai/">Microsoft 365</a></th><td>{L(OPENAI_OUTLOOK, 'Outlook, Teams and SharePoint apps')}, with Microsoft admin approval</td><td>{L(CLAUDE_M365_CONNECT, 'Microsoft 365 connector')}, with Microsoft admin approval</td><td>Microsoft 365 Copilot</td></tr>
</tbody>
</table></div>
<p class="note">Checked December 2026. "Not found" means we couldn't find one from the vendor, not that one can't exist. Tell us if a row has changed: <a href="mailto:info@workshopai.com.au">info@workshopai.com.au</a>.</p>
"""),
("how-to-read", "Reading the register", "What the entries mean", """
<ul>
<li><strong>Official connector.</strong> Built and run by the software vendor, usually as an MCP server, the standard way AI assistants such as ChatGPT and Claude use other software. You sign in with your own account and keep your normal permissions.</li>
<li><strong>Third-party connector.</strong> Built by someone else on the vendor's API. Often fine, but check what it can read and change, and where your data goes.</li>
<li><strong>No connector found.</strong> AI can still work with the software through your inbox, exports, the accounting system it syncs to, or a custom build on its API.</li>
<li><strong>Built-in AI.</strong> The vendor's own assistant inside the software. It's often the quickest win inside that one system. A connected assistant covers the work that crosses systems.</li>
</ul>
"""),
("choosing", "What it means for you", "Choosing software with AI in mind", """
<p>Don't switch job software for AI alone. It's a big project, and most systems can be reached some way. If you're choosing anyway, ask each vendor three questions: is there an official connector for ChatGPT and Claude, can it write as well as read, and what does the built-in AI cost on top of the subscription.</p>
<p>Whatever you run, start read-only. Let AI answer questions and draft, keep a person approving anything it creates or sends, and widen its access one action at a time.</p>
"""),
],
"faqs": [
("register-best", "Which job management software works best with AI?",
 """<p>Of the job systems in this register, ServiceM8 and Fergus run their own connectors for both ChatGPT and Claude as of December 2026. Simpro, AroFlo and Tradify can be reached through third-party connectors, exports or the accounting system. The best system is still the one that fits how you run jobs, and AI access is one factor among several.</p>"""),
("register-mcp", "What is an MCP server?",
 """<p>MCP, the Model Context Protocol, is the open standard AI assistants use to connect to other software. A vendor that runs an MCP server lets Claude, ChatGPT and other assistants read, and sometimes change, your data in that system after you sign in.</p>"""),
("register-claude", "How do I add a connector to Claude?",
 f"""<p>Where a vendor runs an MCP server, you add it to Claude as a custom connector with its web address, then sign in. {L(CLAUDE_CONNECTORS, 'Custom connectors')} work on every Claude plan. On Team and Enterprise, an owner adds the connector for the organisation first.</p>"""),
("register-chatgpt-plan", "Do I need a paid ChatGPT plan to use these connectors?",
 f"""<p>For a custom MCP connector, yes. {L(OPENAI_DEV_MODE, 'OpenAI lists developer mode')}, which custom connectors need, for Plus, Pro, Business, Enterprise and Education accounts on the web. Ready-made apps, such as Xero's and Microsoft's, depend on your plan and workspace settings, so check the vendor's setup page.</p>"""),
("register-safe", "Is it safe to connect AI to our job software?",
 """<p>It can be, with the right set-up. Use the vendor's official connector where there is one, start read-only, and keep a person approving anything AI creates or sends. Check what each connector can change before you turn it on: ServiceM8's, for example, can send emails and SMS to customers.</p>"""),
],
},
]


# Titles for the sources list at the foot of each page
SOURCE_TITLES = {
    BPC_LANDSCAPING: "Landscaping",
    CAV_CONTRACT_WORK: "What work requires a building contract?",
    AGVIC_COL: "Commercial operator licence for contractors",
    AGVIC_RECORDS: "Agricultural chemical use records",
    FERGUS_CHATGPT: "Setting up the Fergus MCP Server with ChatGPT",
    FERGUS_CLAUDE: "Setting up the Fergus MCP Server with Claude",
    BUILDXACT_BLU: "What is Blu?",
    BUILDXACT_API: "Buildxact developer portal",
    MYOB_CHATGPT: "Connecting ChatGPT to MYOB",
    MYOB_CLAUDE: "MYOB plugin for Claude",
    OPENAI_OUTLOOK: "Outlook Email and Calendar apps in ChatGPT",
    CLAUDE_PRICING: "Plans and pricing",
    CHATGPT_PRICING: "ChatGPT pricing",
    OPENAI_DEV_MODE: "ChatGPT developer mode",
    XERO_CLAUDE_HELP: "Connect Xero to Claude",
    XERO_CLAUDE_PAGE: "Get clear answers on your Xero finances from Claude",
    XERO_ANTHROPIC_PR: "Xero and Anthropic collaborate (27 March 2026)",
    XERO_CLAUDE_LIVE_PR: "Xero delivers Claude integration (12 May 2026)",
    XERO_CHATGPT_BLOG: "Xero in Claude for Small Business and ChatGPT (16 September 2026)",
    XERO_REMOTE_MCP: "Developer Remote MCP overview",
    XERO_REMOTE_MCP_GA: "The Xero Remote MCP is now generally available (13 October 2026)",
    CLAUDE_M365_CONNECT: "Connect to Microsoft 365",
    CLAUDE_M365_SETUP: "Set up the Microsoft 365 connector",
    CLAUDE_M365_ORG: "Set up Microsoft 365 for your organization",
    CLAUDE_M365_WRITE: "Microsoft 365 connector write tools",
    ARC_RTA: "Refrigerant Trading Authorisation FAQs",
    ARC_CONDITIONS: "Conditions of authorisation",
    VIC_COOLING: "Cooling tower risk management plans: legal responsibilities",
    BPC_ESM: "Essential safety measures",
    BPC_CERTS: "Compliance certificates",
    BPC_CLASSES: "Plumber classes and categories",
    CAV_RENTAL_GAS: "Rental providers' gas and electrical safety obligations",
    YVW_BACKFLOW: "Backflow prevention testing and reporting",
    SEW_BACKFLOW: "Backflow test report form",
    VIC_ELECTRIFY: "Electric and efficiency standards for buildings",
    ESV_GAS_BPC: "Working with the Building and Plumbing Commission",
    ESV_COES: "Certificates of Electrical Safety for consumers",
    ESV_PRESCRIBED: "Prescribed and non-prescribed work",
    ESV_CONNECT: "ESVConnect Certificates of Electrical Safety",
    ESV_REC: "Registered electrical contractors",
    SOLAR_VIC: "Installer requirements",
    SOP_CLAIM: "Making a payment claim under the SOP Act",
    SOP_CHANGES: "Changes to the security of payment scheme",
    SOP_RESPOND: "Responding to a payment claim under the SOP Act",
    SOP_OVERVIEW: "Overview of security of payment",
    CAV_VARIATIONS: "Working with your building client",
    CAV_NEW_LAWS: "New domestic building contract laws passed in Victoria",
    WORKSAFE_SWMS: "Safe work method statements (SWMS)",
    NHVR_PRIMARY: "Chain of Responsibility: the primary duty",
    NHVR_LAW: "Heavy Vehicle National Law and regulations",
    NHVR_RECORDS: "Fatigue management: record-keeping requirements",
    NHVR_FALSE: "Providing false or misleading information",
    NTC_HVNL: "Heavy Vehicle National Law",
    ADG_VIC: "Australian Dangerous Goods Code (Victoria)",
    CARIO_SURCHARGES: "Hidden freight costs: where to look",
    ECON_HB: "Hobsons Bay economic profile",
    ECON_HB_JOBS: "Hobsons Bay employment by industry",
    VIC_WIP: "Western Metro Land Use Framework Plan: productivity",
    POM: "Port of Melbourne",
    WGT: "West Gate Tunnel now open",
    ASBAS: "Digital Solutions: Australian Small Business Advisory Services",
    HB_BUSINESS: "Business workshops and events",
    LEADWEST: "LeadWest",
    WYNDHAM_IGNITE: "IGNITE business mentoring",
    SIMPRO_API_FAQ: "API FAQs",
    SIMPRO_API_DOCS: "API documentation",
    SIMPRO_LIMITS: "API rate limits",
    SIMPRO_PAGING: "API pagination",
    SIMPRO_AUTH: "API authentication",
    SIMPRO_LIGHTNING_PR: "Simpro Group unveils Lightning",
    SIMPRO_LIGHTNING: "Lightning",
    SIMPRO_RAIN: "RAIN release",
    SIMPRO_RAIN_PR: "Simpro Group announces RAIN",
    SIMPRO_PRICING: "Pricing (Australia)",
    SIMPRO_STAGES: "Managing existing jobs",
    SIMPRO_QUOTES: "View quotes",
    SIMPRO_GLOSSARY: "Glossary",
    SIMPRO_ABOUT: "About us",
    ZAPIER_SIMPRO: "Simpro integrations",
    ZAPIER_SIMPRO_PARTNER: "Zapier integration partner",
    ZAPIER_MCP: "Simpro MCP",
    VIASOCKET_MCP: "Simpro MCP",
    TUGGER: "Tugger",
    TUGGER_BLOG: "How to connect Simpro to AI",
    SIMPRO_JUSTDO: "JustDo: AI office assistant for field service businesses",
    SIMPRO_JUSTDO_BLOG: "Introducing JustDo",
    SIMPRO_JUSTDO_WEBINAR: "From inbox to job: put JustDo to work in your office",
    ITBRIEF_JUSTDO: "Simpro launches JustDo AI agent for trade businesses",
    SM8_AI: "AI job management software for trade contractors",
    SM8_UPDATE: "September 2025 update",
    SM8_MCP: "How to connect ServiceM8 to ChatGPT with MCP",
    SM8_DEV_MCP: "MCP (developer portal)",
    SM8_AUTH: "API authentication",
    SM8_LIMITS: "HTTP response codes and rate limits",
    SM8_STATUS: "What does Job Status mean?",
    SM8_QUEUES: "Using queues to track the status of jobs",
    ZAPIER_SM8_MCP: "ServiceM8 MCP",
    VIASOCKET_SM8: "ServiceM8 MCP",
    TRADIFY_SMART: "SmartTools",
    TRADIFY_ACCESS: "The Access Group has entered into an agreement to acquire Tradify",
    TRADIFY_ACCOUNTING: "Connect QuickBooks with job management software",
    TRADIFY_XERO: "Understanding Xero and Tradify's integration",
    XERO_APP_TRADIFY: "Tradify on the Xero App Store",
    TRADIFY_EXPORT: "Import, export and download FAQs",
    XERO_MCP: "Xero MCP Server (official)",
    SIMPRO_K1: "Growth investment of over US$350 million from K1",
    AROFLO_2021: "Simpro raises $350M to boost its field service management platform",
    AROFLO_LIGHTNING: "AroFlo Lightning",
    AROFLO_LIGHTNING_BLOG: "AroFlo just became something the trades have never seen before",
    AROFLO_PRICING: "Pricing",
    AROFLO_RAIN: "RAIN",
    AROFLO_REWRITE: "February 2026 product updates",
    AROFLO_API_DOCS: "AroFlo API documentation",
    AROFLO_API_HELP: "AroFlo API v3.0 documentation",
    AROFLO_API_KEY: "AroFlo API set-up",
    AROFLO_COMPLETE: "Completing a task",
    AROFLO_COMPLETED_LIST: "Completed task list",
    AROFLO_QUOTE_STATUS: "Track quote status",
    ZAPIER_AROFLO: "Update task details and status in AroFlo from new FastField form submissions",
    "https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/guidance-on-privacy-and-the-use-of-commercially-available-ai-products":
        "Guidance on privacy and the use of commercially available AI products",
}
