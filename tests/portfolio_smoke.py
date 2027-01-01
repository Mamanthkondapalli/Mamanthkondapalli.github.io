"""Static integrity and real browser smoke for the portfolio.

Run from any directory: python tests/portfolio_smoke.py
Install Playwright 1.62.0 and its Chromium browser first. Tests use only the
checked-in static page; no live provider calls or credentials are needed.
"""
import json
import os
import pathlib
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
SITE = 'https://mamanthkondapalli.github.io/'


class PageMetadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonicals = []
        self.metadata = {}
        self.ids = []
        self.anchors = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'a' and attrs.get('href', '').startswith('#'):
            self.anchors.append(attrs['href'][1:])
        if tag == 'link' and attrs.get('rel') == 'canonical':
            self.canonicals.append(attrs.get('href'))
        if tag == 'meta':
            key = attrs.get('name') or attrs.get('property')
            if key:
                self.metadata[key] = attrs.get('content', '')


def check_static(root):
    source = (root / 'index.html').read_text(encoding='utf-8')
    assert '<html lang="en">' in source, 'Document language missing'
    assert '<title>Mamanth Kondapalli — Forward Deployed Engineer</title>' in source
    parsed = PageMetadata()
    parsed.feed(source)
    assert parsed.canonicals == [SITE], parsed.canonicals
    assert parsed.metadata.get('og:url') == SITE
    assert parsed.metadata.get('og:title') == 'Mamanth Kondapalli — Forward Deployed Engineer'
    assert parsed.metadata.get('description'), 'Missing meta description'
    assert 'noindex' not in parsed.metadata.get('robots', '').lower()
    assert len(parsed.ids) == len(set(parsed.ids)), 'Duplicate HTML ID'
    assert all(not a or a in parsed.ids for a in parsed.anchors), 'Dangling internal anchor'
    person = re.search(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', source, re.S)
    assert person, 'Missing Person structured data'
    data = json.loads(person.group(1))
    assert (data.get('@type'), data.get('name'), data.get('url'), data.get('jobTitle')) == (
        'Person', 'Mamanth Kondapalli', SITE, 'Forward Deployed Engineer')
    robots = (root / 'robots.txt').read_text(encoding='utf-8').splitlines()
    assert {'User-agent: *', 'Allow: /', 'Sitemap: '+SITE+'sitemap.xml'} <= set(robots)
    assert not any(line.lower().startswith('disallow: /') for line in robots)
    ns = {'sm': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
    xml = ET.parse(root / 'sitemap.xml').getroot()
    assert xml.tag == '{'+ns['sm']+'}urlset'
    assert [node.text for node in xml.findall('sm:url/sm:loc', ns)] == [SITE]
    verification = list(root.glob('google*.html'))
    assert len(verification) == 1
    assert verification[0].read_text(encoding='utf-8').strip() == 'google-site-verification: '+verification[0].name
    print('Static SEO, verification, and link graph PASS', flush=True)

rag={
'approved-replay':(1,1,'draft_ready approved attached replayed already_attached'),
'cross-tenant':(0,0,'not_authorized'),
'no-approval':(1,0,'draft_ready approval_required'),
'invalid-schema':(1,0,'draft_ready approved invalid_tool_call'),
'revoked-scope':(1,0,'draft_ready approved not_authorized'),
'connector-retry':(1,1,'draft_ready approved connector_unavailable attached replayed'),
'durable-retry':(1,1,'draft_ready approved connector_unavailable write_outcome_unknown not_authorized replayed already_attached'),
'approval-expiry':(1,1,'draft_ready approved connector_unavailable approval_expired approved attached replayed'),
'approval-revocation':(1,1,'draft_ready approved approval_revoked approval_revoked approved write_outcome_unknown approval_revoked not_authorized replayed already_attached'),
'ticket-revision':(2,1,'draft_ready approved connector_unavailable ticket_revision_updated ticket_revision_changed ticket_revision_changed draft_ready approved attached replayed'),
'ticket-revision-replay':(1,1,'draft_ready approved write_outcome_unknown ticket_revision_updated not_authorized replayed already_attached'),
}
retry={
'read-retry-recovered':(2,1,2,1,'draft_ready approved attached'),
'read-retry-exhausted':(3,0,3,0,'read_retry_exhausted'),
'read-retry-terminal':(1,0,1,0,'query_unavailable'),
'read-retry-stale':(1,0,1,0,'ticket_revision_changed'),
'read-retry-generation':(2,0,2,1,'query_unavailable')}
rag.update({key:(x[0],x[1],x[4]) for key,x in retry.items()})
paired={
'identical':(('0.8182','0.1099','0.7581'),('0.8182','0.1099','0.7581'),'PASS · EXIT 0','Heart model: unchanged · PASS',[]),
'weak':(('0.8182','0.1099','0.7581'),('0.5000','0.1408','1.0000'),'BLOCKED · EXIT 1','Heart model: unchanged · PASS',['auc','brier']),
'unavailable':(('—','—','—'),('—','—','—'),'UNAVAILABLE · EXIT 2','Heart model: not evaluated',[])}
drift={
'baseline':('2,000','13 / 13','0 / 0','0.0029','STABLE · EXIT 0'),
'shifted':('2,000','6 / 13','7 / 0','3.8400','ALERT · EXIT 1'),
'small':('20','0 / 13','0 / 13','Unavailable','INSUFFICIENT · EXIT 2'),
}
def text(page,id): return page.locator('#'+id).inner_text().strip()
def check_width(page):
    report=page.evaluate("""() => ({client:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth, controls:[...document.querySelectorAll('.lab-panel select,.lab-panel input,.release-lab input,.lab-panel code')].filter(e=>e.getBoundingClientRect().width>0).map(e=>({id:e.id,x:e.getBoundingClientRect().left,right:e.getBoundingClientRect().right})).filter(x=>x.x < -1 || x.right > document.documentElement.clientWidth+1)})""")
    assert report['client']==report['scroll'], report
    assert not report['controls'],report
if __name__ == '__main__':
    check_static(ROOT)
    html = ROOT / 'index.html'
    with sync_playwright() as p:
        options = {'executable_path': os.environ['CHROMIUM_EXECUTABLE_PATH']} if os.environ.get('CHROMIUM_EXECUTABLE_PATH') else {}
        b=p.chromium.launch(**options)
        for width,motion in [(1280,'no-preference'),(390,'no-preference'),(320,'no-preference'),(390,'reduce')]:
            page=b.new_page(viewport={'width':width,'height':900},reduced_motion=motion)
            errors=[]; localbad=[]
            page.on('pageerror',lambda e: errors.append(str(e)))
            page.route('http://**/*', lambda route: route.abort())
            page.route('https://**/*', lambda route: route.abort())
            page.on('response',lambda r: localbad.append((r.status,r.url)) if r.url.startswith('file:') and r.status>=400 else None)
            page.goto(html.as_uri(),wait_until='domcontentloaded')
            allids=page.locator('[id]').evaluate_all('(arr)=>arr.map(e=>e.id)')
            assert len(allids)==len(set(allids)), 'duplicate ID'
            anchors=page.locator('a[href^="#"]').evaluate_all('(arr)=>arr.map(e=>e.getAttribute("href"))')
            assert all(a[1:] in allids for a in anchors if len(a)>1),anchors
            animation=page.evaluate("""() => [...document.querySelectorAll('.network-packet,.network-halo,.network-bloom')].filter(e=>getComputedStyle(e).animationIterationCount==='infinite' && getComputedStyle(e).animationName!=='none').length""")
            assert animation==(0 if motion=='reduce' else 12),animation
            check_width(page)
            rs=page.locator('#support-scenario')
            assert sorted(rs.locator('option').evaluate_all('(a)=>a.map(e=>e.value)'))==sorted(rag)
            rs.focus(); rs.press('End'); assert rs.input_value()=='read-retry-generation'
            assert text(page,'support-codes')==' → '.join(rag['read-retry-generation'][2].split())
            rs.press('ArrowUp'); assert rs.input_value()=='read-retry-stale'
            assert text(page,'support-retrieval')=='1'
            rs.press('Home'); assert rs.input_value()=='approved-replay'
            for s,(n,w,codes) in rag.items():
                rs.select_option(s)
                assert text(page,'support-retrieval')==str(n)
                assert text(page,'support-writes')==str(w)
                assert text(page,'support-codes')==' → '.join(codes.split())
                assert (text(page,'support-store')=='Local SQLite mock')==(s in ['durable-retry','approval-expiry','approval-revocation','ticket-revision','ticket-revision-replay'])
                assert page.locator('#support-generation-note').is_visible()==(s in retry)
                if s in retry:
                    assert text(page,'support-attempts')==str(retry[s][2])
                    assert text(page,'support-generation')==str(retry[s][3])
                else:
                    assert text(page,'support-attempts')=='—'
                    assert text(page,'support-generation')=='—'
                check_width(page)
            rs.select_option('read-retry-exhausted')
            rs.select_option('approved-replay')
            assert not page.locator('#support-generation-note').is_visible()
            sel=page.locator('#health-paired-case')
            sel.focus();sel.press('End');assert sel.input_value()=='unavailable'
            assert text(page,'health-paired-verdict')=='UNAVAILABLE · EXIT 2'
            sel.press('ArrowUp');assert sel.input_value()=='weak'
            assert text(page,'health-paired-verdict')=='BLOCKED · EXIT 1'
            sel.press('Home');assert sel.input_value()=='identical'
            for scenario,(base,cand,verdict,heart,failed) in paired.items():
                sel.select_option(scenario)
                assert tuple(text(page,'paired-'+m+'-base') for m in ['auc','brier','recall'])==base
                assert tuple(text(page,'paired-'+m+'-candidate') for m in ['auc','brier','recall'])==cand
                assert text(page,'health-paired-verdict')==verdict
                assert text(page,'health-paired-heart')==heart
                assert page.locator('#health-paired-result').get_attribute('data-blocked')==str(scenario!='identical').lower()
                assert [m for m in ['auc','brier','recall'] if page.locator('#paired-'+m+'-candidate').get_attribute('data-failed')=='true']==failed
                if scenario=='weak': assert 'Recall rises' in text(page,'health-paired-reason')
                if scenario=='unavailable': assert 'No partial' in text(page,'health-paired-reason')
                check_width(page)
            sel.select_option('weak');sel.select_option('identical')
            assert not page.locator('.paired-metrics [data-failed=true]').count()
            # Original illustrative controls remain interactive.
            q=page.locator('#rag-query')
            for i,name in [(0,'Account guide'),(1,'Export policy'),(2,'Audit permissions'),(3,'No matching source')]:
                q.select_option(index=i); assert name in text(page,'rag-result'),(i,text(page,'rag-result'))
            cutoff=page.locator('#health-cut')
            cutoff.focus();cutoff.press('Home')
            assert text(page,'health-recall-val')=='100%'
            cutoff.press('End');assert text(page,'health-recall-val')=='17%'
            lift=page.locator('#demand-lift')
            lift.focus();lift.press('Home');assert text(page,'demand-val')=='96' and text(page,'reorder-val')=='121'
            lift.press('End');assert text(page,'demand-val')=='192' and text(page,'reorder-val')=='217'
            sel=page.locator('#health-drift-case')
            sel.focus();sel.press('End');assert sel.input_value()=='small'
            assert text(page,'health-drift-verdict')=='INSUFFICIENT · EXIT 2'
            assert text(page,'health-drift-psi')=='Unavailable'
            sel.press('ArrowUp');assert sel.input_value()=='shifted'
            assert text(page,'health-drift-verdict')=='ALERT · EXIT 1'
            sel.press('Home');assert sel.input_value()=='baseline'
            for s,expected in drift.items():
                sel.select_option(s)
                actual=tuple(text(page,'health-drift-'+k) for k in ['rows','stable','flags','psi','verdict'])
                assert actual==expected,(s,actual,expected)
                if s=='shifted':
                    assert '13.0%' in text(page,'health-drift-reason') and '12.5%' in text(page,'health-drift-reason')
                if s=='small': assert 'null, not zero' in text(page,'health-drift-reason')
                check_width(page)
            sel=page.locator('#health-release-case')
            for s,strict,http in [('verified',0,200),('mixed',2,503),('missing',2,503),('replacement',0,503),('restarted',0,200)]:
                sel.select_option(s)
                assert text(page,'health-strict')=='EXIT '+str(strict)
                assert text(page,'health-ready')==str(http) and text(page,'health-api')==str(http)
            tolerance=page.locator('#release-tolerance')
            for s,drop in [('healthy',0),('ranking',20),('abstain',100),('access',0)]:
                page.locator(f'input[name=release-scenario][value={s}]').check()
                tolerance.focus(); tolerance.press('Home')
                for i in range(26):
                    assert int(tolerance.input_value())==i
                    assert text(page,'release-decision')==('BLOCKED' if s=='access' or drop>i else 'PASS'),(s,i)
                    if s=='access':
                        assert text(page,'release-policy-state')=='1 VIOLATION'
                        assert all(float(x)==100 for x in page.locator('.release-metrics meter').evaluate_all('(es)=>es.map(e=>e.value)'))
                        assert page.locator('#release-access-trace').is_visible()
                    else:
                        assert text(page,'release-policy-state')=='NOT ENABLED'
                        assert not page.locator('#release-access-trace').is_visible()
                    if i<25:tolerance.press('ArrowRight')
            for s,v in [('clear','CONTINUE'),('dark','RETAKE'),('bright','RETAKE'),('glare','RETAKE'),('blur','RETAKE')]:
                page.locator('#skin-scenario').select_option(s)
                assert text(page,'skin-verdict')==v
            assert '10-second app-side deadline' in page.locator('#project-skin').inner_text()
            for s,v in [('clean','PASS · EXIT 0'),('stale','BLOCKED · EXIT 2'),('future','BLOCKED · EXIT 2')]:
                page.locator('#inventory-as-of').select_option(s)
                assert text(page,'inventory-gate-verdict')==v
            check_width(page)
            expected_traces={
              'durable-retry':[['prepare','draft_ready','—'],['review_draft','reviewed','—'],['approve','approved','—'],['execute','connector_unavailable','—'],['execute','write_outcome_unknown','—'],['execute','not_authorized','—'],['execute','replayed','—'],['execute','already_attached','—']],
              'read-retry-recovered':[['prepare','draft_ready','2'],['review_draft','reviewed','—'],['approve','approved','—'],['execute','attached','—']],
              'read-retry-stale':[['advance_ticket','ticket_revision_updated','—'],['prepare','ticket_revision_changed','1']]
            }
            for k in rag:
                rs.select_option(k)
                assert page.locator('#support-trace-receipt').is_visible()==(k in expected_traces),k
                got=page.locator('#support-trace-rows tr').evaluate_all('(es)=>es.map(e=>[...e.querySelectorAll("td")].map(t=>t.textContent))')
                assert got==expected_traces.get(k,[]),(k,got)
                check_width(page)
            rs.select_option('durable-retry')
            assert text(page,'support-writes')=='1'
            rs.select_option('approved-replay')
            assert not page.locator('#support-trace-receipt').is_visible()
            pub=page.locator('#inventory-publish-case')
            pub.focus();pub.press('End');assert pub.input_value()=='export-fault'
            assert text(page,'inventory-publish-verdict')=='COMMITTED · EXPORT FAILED · EXIT 3'
            assert page.locator('#inventory-publish-repair').is_visible()
            pub.press('ArrowUp');assert pub.input_value()=='rollback'
            assert text(page,'inventory-publish-verdict')=='BLOCKED · ROLLED BACK · EXIT 2'
            assert not page.locator('#inventory-publish-repair').is_visible()
            pub.press('Home');assert pub.input_value()=='complete'
            for k,verdict,state,mirror,repair in [
                ('complete','COMMITTED · EXIT 0','New complete batch','JSON mirror: current batch.',False),
                ('rollback','BLOCKED · ROLLED BACK · EXIT 2','Prior complete batch','JSON mirror: prior batch, unchanged.',False),
                ('export-fault','COMMITTED · EXPORT FAILED · EXIT 3','New complete batch','JSON mirror: stale prior batch.',True)]:
                pub.select_option(k)
                assert text(page,'inventory-publish-verdict')==verdict
                assert text(page,'inventory-publish-rows')=='280' and text(page,'inventory-publish-metrics')=='5'
                assert text(page,'inventory-publish-row-state')==state and text(page,'inventory-publish-metric-state')==state
                assert text(page,'inventory-publish-export')==mirror
                assert page.locator('#inventory-publish-repair').is_visible()==repair
                assert page.locator('#inventory-publish-result').get_attribute('data-blocked')==str(k=='rollback').lower()
                check_width(page)
            pub.select_option('complete')
            assert not page.locator('#inventory-publish-repair').is_visible()
            assert 'Keyboard evidence:' in page.locator('#project-skin').inner_text()
            # Open/close existing project details with keyboard and check responsive layout.
            for summary in page.locator('.lab-details summary').all():
                summary.focus();summary.press('Enter')
                assert summary.locator('..').get_attribute('open') is not None
                check_width(page)
                summary.press('Enter')
                assert summary.locator('..').get_attribute('open') is None
            if width<640:
                menu=page.locator('.menu-toggle')
                menu.click()
                assert menu.get_attribute('aria-expanded')=='true'
                page.keyboard.press('Escape')
                assert menu.get_attribute('aria-expanded')=='false'
            assert not errors,errors
            assert not localbad,localbad
            page.locator('#health-drift-case').select_option('shifted')
            page.locator('#health-paired-case').select_option('weak')
            print(width,motion,'PASS',len(allids),'unique IDs',len(anchors),'hash links',animation,'infinite animations, 16 RAG + 3 trace receipts, 3 publication states, 3 paired, 3 drift, 5 release, 104 Release Lab, 5 skin +3 preflight, no horizontal overflow/page errors',flush=True)
            page.close()
        b.close()
