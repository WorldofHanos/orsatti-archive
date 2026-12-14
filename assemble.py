import re
import json
cr=json.load(open('credits.all.json'))+json.load(open('extra_credits.json'))
# Identity-safe display names: agent is Frank Paul (Frank P.), distinct from nephew Frank Harry (Frank H.)
for c in cr:
  if c.get('person')=='Frank Orsatti (agent)': c['person']='Frank P. Orsatti (agent)'
AFIFIX={('Ernie F. Orsatti (1940–2020)',2003):'Cheaper by the Dozen',('Noon Orsatti',1994):'Mixed Nuts'}
for c in cr:
  if c['title'].startswith('Afi Catalog'): c['title']=AFIFIX.get((c['person'],c['year']),c['title'])
cr=[c for c in cr if not c['title'].startswith("L'Incroyable Hulk")]
for c in cr:
  if c['title']=='Extraction II': c['title']='Extraction 2'
for c in cr:
  if c['title']=="Jane Austen's Mafia!": c['title']='Mafia!'

import unicodedata
_R={'ii':'2','iii':'3','iv':'4','v':'5','vi':'6','vii':'7','viii':'8'}
def _norm(t):
  t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower().replace('&',' and ')
  t=re.sub(r"[^a-z0-9 ]"," ",t); w=[_R.get(x,x) for x in t.split()]
  w=[x for x in w if x not in ('the','a','part','chapter')]
  return ' '.join(w)
def _iid(c):
  m=re.search(r'tt\d+',c.get('imdb') or ''); return m.group(0) if m else None
_cl=[]
for c in cr:
  n,i=_norm(c['title']),_iid(c)
  for g in _cl:
    if (i and i in g['ids'] and (n.startswith(g['n']) or g['n'].startswith(n))) or (n==g['n'] and (c.get('type')=='tv' or g['tv'] or abs(c['year']-g['y'])<=1)):
      g['m'].append(c); i and g['ids'].add(i); break
  else: _cl.append(dict(n=n,y=c['year'],tv=c.get('type')=='tv',ids={i} if i else set(),m=[c]))
MERGED=[]
for g in _cl:
  ts={c['title'] for c in g['m']}
  if len(ts)>1 or len({c['year'] for c in g['m']})>1:
    best=max(g['m'],key=lambda c:(bool(c.get('poster')),bool(c.get('imdb')),c.get('boxOffice') is not None))
    y=min(c['year'] for c in g['m']); MERGED.append((sorted(ts),y))
    for c in g['m']:
      c['title']=best['title']; c['year']=y
      for k in ('poster','imdb','boxOffice','boxOfficeSource','tmdb'):
        if not c.get(k) and best.get(k): c[k]=best[k]
json.dump(MERGED,open('merged_report.json','w'),indent=1)
for c in cr:
  if c['person'].startswith('Victor "Vic" Orsatti'): c['person']='Vic Orsatti (1905–1984)'
_seen=set();cr=[c for c in cr if not ((c['person'],c['title'],c['year']) in _seen or _seen.add((c['person'],c['title'],c['year'])))]
OV=json.load(open('poster_override.json'))
FIX={'Cop & 1/2':dict(imdb='https://www.imdb.com/title/tt0106613/',poster='posters/tt0106613.jpg',boxOffice=40700000,boxOfficeSource='https://en.wikipedia.org/wiki/Cop_and_a_Half'),
'Big Love':dict(imdb='https://www.imdb.com/title/tt0421030/',poster=None,boxOffice=None,boxOfficeSource=None),
'Stranger Things':dict(imdb='https://www.imdb.com/title/tt4574334/',poster=None,boxOffice=None,boxOfficeSource=None),
'Stop at Nothing':dict(boxOffice=None,boxOfficeSource=None),'Moonlight':dict(boxOffice=None,boxOfficeSource=None),
'The Swarm':dict(boxOffice=None),'Highlander II: The Quickening':dict(boxOffice=None),
'Avengers: Endgame':dict(boxOffice=2799439100,boxOfficeSource='https://en.wikipedia.org/wiki/Avengers:_Endgame')}
cr=[c for c in cr if not (c['title'] in ('The Poseidon Adventure','The Towering Inferno') and c['person'].startswith('Frank H.'))]
for c in cr:
  c.update(FIX.get(c['title'],{}))
  if c['title']=='The Poseidon Adventure' and c['person'].startswith('Ernie F'): c['role']='Terry (actor) – performed the famous 32-ft skylight fall'
for c in cr:
  if c['title']=='Death on the Diamond': c['source']='https://www.baseballamore.com/orsattie/'
  if c['title'] in('The Poseidon Adventure','The Towering Inferno'): c['source']='https://en.wikipedia.org/wiki/Ernie_Orsatti'
W='https://en.wikipedia.org/wiki/Ernie_Orsatti'; S='https://sabr.org/bioproj/person/ernie-orsatti/'; V='https://en.wikipedia.org/wiki/Victor_Orsatti'
funfacts={
 'B.S. I Love You':[{'text':'Frank H. Orsatti jumped off the Golden Gate Bridge for this film.','source':'https://stuntsunlimited.com/frank-orsatti-honorary/'}],
 'Serpico':[{'text':'Frank H. Orsatti was the film\'s stunt coordinator.','source':'https://variety.com/2005/scene/people-news/frank-orsatti-1117915927/'}],
 'Highlander II: The Quickening':[{'text':'Frank H. Orsatti was the film\'s stunt coordinator.','source':'https://variety.com/2005/scene/people-news/frank-orsatti-1117915927/'}],
 'The Magician':[{'text':'Frank H. did stunts on this Bill Bixby series, then followed Bixby to The Incredible Hulk as his double and stunt coordinator.','source':'https://variety.com/2005/scene/people-news/frank-orsatti-1117915927/'}],
 'Planet of the Apes':[{'text':'Frank H. Orsatti\'s first stunt job (1968). Drafted by the Cardinals, an injury ended his baseball career; he spent ten years in the Merchant Marine before stunts.','source':'https://stuntsunlimited.com/frank-orsatti-honorary/'}],
 'The Practice':[{'text':'Noon Orsatti is credited as a stunt double on seasons 2 and 4.','source':'https://app.productionbeast.com/12248-noon-orsatti'}],
 'Agatha All Along':[{'text':'Rowbie doubled Joe Locke as Wiccan.','source':'family (Rowbie); https://www.imdb.com/name/nm1769066/'}],
 'American History X':[{'text':'Noon Orsatti and Ernie F. Orsatti created the film\'s infamous curb-stomp scene (family account). Both are credited as the film\'s stunt coordinators.','source':'family; https://www.themoviedb.org/person/1407364-noon-orsatti; https://www.hollywoodreporter.com/news/general-news/ernie-orsatti-stuntman-who-took-quite-the-fall-in-the-poseidon-adventure-dies-at-80-4063318/'}],
 'Stolen':[{'text':'Stuntman-actor Kevin Foster got his role through Noon, the film\'s stunt coordinator: "It all started with Noon." The same route landed him his part in the first Iron Man.','source':'https://mattjhorn.wordpress.com/2013/04/02/kevin-foster-stolen-2013/'}],
 'Hill Street Blues':[{'text':'Ernie F. Orsatti was thrown through a window in the 1981 pilot.','source':'https://www.hollywoodreporter.com/news/general-news/ernie-orsatti-stuntman-who-took-quite-the-fall-in-the-poseidon-adventure-dies-at-80-4063318/'}],
 'The Mechanic':[{'text':'Ernie F. appears as the "Chicken Lickin driver."','source':'https://catalog.afi.com/Person/218285-Ernie-Orsatti'}],
 'The Incredible Hulk':[{'text':'Frank H. Orsatti doubled both sides of the show: Bill Bixby as David Banner, and the Hulk himself. He was also the series\' stunt coordinator, directed twelve episodes, and hired Manny Perry to double Lou Ferrigno.','source':'Orsatti family; https://stuntsunlimited.com/frank-orsatti-honorary/'}],
 'Mafia!':[{'text':'Rowbie Orsatti was set to play the kid in the Forrest Gump parody scene, but, afraid of wearing the leg braces, told his grandfather (Ernie F. Orsatti, the film\'s second-unit director) he wasn\'t interested.','source':'family (Rowbie Orsatti)'}],
 'Project X':[{'text':'Rowbie Orsatti doubled lead actor Thomas Mann (per Rowbie; IMDb lists his stunt credit on the film).','source':'https://www.imdb.com/name/nm1769066/'}],
 'Sherlock Jr.':[{'text':'Ernie was hired as assistant prop man because Buster Keaton was a huge baseball fan who insisted on playing ball on the sets of all his films.','source':'https://www.imdb.com/name/nm1108143/'},{'text':'At 5\'7" and 150 lb, Ernie was a close physical match for Keaton (5\'6", 140 lb) and doubled him in a scene in this film; SABR notes Keaton otherwise did his own stunts.','source':'https://sabr.org/bioproj/person/ernie-orsatti/'}],
 'Our Hospitality':[{'text':'In the early 1920s Ernie doubled for Keaton and captained Keaton\'s amateur baseball team.','source':W}],
 'Death on the Diamond':[{'text':'The scene was filmed at Sportsman\'s Park on June 26, 1934, before a Cardinals–Giants game – in the middle of the Gashouse Gang\'s championship season.','source':'https://www.baseballamore.com/orsattie/'}],
 'The Poseidon Adventure':[{'text':'Ernie F. Orsatti is best known for his skylight fall in this film. Cast as Terry (Pamela Sue Martin\'s boyfriend), not as a stuntman, he was asked to do the 32-ft fall. Gene Hackman came to watch: "We\'ve all come to watch you die." One take; it knocked him "colder than a cucumber."','source':'https://www.hollywoodreporter.com/news/general-news/ernie-orsatti-stuntman-who-took-quite-the-fall-in-the-poseidon-adventure-dies-at-80-4063318/'}],  # Wikipedia URL retained on Ernie F. credit source for this title
 'Borderlands':[{'text':'Noon: "Chad Stahelski used to work for me, Dave Leitch used to work for me, and Sam Hargrave used to work for me."','source':'https://www.digitaltrends.com/movies/borderlands-interview-stunts-jimmy-odee-noon-orsatti/'}],
 'The Towering Inferno':[{'text':'Played a hero firefighter hanging on to the scenic elevator.','source':W}],
 'The Terminator':[{'text':'Frank H. Orsatti doubled for Arnold Schwarzenegger.','source':'https://www.imdb.com/name/nm0650685/'}],
 'Extraction 2':[{'text':'Noon drove Chris Hemsworth\'s SUV from a hidden rear seat in the forest chase – "the most dangerous work I\'ve ever had in my career."','source':'https://decider.com/2023/06/16/extraction-2-director-interview-21-minute-one-shot-take/'},{'text':'Noon\'s lead stunt coordination earned him a Taurus World Stunt Award (per his IMDb bio).','source':'https://www.imdb.com/name/nm0650687/'},{'text':'Two generations on one film: Noon and his son Rowbie both have stunt credits.','source':'https://www.imdb.com/name/nm1769066/'}],
 'A Nightmare on Elm Street 4: The Dream Master':[{'text':'Noon is credited as a stunt player (AFI Catalog). A claim that he doubled Freddy Krueger could NOT be verified – AFI lists him among general stunt players only.','source':'https://catalog.afi.com/Catalog/moviedetails/58990'}],
}
milestones=[
 dict(year=1925,kind='milestone',title='Vic quarterbacks USC',text='Vic Orsatti played quarterback (No. 5) for Howard Jones\'s 1925 and 1926 USC Trojans, and also played baseball and ran track at USC.',sources=['https://en.wikipedia.org/wiki/Victor_Orsatti']),
 dict(year=1970,kind='milestone',title='Stunts Unlimited',text='Frank H. Orsatti was one of the original members of Stunts Unlimited, the elite stunt association co-founded by Hal Needham, Ronnie Rondell and Glenn Wilder. In 2019 the group named him an honorary member. He started in stunts in 1968 on Planet of the Apes, jumped off the Golden Gate Bridge for B.S. I Love You, doubled Burt Reynolds for nine years, and directed twelve episodes of The Incredible Hulk.',sources=['https://stuntsunlimited.com/frank-orsatti-honorary/'],flag='Founding year 1970 per Stunts Unlimited history; Frank described as an original member'),
 dict(year=1978,kind='quote',title='"Frank H. Orsatti created a stunt legacy."',text='"…he gave so many second unit directors and stunt coordinators their first breaks as stunt performers, myself included." – Manny Perry, Stunts Unlimited, on being hired by Frank to double Lou Ferrigno on The Incredible Hulk.',sources=['https://stuntsunlimited.com/frank-orsatti-honorary/']),
 dict(year=1998,kind='milestone',title='Rowbie Orsatti\'s first credit: Charmed',text='Rowbie Orsatti\'s first screen credit came on Charmed in 1998, a show the family ran for years: his grandfather Ernie F. Orsatti was its stunt coordinator (37 episodes), and his father Noon Orsatti also worked on the series.',sources=['https://www.imdb.com/name/nm1769066/','https://www.themoviedb.org/person/112572-ernie-f-orsatti','family']),
 dict(year=2001,kind='milestone',title='Rowbie Orsatti joins SAG',text='Rowbie Orsatti becomes a member of the Screen Actors Guild – the union Ken Orsatti led as national executive director from 1981 to 2000.',sources=['family']),
 dict(year=1999,kind='milestone',title='The Orsatti TV years',text='Through the late 1990s and 2000s Ernie F. and Noon Orsatti coordinated stunts across a remarkable run of network and cable series – Charmed, Carnivàle, Entourage, It\'s Always Sunny in Philadelphia, Nip/Tuck, The Closer, Big Love and more. The family recalls a stretch when father and son were running more shows than anyone in town.',sources=['https://www.imdb.com/name/nm0650683/','https://www.imdb.com/name/nm0650687/','family']),
 dict(year=1928,kind='lore',title='Bootleggers to the studios',text='Family lore holds that the Orsatti brothers supplied Hollywood – and MGM in particular – during Prohibition. The documented pieces: author Tim Adler says Frank got into the movie business by supplying Louis B. Mayer with alcohol and women; Weaver et al. call Frank "a former bootlegger"; and father Morris was convicted (1922–25) of bribing a Prohibition agent.',sources=['https://en.wikipedia.org/wiki/Victor_Orsatti (citing Adler, Hollywood and the Mob)','Tom Weaver, David Schecter & Robert J. Kiss, Universal Terrors, 1951–1955 (McFarland, 2017)','https://hallapproved.com/us/cases/ca9/1925/6757913/'],flag='Lore, partly documented'),
 dict(year=1936,kind='lore',title='Vic\'s spaghetti parties',text='A period news photo shows Al and Victor Orsatti with Alice Faye, James Stewart, Rochelle Hudson and Shirley Ross at "one of Victor Orsatti\'s famous Hollywood spaghetti parties."',sources=['https://www.gettyimages.com.au/detail/news-photo/al-orsatti-rochelle-hudson-victor-orsatti-shirley-ross-news-photo/646310372'],flag='Photo caption; exact year unknown'),
 dict(year=1936,kind='business',title='Bringing Sonja Henie to Hollywood',text='Vic is credited with persuading three-time Olympic figure-skating champion Sonja Henie to move to Hollywood after the 1936 Winter Olympics; she became one of its highest-paid stars. In 1939 Louella Parsons reported their romance was "the talk of Hollywood."',sources=['https://en.wikipedia.org/wiki/Victor_Orsatti']),

 dict(year=1902,kind='milestone',title='Ernest Ralph Orsatti is born',text='Born Sept 8, 1902 in Los Angeles, sixth of seven children of Italian immigrants Maurizio and Maria (Manze) Orsatti – anglicized to Morris and Mary. Morris had been a tailor in Philadelphia; in Los Angeles he owned the International Steamship and Railroad Ticket Agency.',sources=['https://sabr.org/bioproj/person/ernie-orsatti/','https://en.wikipedia.org/wiki/Victor_Orsatti'],flag='Emigration date, ship and Italian hometown not found'),
 dict(year=1920,kind='keaton',title='Quitting school for the movies',text='"My interest, as a boy, was in motion pictures and not in baseball… In 1920, I decided to quit school and devote all my time to the picture business." He worked as a gofer, then a stuntman: wing-walking, cliff dives, car and boat stunts. From 1922 he was Keaton\'s prop man and bit player, and played first base and catcher on Keaton\'s team (1922–25).',sources=['https://sabr.org/bioproj/person/ernie-orsatti/ (citing The Sporting News, Feb 4, 1932)']),
 dict(year=1922,kind='mob',title='Morris Orsatti and the Prohibition agent',text='A federal indictment charged Morris Orsatti with promising and paying bribes to Prohibition agent Harold H. Dolley (from June 1922) to drop or reduce cases against arrested liquor-law violators. Convicted on all 21 counts; the Ninth Circuit affirmed in Orsatti v. United States, 3 F.2d 778 (Feb 2, 1925), and the Supreme Court denied review on May 4, 1925.',sources=['https://hallapproved.com/us/cases/ca9/1925/6757913/','https://www.govinfo.gov/content/pkg/USREPORTS-268/pdf/USREPORTS-268-BackMatter.pdf'],flag='Court record; identity with the patriarch is strongly implied (Los Angeles, same name) but not stated in the opinion'),
 dict(year=1923,kind='quote',title='Babe Ruth\'s bat',text='Ernie\'s brother Vic, named best all-around high-school athlete in Los Angeles, won the bat Babe Ruth used for the first home run at Yankee Stadium (April 18, 1923) in a Los Angeles Evening Herald home-run contest. It sold in 2004 for about $1.26 million.',sources=['https://en.wikipedia.org/wiki/Victor_Orsatti','https://sabr.org/bioproj/person/ernie-orsatti/']),
 dict(year=1926,kind='baseball',title='Climbing the Cardinals farm',text='Branch Rickey bought his contract after seeing him hit .347 at Cedar Rapids (1925). He hit .386 at Omaha in 1926 and .330 at Houston in 1927, then .381 with 15 HR at Minneapolis in 1928. On Aug 24, 1928 his first-inning homer beat the Phillies 1–0 and kept St. Louis in first place.',sources=['https://sabr.org/bioproj/person/ernie-orsatti/']),
 dict(year=1932,kind='baseball',title='Best season: .336 – and Rickey\'s phone trick',text='Ernie hit .336 (sixth in the NL). When he asked Branch Rickey for a raise over $4,500, Rickey took two "calls" from farm clubs asking for an outfielder; Ernie asked only for a pen to sign. Bill Veeck Sr. later said the calls were fake, rung by a foot pedal under Rickey\'s desk.',sources=['https://sabr.org/bioproj/person/ernie-orsatti/ (citing Toledo Blade, Apr 1, 1972)'],flag='Anecdote'),
 dict(year=1934,kind='quote',title='"Orsatti was a showman."',text='Teammate Jim Mooney recalled him catching a line drive and turning "two or three somersaults." In the 1934 World Series he played all seven games, hitting .318. Detroit fans were still bitter 25 years later: Frankie Frisch said a Detroit hotel clerk refused Ernie a room.',sources=['https://sabr.org/bioproj/person/ernie-orsatti/']),
 dict(year=1960,kind='business',title='Orsatti Bail Bonds',text='Ernie married Alice Joyce Ritchie in 1960 and ran Orsatti Bail Bonds in Van Nuys with her until his death on Sept 4, 1968. He is buried at San Fernando Mission Cemetery. His son Ernie F. remembered him as a great athlete and a talented chef who cooked Christmas Eve dinner for dozens of show-business and opera guests.',sources=['https://sabr.org/bioproj/person/ernie-orsatti/']),
 dict(year=1963,kind='baseball',title='Frank H. tries the family game',text='Ernie\'s son Frank played 12 games for the Cardinals\' affiliate Brunswick (Georgia-Florida League) in 1963 before an injury ended his career; he later spent ten years in the Merchant Marine before becoming a stuntman.',sources=['https://sabr.org/bioproj/person/ernie-orsatti/','https://www.imdb.com/name/nm0650685/']),

 dict(year=1923,kind='milestone',title='The Orsatti family begins in Hollywood',text='1923 is the founding year on the family\'s own crest (est. 1923); Noon Orsatti\'s IMDb bio also says the Orsatti name has been synonymous with film making since 1923.',sources=['family logo','https://www.imdb.com/name/nm0650687/'],flag='Per family logo; no independent record found'),
 dict(year=1925,kind='keaton',title='Fired… into pro baseball',text='Per Keaton biographer James Curtis, Ernie "was so good that one day in 1925 he arrived at work and found a new set of luggage and a check…and was told he was fired. Keaton handed him a contract to play for the Vernon Tigers."',sources=[W+' (citing Curtis, Buster Keaton: A Filmmaker\'s Life, 2022, p.280)']),
 dict(year=1927,kind='baseball',title='MLB debut – St. Louis Cardinals',text='Ernie debuts September 4, 1927. Career 1927–35: 701 games, .306 average, 663 hits, 10 HR, 237 RBI. Bats and throws left.',sources=[W,'https://www.baseball-reference.com/players/o/orsater01.shtml']),
 dict(year=1931,kind='baseball',title='World Series champion',text='Ernie played in four World Series (1928, 1930, 1931, 1934), winning in 1931 and 1934; .273 across 13 Series games.',sources=[W]),
 dict(year=1932,kind='quote',title='"The envy of most of the younger players"',text='"His flashy sweaters, golf hose, knickers and sports suits are Hollywood importations, and his wardrobe is the envy of most of the younger players." – The Sporting News, 1932. SABR: "Ernie\'s ensembles made him stand out like a peacock in the ranks of the Gashouse Gang."',sources=[S]),
 dict(year=1934,kind='baseball',title='Gashouse Gang – 1934 champions',text='Ernie was part of the famously scruffy 1934 "Gashouse Gang" Cardinals who won the World Series; he drove in both of his career Series RBIs that fall.',sources=[W,S]),
 dict(year=1930,kind='business',title='Frank P. Orsatti opens the Orsatti Agency',text='"In 1930, their son Frank, a former bootlegger, went into the agency business and brought in his brothers Al, Victor and Ernie. The Orsatti Agency represented actors, executives, producers, directors, writers and radio talent." The same book says father Morris Orsatti, a bank vice-president, had ties to organized crime and "spent time up the river in the 1920s."',sources=['Tom Weaver, David Schecter & Robert J. Kiss, Universal Terrors, 1951–1955 (McFarland, 2017), This Island Earth chapter'],flag='Single published source; father\'s prison term not independently verified'),
 dict(year=1949,kind='business',title='Victor takes charge',text='"By 1949 Frank and Al were dead of heart attacks (at 53 and 48, respectively) and Victor took charge."',sources=['Tom Weaver, David Schecter & Robert J. Kiss, Universal Terrors, 1951–1955 (McFarland, 2017), This Island Earth chapter']),
 dict(year=1935,kind='business',title='The Orsatti Talent Agency',text='After his last MLB game (Sept 28, 1935) Ernie joins brothers Frank, Vic and Al in the Orsatti Talent Agency. Clients included Judy Garland, Sonja Henie, Betty Grable, Edward G. Robinson, Margaret O\'Brien, Alice Faye, Frank Capra and George Stevens. His son called it the largest agency in Hollywood.',sources=[S,V],flag='Closing date not found'),
 dict(year=1937,kind='mob',title='Frank P. Orsatti & the Wizard of Oz',text='Agent Frank P. Orsatti told MGM producer Arthur Freed that Samuel Goldwyn held the rights to The Wizard of Oz – the film that made Orsatti client Judy Garland a legend. Vic Orsatti negotiated her Dorothy contract.',sources=['https://web.archive.org/web/20070907233032/http:/thewizardofoz.warnerbros.com/movie/cmp/timeline.html',V]),
 dict(year=1938,kind='mob',title='"Handling all of MGM\'s dirty work"',text='Author Tim Adler (Hollywood and the Mob, 2011) called Frank P. Orsatti "a bootlegger and gangster" who got into the movie business by supplying Louis B. Mayer with alcohol and women, with a reputation for "handling all of MGM\'s \'dirty work\'." Adler called Vic a "gangster-cum-agent." Allegations from one author, not court findings.',sources=[V],flag='Reputation/allegation'),
 dict(year=1939,kind='baseball',title='One last season',text='Ernie returns for 1939 with the Hollywood Stars (PCL) and Columbus. The New York Times said Orsatti, "now an actors\' agent, is expected to prove a strong drawing card in the film colony."',sources=[S]),
 dict(year=1943,kind='quote',title='"Husbands are much easier to find than good agents."',text='Actress Marie "The Body" McDonald (married to Vic Orsatti 1943–47, formerly Bugsy Siegel\'s girlfriend) kept him as her agent after the divorce.',sources=[V]),
 dict(year=1947,kind='mob',title='The Bugsy Siegel connection',text='Vic Orsatti\'s wife Marie McDonald had previously been Bugsy Siegel\'s girlfriend (Wikipedia, citing Tim Adler). A fan-history site further claims that during her 1947 Las Vegas divorce stay from Orsatti she rode the Flamingo Hotel float for Siegel – that detail is from a non-scholarly source.',sources=[V,'https://www.glamourgirlsofthesilverscreen.com/show/183/Marie+McDonald/'],flag='Second-hand / partly lore'),
 dict(year=1945,kind='business',title='Ernie Orsatti\'s Oddity Shop and Florist',text="In the mid-1940s Ernie Orsatti opened Ernie Orsatti's Oddity Shop and Florist on Sunset Boulevard with his brothers-in-law. His business cards showed Cardinals redbirds perched on a bat. He also held a patent on a candy vending machine and earned royalties on the theater-lobby candy bars that used it across Southern California.",sources=['https://sabr.org/bioproj/person/ernie-orsatti/ (citing The Sporting News, Feb 5, 1947)',W],flag='Year approximate ("mid-1940s")'),
 dict(year=1946,kind='business',title='"Third from the top"',text='The St. Louis Star and Times (Oct 1, 1946) said the Orsatti agency was "third from the top where movie actors\' agents get together."',sources=[W]),
 dict(year=1956,kind='business',title='Sabre Productions & Rorvic Productions',text='Vic Orsatti\'s Sabre Productions produced films incl. Flight to Hong Kong (1956); Rorvic Productions (with Rory Calhoun) made CBS\'s The Texan.',sources=[V]),
 dict(year=1981,kind='business',title='Ken Orsatti: SAG National Executive Director',text='Ken Orsatti (1932–2010), SAG national executive director 1981–2000, negotiated ~20 major contracts and helped found the SAG Foundation. Sources call him national executive director (the Guild\'s top staff executive and chief negotiator), not SAG president (an elected actor post). Born Alfred Kendall Orsatti; his father and two uncles ran the Orsatti Agency, so he was Ernie\'s nephew (most likely Al\'s son).',sources=['https://variety.com/2010/scene/people-news/former-sag-chief-orsatti-dies-1118023607/','https://www.latimes.com/local/obituaries/la-me-passings-20100902-story.html'],flag='Which brother was his father is inferred from his name (Alfred)'),
 dict(year=1961,kind='business',title='Ken Orsatti joins SAG',text='Ken Orsatti starts at the Screen Actors Guild as a theatrical business rep; Southwest regional director 1966; Hollywood exec director 1971–81.',sources=['https://variety.com/2010/scene/people-news/former-sag-chief-orsatti-dies-1118023607/','https://www.latimes.com/local/obituaries/la-me-passings-20100902-story.html'],),
 dict(year=2024,kind='milestone',title='Taurus World Stunt Award',text='Noon Orsatti wins the Taurus World Stunt Award for Best Stunt Coordinator and/or 2nd Unit Director for Extraction 2 – the third generation of the family in film.',sources=['https://en.wikipedia.org/wiki/Taurus_World_Stunt_Awards','https://www.imdb.com/name/nm0650687/']),
]
C="https://commons.wikimedia.org/wiki/Special:FilePath/"
PH={"Quitting school for the movies":[dict(src=C+"Buster_Keaton_with_writers_and_director_in_1923.jpg?width=900",caption="Buster Keaton (centre) with his writers and director, 1923 – the Keaton unit Ernie joined (Ernie not pictured)",source="https://commons.wikimedia.org/wiki/File:Buster_Keaton_with_writers_and_director_in_1923.jpg"),dict(src=C+"Buster_keaton_in_sherlock_jr,_1924.jpg?width=900",caption="Buster Keaton in Sherlock Jr. (1924), the film in which Ernie doubled him",source="https://commons.wikimedia.org/wiki/File:Buster_keaton_in_sherlock_jr,_1924.jpg")],"Fired… into pro baseball":[dict(src="photos/ernie-action.jpg",caption="Ernie Orsatti fielding, press photo (public domain, via DPLA)",source="https://commons.wikimedia.org/wiki/File:Ernest_Orsatti_-_DPLA_-_9bca1ab5bc3cc804eea874cbf130f097.jpg")],"MLB debut – St. Louis Cardinals":[dict(src="photos/ernie-goudey-1933-pd.jpg",caption="Ernie Orsatti, 1933 Goudey card #201 (public domain)",source="https://commons.wikimedia.org/wiki/File:ErnieOrsattiGoudeycard.jpg")],"World Series champion":[],"Gashouse Gang – 1934 champions":[dict(src="photos/ernie-goudey-1933-pd.jpg",caption="Ernie Orsatti, 1933 Goudey card (public domain)",source="https://commons.wikimedia.org/wiki/File:ErnieOrsattiGoudeycard.jpg")]}
for _m in milestones:
  if _m["title"] in PH: _m["photos"]=PH[_m["title"]]
PH2={'"Frank H. Orsatti created a stunt legacy."':[dict(src=C+'Lou_Ferrigno_Incredible_Hulk.jpg?width=900',caption='Lou Ferrigno as the Hulk (1977 publicity photo) – Manny Perry, hired by Frank, doubled him',source='https://commons.wikimedia.org/wiki/File:Lou_Ferrigno_Incredible_Hulk.jpg')],'Vic quarterbacks USC':[dict(src=C+"Howard_Jones'_Trojans_Prepare_for_Iowa_Eleven,_1925.jpg?width=900",caption="USC Trojans players preparing for Iowa, 1925 – Howard Jones's squad that Vic quarterbacked (Vic not identified in this photo)",source="https://commons.wikimedia.org/wiki/File:Howard_Jones'_Trojans_Prepare_for_Iowa_Eleven,_1925.jpg"),dict(src=C+'Howard_Jones_and_the_USC_football_team_at_the_Coliseum.jpg?width=900',caption='Coach Howard Jones and the USC football team at the Coliseum (Vic not identified)',source='https://commons.wikimedia.org/wiki/File:Howard_Jones_and_the_USC_football_team_at_the_Coliseum.jpg')],'Bringing Sonja Henie to Hollywood':[dict(src=C+'Sonja_Henie_1936.jpg?width=900',caption='Sonja Henie at the 1936 Winter Olympics – after which Vic persuaded her to try Hollywood',source='https://commons.wikimedia.org/wiki/File:Sonja_Henie_1936.jpg'),dict(src=C+'Sonja_Henie_on_Time_Magazine_1939.jpg?width=900',caption='Sonja Henie on the cover of Time, July 17, 1939 – by then a top 20th Century-Fox star',source='https://commons.wikimedia.org/wiki/File:Sonja_Henie_on_Time_Magazine_1939.jpg')],'The Bugsy Siegel connection':[dict(src=C+'Bugsy_Siegel.jpg?width=900',caption='Benjamin "Bugsy" Siegel, police mugshot, April 12, 1928 (public domain)',source='https://commons.wikimedia.org/wiki/File:Bugsy_Siegel.jpg')],'Quitting school for the movies':[dict(src=C+'Our_Hospitality_(1923)_Poster.jpg?width=900',caption="Poster for Buster Keaton's Our Hospitality (1923), from the era Ernie worked in Keaton's unit",source='https://commons.wikimedia.org/wiki/File:Our_Hospitality_(1923)_Poster.jpg')]}
for _m in milestones:
  if _m['title'] in PH2: _m['photos']=_m.get('photos',[])+PH2[_m['title']]

PH3={"Babe Ruth's bat":[dict(src=C+'Babe_Ruth,_at_opening_of_Yankee_Stadium_(baseball)_LCCN2014715919.jpg?width=900',caption='Babe Ruth at the opening of Yankee Stadium, April 18, 1923 – the day he hit the home run with the bat Vic later won (Library of Congress)',source='https://commons.wikimedia.org/wiki/File:Babe_Ruth,_at_opening_of_Yankee_Stadium_(baseball)_LCCN2014715919.jpg')],'Climbing the Cardinals farm':[dict(src=C+'Branch_Rickey_and_Bert_Shotten,_1924_photo_by_Underwood.jpg?width=900',caption='Branch Rickey (with Burt Shotton), 1924 – architect of the Cardinals farm system Ernie came up through',source='https://commons.wikimedia.org/wiki/File:Branch_Rickey_and_Bert_Shotten,_1924_photo_by_Underwood.jpg')],"Best season: .336 – and Rickey's phone trick":[dict(src=C+'Branch_Rickey_Cardinals.jpg?width=900',caption='Branch Rickey, St. Louis Cardinals team photo, c. 1941',source='https://commons.wikimedia.org/wiki/File:Branch_Rickey_Cardinals.jpg')],'"Husbands are much easier to find than good agents."':[dict(src=C+'Marie_McDonald.jpg?width=900',caption='Marie McDonald, Yank pin-up, Sept. 8, 1944 – married to Vic Orsatti 1943–47',source='https://commons.wikimedia.org/wiki/File:Marie_McDonald.jpg')],'The Bugsy Siegel connection':[dict(src=C+'Marie_McDonald.jpg?width=900',caption="Marie McDonald, 1944 – Vic's wife, later linked to Siegel",source='https://commons.wikimedia.org/wiki/File:Marie_McDonald.jpg'),dict(src=C+'John_Roselli_LA_mug_shot_(1948).jpg?width=900',caption="Johnny Roselli, Los Angeles mug shot, July 27, 1948 – later married June Lang, Vic's first wife",source='https://commons.wikimedia.org/wiki/File:John_Roselli_LA_mug_shot_(1948).jpg')],'Frank P. Orsatti & the Wizard of Oz':[dict(src=C+'Judy_Garland_Over_the_Rainbow_2.jpg?width=900',caption='Judy Garland singing "Over the Rainbow" in The Wizard of Oz (1939), from the 1940 trailer',source='https://commons.wikimedia.org/wiki/File:Judy_Garland_Over_the_Rainbow_2.jpg')],'The Orsatti Talent Agency':[dict(src=C+'1940_Mickey_Rooney_and_Judy_Garland_publicity_photo_for_Strike_up_the_Band,_1940.webp?width=900',caption='Mickey Rooney and Judy Garland, Strike Up the Band publicity photo, 1940 – Garland was an Orsatti client',source='https://commons.wikimedia.org/wiki/File:1940_Mickey_Rooney_and_Judy_Garland_publicity_photo_for_Strike_up_the_Band,_1940.webp')],'Sabre Productions & Rorvic Productions':[dict(src=C+'Rory_Calhoun_by_Gene_Kornman,_1953.jpg?width=900',caption="Rory Calhoun by Gene Kornman, 1953 – Vic's partner in Rorvic Productions (Rory + Vic)",source='https://commons.wikimedia.org/wiki/File:Rory_Calhoun_by_Gene_Kornman,_1953.jpg')]}
for _m in milestones:
  if _m['title'] in PH3: _m['photos']=_m.get('photos',[])+PH3[_m['title']]

people=[
 dict(name='Al Orsatti',year=1935,relation='Brother of Ernie Orsatti',relationSource='SABR; Wikipedia',note='Agency partner with Frank, Vic and Ernie; his clients included actress Peggy O\'Neill. Died by 1949 of a heart attack, aged 48 (Weaver et al.). Father of SAG leader Ken (Alfred Kendall) Orsatti.'),
 dict(name='Vic Orsatti',birthName='Victor Manuel Orsatti',photos=[dict(src='https://commons.wikimedia.org/wiki/Special:FilePath/June_Lang_by_Otto_Dyar,_1930s.jpg?width=900',caption='June Lang, Vic Orsatti\'s first wife (m. 1937), portrait by Otto Dyar, 1930s',source='https://commons.wikimedia.org/wiki/File:June_Lang_by_Otto_Dyar,_1930s.jpg')],relation='Brother of Ernie Orsatti',relationSource='Wikipedia; SABR',years='1905–1984',year=1937,photo='photos/victor-orsatti.png',photoCaption='1923 high-school football photo (public domain)',photoSource='https://commons.wikimedia.org/wiki/File:Victor_Orsatti.png',note='Ernie\'s brother: USC quarterback, agent to Judy Garland and Sonja Henie, later a producer. Formed Sabre Productions on Sept 17, 1953, planning This Island Earth as its first film (the picture was made at Universal). Producer credits: Flight to Hong Kong (assoc., 1956), Ride Out for Revenge (assoc., 1957), Domino Kid and The Hired Gun (1957), Apache Territory (1958), A Face in the Rain (exec., 1963), plus the CBS western The Texan (1958–60) with Rory Calhoun. Earliest credit: script clerk on Spring Fever (1927). Born Victor Manuel Orsatti in Los Angeles, Nov 25, 1905; died Newport Beach, June 9, 1984; interred at Pacific View Memorial Park, Corona del Mar. Mob-adjacent orbit: his first wife June Lang (m. 1937) later married Outfit figure Johnny Roselli; second wife Marie "The Body" McDonald reportedly had an affair with Bugsy Siegel in Las Vegas while divorcing him (1947). Photos (link only): with RKO starlet Frances Neal at the Citizen Kane premiere, 1941 (Variety); at Victor Orsatti\'s spaghetti party with Al, Alice Faye and James Stewart (Getty).',photoLinks=[dict(caption='Vic Orsatti & Frances Neal, Citizen Kane premiere, 1941 (Variety)',url='https://variety.com/gallery/citizen-kane-premiere-anniversary-photos/'),dict(caption='Spaghetti party with Al Orsatti, Rochelle Hudson, Shirley Ross (Getty)',url='https://www.gettyimages.com.au/detail/news-photo/al-orsatti-rochelle-hudson-victor-orsatti-shirley-ross-news-photo/646310372')],noteSources=['https://catalog.afi.com/Person/151138-Victor-M.-Orsatti','https://en.wikipedia.org/wiki/Rorvic_Productions','https://www.findagrave.com/memorial/26911562/victor_m-orsatti','https://www.glamourgirlsofthesilverscreen.com/show/213/Vic+Orsatti/index.html (citing Crivello, Fallen Angels; Strait, Queen of Ice)','Weaver, Schecter & Kiss, Universal Terrors 1951–1955 (McFarland, 2017)']),
 dict(name='Ernie Orsatti',birthName='Ernest Ralph Orsatti',nameSources=['https://www.baseball-reference.com/players/o/orsater01.shtml','https://sabr.org/bioproj/person/ernie-orsatti/','https://en.wikipedia.org/wiki/Ernie_Orsatti'],year=1923,photo='photos/ernie-portrait.jpg',photoCaption='Ernie Orsatti, St. Louis Cardinals era press photo (public domain, via DPLA)',photoSource='https://commons.wikimedia.org/wiki/File:Ernest_Orsatti_-_DPLA_-_9bca1ab5bc3cc804eea874cbf130f097.jpg',photos=[dict(src='photos/ernie-goudey-1933-pd.jpg',caption='1933 Goudey card #201 (public domain)',source='https://commons.wikimedia.org/wiki/File:ErnieOrsattiGoudeycard.jpg')],years='1902–1968',imdb='https://www.imdb.com/name/nm1108143/',note='Keaton prop man/stuntman, Cardinals outfielder, agent.'),
 dict(name='Frank P. Orsatti (agent)',birthName='Frank Paul Orsatti',nameSources=['Social Security NUMIDENT (public deceased file): Frank Paul Orsatti, b. 22 Feb 1894 Philadelphia, son of Morris Orsatti and Maria A. Manze','Find a Grave family links on Ernie Orsatti / Victor M. Orsatti memorials naming sibling Frank Paul Orsatti (1893–1947)'],year=1930,relation='Brother of Ernie Orsatti',relationSource='Wikipedia; SABR',imdb='https://www.imdb.com/name/nm0650684/',note='Founded the Orsatti Agency in 1930 after a career described as bootlegging; reputed fixer for MGM\'s Louis B. Mayer; agent to Judy Garland. Died by 1949 of a heart attack, aged 53 (Weaver et al.). Not the same person as Frank H. Orsatti the stuntman.'),
 dict(name='Ernie F. Orsatti',relation='Son of Ernie Orsatti',relationSource='Family; IMDb and SABR',year=1972,photo='photos/ernie-f.jpg',photoSource='https://www.imdb.com/name/nm0650683/',years='1940–2020',imdb='https://www.imdb.com/name/nm0650683/',note='Born Beverly Hills Feb 13, 1940; died La Quinta Sept 12, 2020. Nicknamed "The Legend." Mother: opera singer Inez Gorman. A Foster Grant model and swimmer trained under Johnny Weissmuller; three Death Wish films, Hot Shots!, Alien: Resurrection, American History X, NYPD Blue, Charmed.',noteSources=['https://www.hollywoodreporter.com/news/general-news/ernie-orsatti-stuntman-who-took-quite-the-fall-in-the-poseidon-adventure-dies-at-80-4063318/']),
 dict(name='Frank H. Orsatti (stuntman)',relation='Son of Ernie Orsatti',relationSource='Family; IMDb and SABR',year=1974,years='1942–2004',imdb='https://www.imdb.com/name/nm0650685/',note='Frank Harry Orsatti, born LA Feb 26, 1942; died Sherman Oaks Dec 23, 2004. Doubled Arnold Schwarzenegger (The Terminator), Burt Reynolds (nine years) and Bill Bixby (The Magician, and David Banner on The Incredible Hulk), and doubled the Hulk himself; directed Hulk episodes; stunt coordinator on Serpico and Highlander II; original member of Stunts Unlimited.',noteSources=['https://variety.com/2005/scene/people-news/frank-orsatti-1117915927/','https://stuntsunlimited.com/frank-orsatti-honorary/']),
 dict(name='Noon Orsatti',relation='Son of Ernie F. Orsatti',year=1986,photo='photos/noon.jpg',photoSource='https://www.imdb.com/name/nm0650687/',imdb='https://www.imdb.com/name/nm0650687/',note='Son of Ernie F.; stunt coordinator / 2nd-unit director. Won the 2024 Taurus World Stunt Award (Extraction 2); in the SAG Awards stunt-ensemble nominees for The Falcon and the Winter Soldier (2022). Chad Stahelski recalls working for Ernie F. and Noon on NYPD Blue, The Pretender and Profiler – and that Ernie F. sent him to the Matrix audition.',noteSources=['https://en.wikipedia.org/wiki/Taurus_World_Stunt_Awards','https://www.actorawards.org/node/12606','https://ew.com/movies/chad-stahelski-keanu-reeves-stunt-double-the-matrix-resurrections-interview/']),
 dict(name='Rowbie Orsatti',relation='Son of Noon Orsatti',relationSource='Family; also IMDb trivia (nm1769066)',year=2012,photo='photos/rowbie.jpg',photoSource='https://www.imdb.com/name/nm1769066/',years='b. 1991',imdb='https://www.imdb.com/name/nm1769066/',note='Son of Noon; stunt performer/coordinator.'),
 dict(name='Ken Orsatti (Alfred Kendall)',year=1961,years='1932–2010',note='Nephew of Ernie: his father and two uncles ran the Orsatti Agency (LA Times). Rorvic Productions assistant 1956; SAG national executive director 1981–2000.'),
]
PH5={'World Series champion':[dict(src='photos/fam-ruth-1934-ws.jpg',caption='Babe Ruth with Cardinals and Tigers players, 1934 World Series – From the Orsatti family collection',source='From the Orsatti family collection')],'Gashouse Gang – 1934 champions':[dict(src='photos/fam-ruth-1934-ws.jpg',caption='Babe Ruth (in suit) with Cardinals and Tigers players, 1934 World Series – From the Orsatti family collection',source='From the Orsatti family collection')],"Babe Ruth's bat":[dict(src='photos/fam-ruth-1934-ws.jpg',caption='Babe Ruth (in suit) with Cardinals and Tigers players, 1934 World Series – From the Orsatti family collection',source='From the Orsatti family collection')],'Quitting school for the movies':[dict(src='photos/fam-mgm-still-9396.jpg',caption='Buster Keaton holding the ball, MGM studio still (MGMP-9396), likely The Cameraman (1928) – From the Orsatti family collection',source='From the Orsatti family collection')],"Best season: .336 – and Rickey's phone trick":[dict(src='photos/fam-ernie-batting.jpg',caption='Ernie Orsatti in a batting pose, Cardinals spring training – From the Orsatti family collection',source='From the Orsatti family collection')],'Fired… into pro baseball':[dict(src='photos/fam-ernie-ballpark-friends.jpg',caption='Ernie Orsatti (in Cardinals uniform) with George Raft and Joe E. Brown – From the Orsatti family collection',source='From the Orsatti family collection')]}
for _m in milestones:
  if _m['title'] in PH5: _m['photos']=PH5[_m['title']]+_m.get('photos',[])
for _m in milestones:
  if _m['title'] in ('Gashouse Gang – 1934 champions','MLB debut – St. Louis Cardinals'): _m['photos']=_m.get('photos',[])+[dict(src='photos/fam-ernie-ballpark-friends.jpg',caption='Ernie Orsatti (in Cardinals uniform) with George Raft and Joe E. Brown – From the Orsatti family collection',source='From the Orsatti family collection')]
for _m in milestones:
  if 'June Lang' in _m.get('text','') or 'June Lang' in _m['title']: _m['photos']=[dict(src='photos/fam-vic-premiere.jpg',caption='Vic Orsatti and June Lang at their wedding, 1937 – From the Orsatti family collection',source='From the Orsatti family collection')]+_m.get('photos',[])
_TEAM=dict(src='photos/fam-cardinals-1934-team.jpg',caption='1934 St. Louis Cardinals — the Gashouse Gang, World Series champions. Ernie Orsatti is named in the team roster. – From the Orsatti family collection',source='From the Orsatti family collection')
for _m in milestones:
  if _m['title'] in ('Gashouse Gang – 1934 champions','World Series champion'): _m['photos']=[_TEAM]+_m.get('photos',[])
PP={'Ernie Orsatti':[_TEAM,dict(src='photos/fam-ernie-batting.jpg',caption='Ernie Orsatti batting pose, Cardinals spring training – From the Orsatti family collection',source='From the Orsatti family collection'),dict(src='photos/fam-ernie-ballpark-friends.jpg',caption='Ernie Orsatti with George Raft and Joe E. Brown – From the Orsatti family collection',source='From the Orsatti family collection'),dict(src='photos/fam-ernie-goudey-1933.jpg',caption='Ernie Orsatti, 1933 Goudey card – From the Orsatti family collection',source='From the Orsatti family collection')],'Ernie F. Orsatti':[dict(src='photos/fam-event-1970s.jpg',caption='Ernie F. Orsatti with Paul and Lynda Orsatti – From the Orsatti family collection',source='From the Orsatti family collection')],'Vic Orsatti':[dict(src='photos/fam-vic-premiere.jpg',caption='Vic Orsatti and June Lang at their wedding, 1937 – From the Orsatti family collection',source='From the Orsatti family collection')]}
for _p in people:
  _k=_p['name'].split(' (')[0]
  if _k in PP: _p['photos']=PP[_k]+_p.get('photos',[])

media={
 'Charlie Puth: Loser':[{'type':'youtube','title':'Charlie Puth – Loser (Official Music Video)','url':'https://www.youtube.com/watch?v=Sp6BS-rSr98','id':'Sp6BS-rSr98'}],
 'The Poseidon Adventure':[{'type':'link','title':'The Poseidon Adventure: Falling Up with Ernie (2006 featurette, Ernie F. recounts the fall)','url':'https://www.imdb.com/name/nm0650683/','note':'Listed on his IMDb; video not located online'},{'type':'youtube','title':'Poseidon Adventure (1972) making-of featurette','url':'https://www.youtube.com/watch?v=JpOU1hGm-xs','id':'JpOU1hGm-xs'},{'type':'article','title':'Hollywood Reporter obituary: the skylight fall','url':'https://www.hollywoodreporter.com/news/general-news/ernie-orsatti-stuntman-who-took-quite-the-fall-in-the-poseidon-adventure-dies-at-80-4063318/'}],
 'Extraction 2':[{'type':'article','title':'Decider: the car chase & Noon\'s rear-seat driving','url':'https://decider.com/2023/06/16/extraction-2-director-interview-21-minute-one-shot-take/'},{'type':'audio','title':'Philosophical Fall Guy podcast, Ep. 1: Noon Orsatti (2025)','url':'https://podbay.fm/p/philosophical-fall-guy/e/1741801177'}],
 'Borderlands':[{'type':'article','title':'Digital Trends interview with Noon Orsatti & Jimmy O\'Dee','url':'https://www.digitaltrends.com/movies/borderlands-interview-stunts-jimmy-odee-noon-orsatti/'}],
 'Sherlock Jr.':[{'type':'link','title':'LAPL photo: Ernie Orsatti Jr. (Ernie F.), Valley College outfielder, 1961','url':'https://calisphere.org/item/1b436e5952a6ff3776783e5fa5e461e0/'},{'type':'photo','src':'photos/ernie-1933-goudey.jpg','title':'Ernie Orsatti, 1933 Goudey card','url':'https://commons.wikimedia.org/wiki/File:Ernest_Orsatti_-_DPLA_-_9bca1ab5bc3cc804eea874cbf130f097.jpg'}],
}
PH4={'World Series champion':[dict(src=C+'1931_World_Series-_Philadelphia_Athletics_vs._St._Louis_Cardinals_(3533485459).jpg?width=900',caption="The 1931 World Series, Athletics vs. Cardinals – Ernie's Cardinals won in seven games (Ernie not identified)",source='https://commons.wikimedia.org/wiki/File:1931_World_Series-_Philadelphia_Athletics_vs._St._Louis_Cardinals_(3533485459).jpg')],'Gashouse Gang – 1934 champions':[dict(src=C+'Dizzy_Dean_Time.jpg?width=900',caption="Dizzy Dean on Time magazine, April 1935 – ace of Ernie's 1934 Gashouse Gang (copyright not renewed)",source='https://commons.wikimedia.org/wiki/File:Dizzy_Dean_Time.jpg'),dict(src=C+'Dizzy_Dean_1934_tiger.jpg?width=900',caption="Dizzy Dean in 1934, the Gashouse Gang's championship season",source='https://commons.wikimedia.org/wiki/File:Dizzy_Dean_1934_tiger.jpg')]}
for _m in milestones:
  if _m['title'] in PH4: _m['photos']=_m.get('photos',[])+PH4[_m['title']]
media.setdefault('The Towering Inferno',[]).append({'type':'link','title':'Towering Inferno behind-the-scenes featurettes, incl. interview with Ernie F. Orsatti (Internet Archive)','url':'https://archive.org/details/towering-inferno-bts'})
media.setdefault('Sherlock Jr.',[]).append({'type':'link','title':'Sherlock Jr. (1924) with commentary by film historian David Kalat (Internet Archive)','url':'https://archive.org/details/sherlock-jr-david-kalat'})

# Hulk publicity belongs with the existing series card, not the 1970 association story.
media.setdefault('The Incredible Hulk',[]).append(dict(
 type='photo',
 src=C+'Bill_Bixby_Lou_Ferrigno_Incredible_Hulk_1977.jpg?width=900',
 title='Bill Bixby and Lou Ferrigno in The Incredible Hulk (1977 publicity photo)',
 caption="Bill Bixby and Lou Ferrigno in The Incredible Hulk (1977 publicity photo). Frank H. Orsatti doubled both Bixby's David Banner and the Hulk, and coordinated the show's stunts (Frank not pictured)",
 source='https://commons.wikimedia.org/wiki/File:Bill_Bixby_Lou_Ferrigno_Incredible_Hulk_1977.jpg',
 url='https://commons.wikimedia.org/wiki/File:Bill_Bixby_Lou_Ferrigno_Incredible_Hulk_1977.jpg'))

films={}
for c in cr:
  k=(c['title'],None if c.get('type')=='tv' else c['year']); f=films.setdefault(k,dict(title=('Mafia! (Jane Austen\'s Mafia!)' if c['title']=='Mafia!' else c['title']),year=c['year'],type=c.get('type','movie'),tmdb=c.get('tmdb'),imdb=c.get('imdb'),poster=c.get('poster'),boxOffice=c.get('boxOffice'),boxOfficeText=c.get('boxOfficeText'),boxOfficeSource=c.get('boxOfficeSource'),credits=[],funFacts=funfacts.get(c['title'],[]),media=media.get(c['title'],[])))
  f['year']=min(f['year'],c['year']); f['poster']=f['poster'] or c.get('poster'); f['imdb']=f['imdb'] or c.get('imdb')
  import re as _r; m=_r.match(r'(\d+ episodes?)\s*…?\s*(.*)',c['role'] or ''); c['role']=f"{m.group(2) or 'Crew'} · {m.group(1)}" if m else c['role']
  c['role']=(c['role'] or '').replace('(also stunts, uncredited)','· Stunts')
  c['role']=re.sub(r'\s*[(,]?\s*(also stunts, )?uncredited\s*\)?','',c['role'] or '',flags=re.I).replace('( ','(').replace('()','').strip(' ,·') or 'Crew'
  if c['title']=='Hot Shots! Part Deux' and c['person'].startswith('Ernie F.'): c['role']='Stunt Coordinator · Second Unit Director'
  if not any(x['person'].split(' (')[0]==c['person'].split(' (')[0] for x in f['credits']): f['credits'].append(dict(person=c['person'],role=c['role'],source=c['source']))
for f in films.values():
  o=OV.get(f"{f['title']}|{f['year'] if f['type']=='movie' else None}")
  if o and not (f['poster'] and __import__('os').path.exists(f['poster'])): f.update({k:v for k,v in o.items() if k in('poster','tmdb')})
fl=sorted(films.values(),key=lambda f:f['year'])
# multi-year TV: years the family worked on the show where known (IMDb/TMDB/family), else full run (Wikidata/TMDB)
TVSPAN={"It's Always Sunny in Philadelphia":(2006,2008),'Entourage':(2004,2007),'Carnivàle':(2003,2005),'Moonlight':(2007,2008),'The Practice':(1997,2000)}  # only credited work years (IMDb credit spans / credited seasons)
TVADDED=0
SEAS=json.load(open('tv_seasons.json'))
SEAS['Carnivàle']=[dict(season=1,years=[2003]),dict(season=2,years=[2005])]
ONLY={'The Practice':{2,4}}  # Noon credited as stunt double on seasons 2 and 4
def _yl(ys): return str(ys[0]) if len(ys)==1 else f"{ys[0]}–{str(ys[-1])[2:]}"
for f in fl:
  if f['type']=='tv' and f['title'] not in TVSPAN and SEAS.get(f['title']):
    S=[x for x in SEAS[f['title']] if f['year'] in x['years']]
    if S: f['seasonsByYear']={str(f['year']):' & '.join(f"Season {x['season']} · {_yl(x['years'])}" for x in S)}
  if f['type']=='tv' and f['title'] in TVSPAN and SEAS.get(f['title']):
    a,b=TVSPAN[f['title']]
    S=[x for x in SEAS[f['title']] if x['years'] and (f['title'] not in ONLY or x['season'] in ONLY[f['title']]) and any(a<=y<=b for y in x['years'])]
    yrs=sorted({y for x in S for y in x['years'] if a<=y<=b})
    if not yrs: continue
    f['years']=yrs;f['year']=yrs[0];TVADDED+=len(yrs)-1
    f['seasonsByYear']={str(y):' & '.join(f"Season {x['season']} · {_yl(x['years'])}" for x in S if y in x['years']) for y in yrs}
    f['seasonSource']='TMDB season/episode air dates'
print('TV year appearances added:',TVADDED)
known=[f for f in fl if f['boxOffice'] and f['type']=='movie']
data=dict(title='The Orsatti Film Archive',people=people,films=fl,milestones=milestones,boxOfficeSummary=dict(total=sum(f['boxOffice'] for f in known),withData=len(known),films=sum(1 for f in fl if f['type']=='movie'),tvShows=sum(1 for f in fl if f['type']=='tv'),note='Worldwide gross from each film\'s Wikipedia infobox; each film counted once; TV series excluded/null.'))
# --- Daredevil years (1920) + Keaton-years enrichment
data['milestones'].append(dict(year=1920,kind='keaton',title='Daredevil years',
 text='At seventeen, Ernie walked out of school and onto the studio lots of Los Angeles. He began as a gofer, then became a stuntman: walking the wings of airplanes in flight, diving off cliffs, and taking the car and boat gags the pictures of the day ate up. This was Hollywood\'s barnstorming moment, when war-surplus Curtiss Jennys and aerial daredevils like Ormer Locklear were turning wing-walking into screen spectacle. "I wanted to be an actor, a director, a cameraman, anything that would identify me with motion pictures," he said. Within two years the daredevil was on Buster Keaton\'s lot.',
 sources=['https://sabr.org/bioproj/person/ernie-orsatti/ (citing The Sporting News, Feb 4, 1932)'],
 photos=[dict(src=C+'WingWalk1.jpg?width=900',caption='Barnstormer Ormer Locklear wing-walking on a Curtiss JN-4D, c. 1919–20 – the stunt era Ernie entered (Ernie not pictured). Smithsonian NASM, public domain',source='https://commons.wikimedia.org/wiki/File:WingWalk1.jpg')]))
for m in data['milestones']:
  if m['title']=='Quitting school for the movies':
    m['text']=('"My interest, as a boy, was in motion pictures and not in baseball… In 1920, I decided to quit school and devote all my time to the picture business." '
     'In 1922 he joined Buster Keaton\'s studio as prop man and bit player – assistant property master on Sherlock Jr. (1924) and The Cameraman (1928), with stunt work on Our Hospitality (1923) and Sherlock Jr. '
     'At 5-foot-7 and 150 pounds he was nearly Keaton\'s double, and in Sherlock Jr.\'s famous motorcycle run he was exactly that. Keaton told the story in 1958: actor Ford West "couldn\'t fall off the motorcycle so I took my assistant prop man… and put my clothes on him to be on the handlebars," while Keaton himself, dressed as West, took the fall. '
     'Ernie also played first base and caught for Keaton\'s ball team (1922–25), until former big-leaguer Turkey Mike Donlin told Keaton the kid could earn more playing baseball than working in pictures.')
    m['sources']=['https://sabr.org/bioproj/person/ernie-orsatti/','https://www.imdb.com/name/nm1108143/','https://www.damfinoroads.com/buster-keaton (Keaton interview with Christopher Bishop, 1958)']
# --- second-generation stories (research round)
THR='https://www.hollywoodreporter.com/news/general-news/ernie-orsatti-stuntman-who-took-quite-the-fall-in-the-poseidon-adventure-dies-at-80-4063318/'
SU='https://stuntsunlimited.com/frank-orsatti-honorary/'
VAR='https://variety.com/2005/scene/people-news/frank-orsatti-1117915927/'
data['milestones']+= [
 dict(year=1968,kind='milestone',title='From freighters to Planet of the Apes',
  text='Frank H. Orsatti was drafted by his father\'s Cardinals, but an injury in training ended that dream. He shipped out with the Merchant Marines and spent ten years working freighters. Back in Los Angeles he took his first stunt job on Planet of the Apes (1968), then worked Rosemary\'s Baby and Bullitt the same year.',
  sources=[SU,'https://www.imdb.com/name/nm0650685/bio/']),
 dict(year=1971,kind='milestone',title='Off the Golden Gate Bridge',
  text='For B.S. I Love You, Frank H. Orsatti jumped off the Golden Gate Bridge. Stunts Unlimited lists it among the defining gags of a career that went on to The Longest Yard, Lethal Weapon 2 and 3, Point Break and Con Air.',
  sources=[SU]),
 dict(year=1972,kind='milestone',title='"We\'ve all come to watch you die."',
  text='Ernie F. Orsatti was cast as an actor in The Poseidon Adventure, playing Terry, the boyfriend of Pamela Sue Martin\'s character. The day before the shoot, Irwin Allen told him he wanted him to do the fall. "I\'m not a stuntman," Ernie said. He did it anyway: hanging from an upside-down table, letting go, and dropping 32 feet onto his back through the ballroom skylight. Paul Stader\'s only advice: "Pick a point, look at it and let go." It knocked him "colder than a cucumber," and they got it in one take. Gene Hackman and Ernest Borgnine came in on their day off with their families. "We\'ve all come to watch you die," Hackman told him, and took pictures. Afterwards, Ernie said, nobody called him an actor again: "you\'re the guy who did the stunt in The Poseidon Adventure, you\'re a stuntman – I wish I\'d found that out years earlier because I\'d be richer."',
  sources=[THR,'https://www.imdb.com/name/nm0650683/bio/'],
  video=dict(id='CPcVgbsSg30',caption='The Poseidon Adventure – Falling Up With Ernie (YouTube: BlaineBingham)',url='https://www.youtube.com/watch?v=CPcVgbsSg30')),
 dict(year=1981,kind='milestone',title='Through the window on Hill Street Blues',
  text='Ernie F. Orsatti was thrown through a window in the Hill Street Blues pilot (1981), the start of three decades coordinating stunts – Hoosiers, Grumpy Old Men, Primal Fear, Fear and Loathing in Las Vegas, Pleasantville, Joe Dirt, Cheaper by the Dozen – and TV from L.A. Law and Picket Fences to Nip/Tuck and Big Love.',
  sources=[THR,'https://www.televisionacademy.com/bios/ernie-f-orsatti']),
]
for p in data['people']:
  if p['name'].startswith('Ernie F.'):
    p['note']=p['note'].rstrip('.')+'. Started in the film industry at sixteen; acted in The Green Berets (1968), The Mechanic (1972) and The Towering Inferno (1974, a firefighter in the glass-elevator rescue) before stunts took over.'
    p.setdefault('noteSources',[]).extend([THR,'https://www.televisionacademy.com/bios/ernie-f-orsatti'])
  if p['name'].startswith('Frank H.'):
    p['note']=p['note'].rstrip('.')+'. Ten years in the Merchant Marines before stunts; jumped off the Golden Gate Bridge for B.S. I Love You; second-unit director on Sherlock Holmes Returns, Stark and Strays.'
    p.setdefault('noteSources',[]).extend([SU,VAR])
# --- Inez Gorman
_inez=dict(name='Inez Gorman',films=[{'title': 'No Questions Asked', 'year': 1951, 'role': 'Minor role', 'imdb': 'https://www.imdb.com/title/tt0043861/'}, {'title': 'Strictly Dishonorable', 'year': 1951, 'role': 'Calpurnia, opera sequence', 'imdb': 'https://www.imdb.com/title/tt0044082/'}, {'title': "Singin' in the Rain", 'year': 1952, 'role': 'Mrs. Simpson', 'imdb': 'https://www.imdb.com/title/tt0045152/'}, {'title': 'Love Is Better Than Ever', 'year': 1952, 'role': 'Mrs. Sperson', 'imdb': 'https://www.imdb.com/title/tt0044852/'}, {'title': 'Dream Wife', 'year': 1953, 'role': 'Secretary', 'imdb': 'https://www.imdb.com/title/tt0045706/'}, {'title': 'Give a Girl a Break', 'year': 1953, 'role': 'Miss Leslie', 'imdb': 'https://www.imdb.com/title/tt0045822/'}],imdb='https://www.imdb.com/name/nm0331075/',birthName='Lillian Inez Gorman',relation='Wife of Ernie Orsatti; mother of Ernie F. and Frank H.',year=1934,years='1912–1986',

 note=('Born October 31, 1912 in Massachusetts, she was a soprano trained at Philadelphia\'s Curtis Institute of Music, where on April 13, 1933 she gave the first performance of Ezra Rachlin\'s Goethe song "Gefunden" in Casimir Hall. '
  'She married Ernie Orsatti in Beverly Hills in September 1934, the year he won the World Series, and they had two sons who became the family\'s stunt dynasty: Ernie F. and Frank H. '
  'Twentieth Century-Fox signed her around 1936 for glamour portraits by Gene Kornman; in January 1937 she was elected an active member of the American Guild of Musical Artists alongside Rose Bampton and John McCormack; and Hal Roach tested her for a vocalist part in Laurel and Hardy\'s Swiss Miss (1938). '
  'In 1945 she sang as Nelson Eddy\'s guest soprano on CBS radio\'s The Electric Hour (March 11, April 8 and June 17). At MGM in the early 1950s she sang Calpurnia in the opera sequence of Strictly Dishonorable opposite Ezio Pinza, and played Mrs. Simpson in Singin\' in the Rain. '
  'In 1936 she sang at the Metropolitan Opera in Wagner\'s Die Meistersinger. '
  'She and Ernie divorced in 1952; in 1953 she married Raymond Earl Pierson, her husband until her death in Glendale on December 6, 1986. Her son Ernie F. remembered the Christmas Eve parties at home, his father cooking for dozens of guests "from show business and the opera world."'),
 noteSources=['https://reed.dur.ac.uk/xtf/view?docId=ark%2F32150_s14x51hj07h.xml','https://sabr.org/bioproj/person/ernie-orsatti/','https://docslib.org/doc/10162088/agma-forum-will-he-held-on-tuesday-january-26-1937-in-room-414-551-fifth-avenue-new-york-city-at-2-30-p','https://catalog.afi.com/Film/6045-SWISS-MISS','https://radiogoldin.library.umkc.edu/ProgramMoreinfo/105785','https://www.radioechoes.com/?genre=OTR-Variety&page=series&series=Nelson+Eddy+The+Electric+Hour','https://catalog.afi.com/Person/72676-Inez-Gorman','https://www.imdb.com/name/nm0331075/ (bio and trivia; the Met appearance is from IMDb trivia and not found in the Met archives search)','https://www.allmovie.com/artist/inez-gorman-an1032206','https://www.imdb.com/name/nm0650683/bio/','https://leadinglightsautographs.com/products/inez-gorman-singer-and-starlet-autograph-and-vintage-photo (dealer listing; also says she sang at the Metropolitan Opera – not found in the Met archives)'],
 photo='photos/fam-inez-fox-1936.jpg',photoCaption='Inez Gorman, 20th Century-Fox publicity portrait, c. 1936. From the Orsatti family collection.',photoSource='From the Orsatti family collection')
_i=[k for k,p in enumerate(data['people']) if p['name']=='Ernie Orsatti'][0]
data['people']=[p for p in data['people'] if p['name']!='Inez Gorman'];data['people'].insert(_i+1,_inez)
# --- Ken photo lead (link only)
for p in data['people']:
  if p['name'].startswith('Ken Orsatti'):
    p['photoLinks']=[l for l in p.get('photoLinks',[]) if 'copcomm' not in l['url']]+[dict(caption='Ken Orsatti with SAG President Patty Duke, c. 1987 (SAG-AFTRA magazine, Spring 2021, p. 71)',url='https://digital.copcomm.com/i/1367665-spring-2021/72')]
# --- Hulk role (family)
for f in data['films']:
  if f['title']=='The Incredible Hulk':
    for c in f['credits']:
      if c['person'].startswith('Frank H.'):c['role']='Stunt double: David Banner (Bill Bixby) & the Hulk · Stunt Coordinator · Director';c['source']='https://stuntsunlimited.com/frank-orsatti-honorary/'
# --- Morris: Bank of Italy lore + Dolley
data['milestones']=[m for m in data['milestones'] if m['title']!='Morris and the Bank of Italy']
data['milestones'].append(dict(year=1913,kind='lore',title='Morris and the Bank of Italy',
 text='Family lore holds that Morris Orsatti, owner of the International Steamship and Railroad Ticket Agency, was close to A.P. Giannini, whose Bank of Italy came to Los Angeles in 1913 and later became Bank of America. Morris\'s agency served the same Italian immigrant families Giannini built his bank on, in the years the Bank of Italy opened its Plaza branch in LA\'s Little Italy.',
 sources=['Orsatti family (Noon Orsatti)','https://sabr.org/bioproj/person/ernie-orsatti/','https://pcad.lib.washington.edu/building/14111/','https://artsandculture.google.com/story/eAWBC2Udnlo3KQ','https://www.occ.gov/about/who-we-are/history/history-of-the-occ/1866-1913/1866-1913-bank-of-america.html']))
for m in data['milestones']:
  if m['title']=='Morris Orsatti and the Prohibition agent' and 'framing' not in m['text']:
    m['text']=m['text'].replace('A federal indictment charged Morris Orsatti','A federal indictment charged Morris Orsatti, the Los Angeles steamship and railroad ticket agent,',1)+' The case cut both ways: in 1923 Dolley, by then California\'s Prohibition chief, was himself accused of framing "Italian steamship agent Morris Orsatti", and was cleared.'
    m.pop('flag',None)
    m['sources']=m['sources']+['https://en.wikipedia.org/wiki/George_Hunter_White (citing Bakersfield Morning Echo, Nov 1, 1923, p. 5)']
# --- research round: 1980s-on
TA='https://www.televisionacademy.com/bios/noon-orsatti';DT='https://www.digitaltrends.com/movies/borderlands-interview-stunts-jimmy-odee-noon-orsatti/'
VO='https://variety.com/2020/film/obituaries-people-news/ernie-f-orsatti-dead-dies-stuntman-poseidon-adventure-1234775752/'
data['milestones']=[m for m in data['milestones'] if m['title'] not in('Two Emmy nominations for Hawkeye','"A land of the real"')]
data['milestones']+=[
 dict(year=2022,kind='milestone',title='Two Emmy nominations for Hawkeye',
  text='Noon Orsatti earned two Primetime Emmy nominations for Marvel\'s Hawkeye in 2022: Outstanding Stunt Coordination for a Comedy Series, shared with Heidi Moneymaker, and Outstanding Stunt Performance for the episode "Echoes." His son Rowbie worked the same series as a stunt performer.',
  sources=[TA,'https://www.televisionacademy.com/shows/hawkeye']),
 dict(year=2001,kind='milestone',title='A land of the real',
  text='Several stunt performers who worked for Noon Orsatti went on to direct: Chad Stahelski (John Wick), David Leitch (Deadpool 2) and Sam Hargrave (Extraction). Noon counts J.J. Perry among the stunt veterans who have made the same move behind the camera, and credits the group\'s attention to detail for the transition. His own approach stayed old school: practical action on the ground, with real cars, real people and real jumps.',
  sources=[DT])]
REXN='Rex Orsatti (Rex Pierson)';REXS='https://www.themoviedb.org/person/1720933-rex-pierson'
REX=[('Rocky III',1982,'tt0084602','Challenger'),('Beverly Hills Cop',1984,'tt0086960','Stunts'),('Road House',1989,'tt0098206','Stunts'),('Lock Up',1989,'tt0097770','Stunts'),('Darkman',1990,'tt0099365','Stunts'),('Another 48 Hrs.',1990,'tt0099044','Barroom fighter'),('The Perfect Weapon',1991,None,'Stunts'),('Necessary Roughness',1991,'tt0102510','Stunts'),('U.S. Marshals',1998,'tt0120873','Stunts'),('BASEketball',1998,'tt0131857','Stunts'),('The Incredible Hulk',None,None,'Stand-in')]
for t,y,tt,r in REX:
  f=next((f for f in data['films'] if f['title']==t),None)
  if not f:
    f=dict(title=t,year=y,type='movie',tmdb=None,imdb='https://www.imdb.com/title/%s/'%tt,poster='posters/%s.jpg'%tt,boxOffice=None,boxOfficeText=None,boxOfficeSource=None,credits=[],funFacts=[],media=[]);data['films'].append(f)
  if not any(c['person']==REXN for c in f['credits']):f['credits'].append(dict(person=REXN,role=r,source=REXS))
for f in data['films']:
  if f['title']=='The Expendables':
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Stunt Coordinator (with Chad Stahelski)';c['source']='https://www.svenskfilmdatabas.se/en/item/?itemid=71940&type=film'
  if f['title']=='Highlander II: The Quickening':
    for c in f['credits']:
      if c['person'].startswith('Frank H.'):c['role']='Stunt Coordinator · Sword Master · Stunts';c['source']='https://catalog.afi.com/Person/53874-Frank-Orsatti'
  if f['title']=='Hawkeye':
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Stunt Coordinator · 2 Emmy nominations (2022)';c['source']=TA
_rex=dict(name=REXN,relation='Half-brother of Ernie F. and Frank H. Orsatti',year=1982,years='',imdb=REXS,
 note='Credited on screen as Rex Pierson, Rex worked stunts through the 1980s and 1990s: Beverly Hills Cop, Road House and Lock Up (the last two alongside his brother Frank), Darkman, Necessary Roughness and U.S. Marshals. He fought Rocky as a "Challenger" in Rocky III, brawled in Another 48 Hrs., and stood in on The Incredible Hulk.',
 noteSources=[VO,'https://www.imdb.com/name/nm0650685/bio/',REXS,'https://www.metacritic.com/person/rex-pierson/','https://www.tvguide.com/celebrities/rex-pierson/credits/3000470832/'],photos=[])
data['people']=[p for p in data['people'] if p['name']!=REXN]
_i=[k for k,p in enumerate(data['people']) if p['name'].startswith('Frank H.')][0];data['people'].insert(_i+1,_rex)
for p in data['people']:
  n=p['name']
  if n.startswith('Ernie F.') and '140' not in p['note']:
    p['note']+=' Over his career he logged some 140 stunt credits, and closed out coordinating 18 episodes of It\'s Always Sunny in Philadelphia (2006–08), Big Love and Furry Vengeance (2010).';p['noteSources'].append(VO)
  if n.startswith('Frank H.') and 'sword master' not in p['note']:
    p['note']=p['note'].replace('stunt coordinator on Serpico and Highlander II','stunt coordinator on Serpico, Lock Up and Highlander II (also its sword master)')
  if n.startswith('Noon') and 'Emmy' not in p['note']:
    p['note']+=' Two 2022 Primetime Emmy nominations for Hawkeye (stunt coordination; stunt performance, "Echoes"). Co-coordinated The Expendables (2010) with Stahelski.';p.setdefault('noteSources',[]).extend([TA,'https://www.svenskfilmdatabas.se/en/item/?itemid=71940&type=film'])
  if n.startswith('Rowbie') and 'Thunderbolts' not in p['note']:
    p['note']='Son of Noon; stunt performer and coordinator. Started young on Charmed (1998), his first show, followed by The Bernie Mac Show (2001); stunts on Hawkeye, Extraction II, Thunderbolts* and Stranger Things (2025); doubled Joe Locke on Agatha All Along and John Lee Ames on Ballard (2025); coordinated Charlie Puth\'s "Loser" music video (2022).';p.setdefault('noteSources',[]).extend(['Orsatti family','https://www.imdb.com/name/nm1769066/'])
# --- Towering Inferno: McQueen (family)
for f in data['films']:
  if f['title']=='The Towering Inferno':
    f['funFacts']=[dict(text='Ernie F. Orsatti played the hero firefighter hanging on to Steve McQueen outside the scenic glass elevator, high above San Francisco, in the film\'s famous elevator rescue.',source='Orsatti family; https://en.wikipedia.org/wiki/Ernie_Orsatti')]
    for c in f['credits']:
      if c['person'].startswith('Ernie F.'):c['role']='Stunts – firefighter hanging on to Steve McQueen outside the scenic elevator'
for p in data['people']:
  if p['name'].startswith('Ernie F.'):p['note']=p['note'].replace('(1974, a firefighter in the glass-elevator rescue)','(1974, the firefighter hanging on to Steve McQueen outside the scenic glass elevator)')
# --- Sky Riders: actor role
for f in data['films']:
  if f['title']=='Sky Riders':
    for c in f['credits']:
      if c['person'].startswith('Ernie F.'):c['role']='Actor (Joe) · Stunt Coordinator';c['source']='https://catalog.afi.com/Catalog/MovieDetailsPrintView/55219'
# --- Dead Men Don't Wear Plaid (family)
for f in data['films']:
  if f['title']=="Dead Men Don't Wear Plaid":
    for c in f['credits']:
      if c['person'].startswith('Ernie F.'):c['role']='Stunt Coordinator';c['source']='Orsatti family; https://www.imdb.com/name/nm0650683/'
    if not any(c['person'].startswith('Noon') for c in f['credits']):f['credits'].append(dict(person='Noon Orsatti',role='Stunts',source='Orsatti family'))
    f['funFacts']=[dict(text='Father and son on one set: Ernie F. coordinated the stunts on Steve Martin\'s noir spoof, and 19-year-old Noon worked them alongside him.',source='Orsatti family')]
# --- Winds of War: Noon's first project (family)
WW='https://en.wikipedia.org/wiki/The_Winds_of_War_(miniseries)'
data['films']=[f for f in data['films'] if f['title']!='The Winds of War']
data['films'].append(dict(title='The Winds of War',year=1980,years=[1980,1981],type='tv',tmdb='https://www.themoviedb.org/tv/42240-the-winds-of-war',imdb='https://www.imdb.com/title/tt0085111/',poster='posters/tt0085111.jpg',boxOffice=None,boxOfficeText=None,boxOfficeSource=WW,
 credits=[dict(person='Noon Orsatti',role='Stunts · first project',source='Orsatti family; '+WW)],
 funFacts=[dict(text='Noon Orsatti\'s first project. Shot from December 1980 to December 1981 at 404 locations, ABC\'s $40 million miniseries aired over seven nights in February 1983 and was seen by 140 million viewers.',source=WW)],media=[]))
for p in data['people']:
  if p['name']=='Noon Orsatti':
    p['year']=1980
    if 'Winds of War' not in p['note']:p['note']=p['note'].replace('Son of Ernie F.; ','Son of Ernie F. His career began on The Winds of War, the epic ABC miniseries shot 1980–81. Stunt coordinator and 2nd-unit director. ',1).replace('81. Stunt coordinator and 2nd-unit director. stunt coordinator / 2nd-unit director.','81. Stunt coordinator and 2nd-unit director.');p.setdefault('noteSources',[]).append(WW)
# --- Noon early years (family)
for f in data['films']:
  if f['title']=='The Winds of War':
    f['funFacts'][0]['text']=f['funFacts'][0]['text'].replace("Noon Orsatti's first project.","Noon Orsatti's first project, at 18.")
for p in data['people']:
  if p['name']=='Noon Orsatti' and 'Bruce Weber' not in p['note']:
    p['note']=p['note'].replace('the epic ABC miniseries shot 1980–81.','the epic ABC miniseries shot 1980–81, when he was 18. Early on he also booked a run of national commercials – McDonald\'s, Sara Lee, Polaroid and more.',1)
data['milestones']=[m for m in data['milestones'] if m['title']!='In front of Bruce Weber\'s camera']
data['milestones'].append(dict(year=1987,kind='milestone',title='In front of Bruce Weber\'s camera',
 text='Father and son, Ernie F. and Noon Orsatti sat together for a photo shoot with fashion photographer Bruce Weber. Noon also turns up in Weber\'s Oscar-nominated Chet Baker documentary Let\'s Get Lost (1988).\n\nThe horseback-vaulting picture below became one of Weber\'s published fine-art prints, "Stuntmen, Point Conception Beach, Santa Barbara, CA, 1987." Galería Alta, which sells it as a signed gelatin-silver print, says it was made on the beach in 1987 for a commercial sitting, with the stuntmen in Calvin Klein clothes, and that "the frame outlived its assignment."',
 sources=['Orsatti family','https://catalog.afi.com/Film/58169-LET\'S-GET-LOST','https://galeriaalta.com/artists/bruceweber/stuntmen-point-conception-beach-santa-barbara-ca/1987/']))
# --- Up Your Teddy Bear: Noon at 6 (family correction; replaces earlier A Guide for the Married Man attribution)
data['films']=[f for f in data['films'] if f['title'] not in ('A Guide for the Married Man','Up Your Teddy Bear','The Seduction of a Nerd')]
data['films'].append(dict(title='The Seduction of a Nerd',year=1970,type='movie',tmdb='https://www.themoviedb.org/movie/124827-up-your-teddy-bear',imdb='https://www.imdb.com/title/tt0066099/',poster='posters/seduction-of-a-nerd.jpg',boxOffice=None,boxOfficeText=None,boxOfficeSource=None,
 credits=[dict(person='Noon Orsatti',role='Child performer',source='Orsatti family')],funFacts=[dict(text="Noon's first time on set, age 6. Noon joined SAG in 1969 while filming it. The Wally Cox and Julie Newmar comedy was also released as Up Your Teddy Bear, Hot Mother, Mother and The Toy Grabbers.",source='Orsatti family; https://www.imdb.com/title/tt0066099/')],media=[]))
for p in data['people']:
  if p['name']=='Noon Orsatti' and 'Seduction of a Nerd' not in p['note']:
    p['note']=p['note'].replace('His career began on','He first stepped onto a set at six, filming The Seduction of a Nerd (released 1970), and joined the Screen Actors Guild in 1969; his career proper began on',1)
# --- Freddy (family)
EL='A Nightmare on Elm Street 4: The Dream Master'
for f in data['films']:
  if f['title']==EL:
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Stunt double: Freddy Krueger (Robert Englund)';c['source']='Orsatti family (Noon Orsatti); credited as stunt player, https://catalog.afi.com/Catalog/moviedetails/58990'
    f['funFacts']=[dict(text='Noon doubled Freddy Krueger – and Robert Englund trusted him with more than the stunts.',source='Orsatti family')]
data['milestones']=[m for m in data['milestones'] if m['title']!='"The only one that truly understands Freddy"']
data['milestones'].append(dict(year=1988,kind='milestone',title='"The only one that truly understands Freddy"',
 text='On A Nightmare on Elm Street 4: The Dream Master, Noon Orsatti doubled Freddy Krueger. Robert Englund told him, "You\'re the only one that truly understands Freddy" – and left Noon on set to deliver Freddy\'s dialogue and play the scenes on camera himself.',
 sources=['Orsatti family (Noon Orsatti)','https://catalog.afi.com/Catalog/moviedetails/58990 (Noon credited as stunt player; Kevin J. Redzinski is credited as Freddy stunt double/stand-in)']))
# --- Donor (family)
for f in data['films']:
  if f['title']=='Donor' and not any(c['person'].startswith('Noon') for c in f['credits']):
    f['credits'].append(dict(person='Noon Orsatti',role='Stunts',source='Orsatti family'))
# --- Point Break (family)
for f in data['films']:
  if f['title']=='Point Break':
    if not any(c['person'].startswith('Noon') for c in f['credits']):
      f['credits'].append(dict(person='Noon Orsatti',role='Stunt double: Keanu Reeves (gas station fight)',source='Orsatti family'))
    f['funFacts']=[dict(text='Noon doubled Keanu Reeves in the gas station fight with Patrick Swayze – with his uncle Frank H. also on the stunt crew.',source='Orsatti family')]
# --- Red Shoe Diaries (family)
for f in data['films']:
  if f['title']=='Red Shoe Diaries':
    f['years']=list(range(1992,1998))
    for c in f['credits']:
      if c['person'].startswith(('Noon','Ernie F.')):c['role']='Stunt Coordinator (entire series)';c['source']='Orsatti family'
# --- Sleepwalkers (family)
for f in data['films']:
  if f['title']=='Sleepwalkers':
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Stunt double: Brian Krause';c['source']='Orsatti family; https://www.themoviedb.org/movie/11428-sleepwalkers'
    f['funFacts']=[dict(text="Noon Orsatti was in full prosthetics doubling Brian Krause when he was let off set early to race to the hospital for the birth of his son, Rowbie Orsatti – the family's fourth generation of stunt performers.",source='Orsatti family')]
# --- Benny & Joon, Grumpy Old Men (family)
for f in data['films']:
  if f['title']=='Benny & Joon':
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Stunt Coordinator · Stunt double: Johnny Depp';c['source']='Orsatti family; https://catalog.afi.com/Person/289861-Noon-Orsatti'
    f['funFacts']=[dict(text="Noon Orsatti doubled Johnny Depp – and he's the one on screen in the famous diner juggling scene.",source='Orsatti family')]
  if f['title']=='Grumpy Old Men':
    for c in f['credits']:
      if c['person'].startswith('Ernie F.') and 'Second Unit' not in c['role']:c['role']=c['role']+' · Second Unit Director';c['source']='Orsatti family; '+c.get('source','')
# --- Hot Shots! Part Deux: Cryer (family)
for f in data['films']:
  if f['title']=='Hot Shots! Part Deux':
    for c in f['credits']:
      if c['person'].startswith('Noon') and 'Cryer' not in c['role']:c['role']='Stunts · Stunt double: Jon Cryer';c['source']='Orsatti family; '+c.get('source','')
# --- Surf Ninjas (family)
for f in data['films']:
  if f['title']=='Surf Ninjas':
    for c in f['credits']:
      if c['person'].startswith('Ernie F.'):c['role']='Stunt Coordinator';c['source']='Orsatti family; https://catalog.afi.com/Person/218285-Ernie-Orsatti'
# --- Tall Tale (family)
for f in data['films']:
  if f['title']=='Tall Tale':
    for c in f['credits']:
      if c['person'].startswith('Ernie F.'):c['role']='Stunt Coordinator · Second Unit Director';c['source']='https://variety.com/1995/film/reviews/tall-tale-the-unbelievable-adventures-of-pecos-bill-1200441007/; https://www.imdb.com/title/tt0111359/fullcredits/'
    f['credits']=[c for c in f['credits'] if not c['person'].startswith('Noon')]+[dict(person='Noon Orsatti',role='Stunts · Additional Stunt Coordinator',source='https://www.imdb.com/title/tt0111359/fullcredits/; Orsatti family')]
    f['media']=[x for x in f.get('media',[]) if x.get('url')!='https://variety.com/1995/film/reviews/tall-tale-the-unbelievable-adventures-of-pecos-bill-1200441007/']+[dict(type='link',title='Variety review (Mar 19, 1995)',url='https://variety.com/1995/film/reviews/tall-tale-the-unbelievable-adventures-of-pecos-bill-1200441007/',note='Joe Leydon calls it "a lavishly produced, robustly entertaining Old West fantasy"; credits list "second unit director/stunt coordinator, Ernie Orsatti."')]
# --- Larger Than Life (family)
for f in data['films']:
  if f['title']=='Larger Than Life' and not any(c['person'].startswith('Noon') for c in f['credits']):
    f['credits'].append(dict(person='Noon Orsatti',role='Stunt double: Matthew McConaughey',source='Orsatti family'))
# --- Bilko / Trial and Error / Love Bug (family)
for f in data['films']:
  r={'Sgt. Bilko':'Stunts','Trial and Error':'Stunts','The Love Bug':'Stunt driver (Herbie)'}.get(f['title'])
  if r and f['year'] in (1996,1997) and not any(c['person'].startswith('Noon') for c in f['credits']):
    f['credits'].append(dict(person='Noon Orsatti',role=r,source='Orsatti family'))
  if f['title']=='The Love Bug' and f['year']==1997:
    f['funFacts']=[dict(text='Noon Orsatti drove Herbie – with his father Ernie F. coordinating the stunts.',source='Orsatti family')]
# --- City of Industry (family)
for f in data['films']:
  if f['title']=='City of Industry' and not any(c['person'].startswith('Noon') for c in f['credits']):
    f['credits'].append(dict(person='Noon Orsatti',role='Additional Stunt Coordinator',source='Orsatti family'))
# --- Noon DGA card (family)
data['milestones']=[m for m in data['milestones'] if m['title']!='Noon earns his DGA card']
data['milestones'].append(dict(year=2001,kind='milestone',title='Noon earns his DGA card',
 text='Noon Orsatti earned his Directors Guild of America card as second unit director on Stop at Nothing (2001).',sources=['Orsatti family (Noon Orsatti)']))
for f in data['films']:
  if f['title']=='Stop at Nothing':
    f['funFacts']=[dict(text='Noon Orsatti earned his DGA card here, as second unit director.',source='Orsatti family (Noon Orsatti)')]
# --- Ernie F. & Frank H. DGA cards (family)
data['milestones']=[m for m in data['milestones'] if m['title'] not in ('Ernie F. earns his DGA card','Frank H. earns his DGA card')]
data['milestones'].append(dict(year=1981,kind='milestone',title='Ernie F. earns his DGA card',
 text='Ernie F. Orsatti earned his Directors Guild of America card on Underground Aces (1981).',sources=['Orsatti family']))
for f in data['films']:
  if f['title']=='Underground Aces':
    f['funFacts']=[dict(text='Ernie F. Orsatti earned his DGA card here.',source='Orsatti family')]
# --- Noon doubles Dave Sheridan (family)
for f in data['films']:
  if f['title']=='Frank McKlusky, C.I.' and not any(c['person'].startswith('Noon') for c in f['credits']):
    f['credits'].append(dict(person='Noon Orsatti',role='Stunt double: Frank McKlusky (Dave Sheridan)',source='Orsatti family'))
# --- Carnivale (Noon) & Cheaper by the Dozen (Rowbie) (family)
for f in data['films']:
  if f['title']=='Carnivàle' and not any(c['person'].startswith('Noon') for c in f['credits']):
    f['credits'].append(dict(person='Noon Orsatti',role='Additional Stunt Coordinator',source='Orsatti family'))
  if f['title']=='Cheaper by the Dozen' and f['year']==2003:
    if not any(c['person'].startswith('Rowbie') for c in f['credits']):
      f['credits'].append(dict(person='Rowbie Orsatti',role='Stunts',source='Orsatti family'))
    f['funFacts']=[x for x in f.get('funFacts',[]) if 'moon bounce' not in x['text']]+[dict(text='As a kid, Rowbie Orsatti tested many of the gags off camera for the child actors, and he was in the moon bounce scene with Steve Martin.',source='Orsatti family')]
# --- LXG (Ernie F.) (family)
for f in data['films']:
  if f['title']=='The League of Extraordinary Gentlemen' and not any(c['person'].startswith('Ernie F.') for c in f['credits']):
    f['credits'].append(dict(person='Ernie F. Orsatti (1940–2020)',role='Stunt Coordinator · Second Unit Director',source='Orsatti family'))
# --- Just Married (Noon) (family)
for f in data['films']:
  if f['title']=='Just Married' and not any(c['person'].startswith('Noon') for c in f['credits']):
    f['credits'].append(dict(person='Noon Orsatti',role='Stunts',source='Orsatti family'))
# --- Entourage (Noon) (family + IMDb)
for f in data['films']:
  if f['title']=='Entourage' and not any(c['person'].startswith('Noon') for c in f['credits']):
    f['credits'].append(dict(person='Noon Orsatti',role='Stunt coordinator / stunt driver (5 eps, 2005–2007)',source='Orsatti family; https://www.imdb.com/title/tt0387199/fullcredits/'))
# --- Charmed: Noon takes over (family)
CH=("Charmed was a family show. Ernie F. Orsatti coordinated its stunts from the start, Rowbie Orsatti got his first screen credit on it in 1998, and in season 3 Noon Orsatti took over from his father and ran the stunts – and directed second unit – through the 2006 series finale, about 128 episodes. After Charmed ended, Noon turned his focus back to feature films. "
 "Eight seasons of witches, demons and weekly fights made Charmed a training ground: Noon brought in performers who were just starting out, and a generation of stunt people launched their careers on his set.")
data['milestones']=[m for m in data['milestones'] if m['title']!='Noon takes over Charmed']
for m in data['milestones']:
  if m['title'].endswith('first credit: Charmed'):
    m['title']='Charmed: a family show';m['text']=CH;m['sources']=list(m.get('sources',[]))+['Orsatti family (Noon Orsatti)']
for f in data['films']:
  if f['title']=='Charmed':
    f['years']=list(range(1998,2006))
    f['seasonsByYear']={str(1998+i):'Season %d · %d–%s'%(i+1,1998+i,str(1999+i)[2:]) for i in range(8)}
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Stunt Coordinator (~128 episodes, through the finale)';c['source']='Orsatti family (Noon Orsatti)'
      if c['person'].startswith('Ernie F.'):c['role']='Stunt Coordinator · 37 episodes (seasons 1–2)'
for p in data['people']:
  if p['name']=='Noon Orsatti' and 'Charmed' not in p['note']:
    p['note']+=' Took over Charmed from his father in season 3 and coordinated it through the 2006 finale – about 128 episodes – launching the careers of many young stunt performers.'
# --- Pleasantville (family)
for f in data['films']:
  if f['title']=='Pleasantville':
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Additional Stunt Coordinator';c['source']='Orsatti family; '+c['source']
# --- Fallen (family)
for f in data['films']:
  if f['title']=='Fallen' and f['year']==1998 and not any(c['person'].startswith('Noon') for c in f['credits']):
    f['credits'].append(dict(person='Noon Orsatti',role='Stunts',source='Orsatti family'))
# --- one photo, one home: each photo appears in only its best-matching section
OWNER={'fam-cardinals-1934-team.jpg':'M:Gashouse Gang','fam-ernie-batting.jpg':'M:Best season','fam-ernie-ballpark-friends.jpg':'P:Ernie Orsatti','ernie-goudey-1933-pd.jpg':'M:MLB debut','fam-ruth-1934-ws.jpg':"M:Babe Ruth's bat",'Marie_McDonald.jpg':'M:"Husbands'}  # ernie-action.jpg dropped: duplicate of Ernie bio portrait crop
def _key(src):return src.split('/')[-1].split('?')[0]
def _ok(src,who):
  o=OWNER.get(_key(src));return o is None or who.startswith(o)
for p in data['people']:
  p['photos']=[x for x in p.get('photos',[]) if _ok(x['src'],'P:'+p['name'])]
for m in data['milestones']:
  if m.get('photos'):m['photos']=[x for x in m['photos'] if _ok(x['src'],'M:'+m['title'])]
# --- 87eleven & Rambo (Noon) (family + IMDb)
data['milestones']=[m for m in data['milestones'] if m['title']!='An original 87eleven member']
data['milestones'].append(dict(year=1997,kind='milestone',title='An original 87eleven member',
 text='Noon Orsatti was one of the original members of 87eleven, the stunt team formed by Chad Stahelski and David Leitch in 1997 that went on to reshape Hollywood action.',sources=['Orsatti family','https://en.wikipedia.org/wiki/87Eleven_Entertainment']))
for f in data['films']:
  if f['title']=='Rambo' and f['year']==2008:
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Second Unit Stunt Coordinator';c['source']='Orsatti family; https://www.imdb.com/name/nm0650687/'
# --- Angels & Demons (Noon) (family)
for f in data['films']:
  if f['title']=='Angels & Demons':
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Stunts · Stunt double: Ewan McGregor (final fire burn)';c['source']='Orsatti family; https://www.themoviedb.org/person/1407364-noon-orsatti?language=en-US'
    f['funFacts']=[x for x in f.get('funFacts',[]) if 'fire burn' not in x['text']]+[dict(text='Noon Orsatti doubled Ewan McGregor for the film\'s final fire burn.',source='Orsatti family')]
# --- The Expendables (Noon) (family + IMDb)
for f in data['films']:
  if f['title']=='The Expendables':
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Co-Stunt Coordinator · Second Unit Director';c['source']='Orsatti family; https://www.imdb.com/name/nm0650687/'
# --- Trespass (Rowbie) (family)
for f in data['films']:
  if f['title']=='Trespass' and f['year']==2011 and not any(c['person'].startswith('Rowbie') for c in f['credits']):
    f['credits'].append(dict(person='Rowbie Orsatti',role='Stunts',source='Orsatti family'))
# --- Ride Along (2014) is Noon's, not Ride Along 2 (family)
for f in data['films']:
  if f['title']=='Ride Along 2':f['credits']=[c for c in f['credits'] if not c['person'].startswith('Noon')]
  if f['title']=='Ride Along' and f['year']==2014 and not any(c['person'].startswith('Noon') for c in f['credits']):
    f['credits'].insert(0,dict(person='Noon Orsatti',role='Stunt Coordinator',source='Orsatti family'))
data['films']=[f for f in data['films'] if f['credits']]
# --- Hawkeye (Noon) (family + IMDb)
for f in data['films']:
  if f['title']=='Hawkeye':
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Co-Stunt Coordinator · 6 episodes · 2 Emmy nominations (2022)';c['source']='Orsatti family; https://www.imdb.com/name/nm0650687/'
# --- Extraction (2020) (Noon) (family)
if not any(f['title']=='Extraction' and f['year']==2020 for f in data['films']):
  data['films'].append(dict(title='Extraction',year=2020,type='movie',tmdb='https://www.themoviedb.org/movie/545609-extraction',imdb='https://www.imdb.com/title/tt8936646/',poster='posters/tt8936646.jpg',boxOffice=None,boxOfficeText=None,boxOfficeSource=None,
    credits=[dict(person='Noon Orsatti',role='Stunt Coordinator (reshoots)',source='Orsatti family')],funFacts=[],media=[]))
# --- Profiler / The Pretender / The Practice (IMDb, TVmaze, family)
EF='Ernie F. Orsatti (1940–2020)'
def _film(t,y,typ,tm,poster,credits):
  f=next((f for f in data['films'] if f['title']==t and (f['type']==typ)),None)
  if not f:
    f=dict(title=t,year=y,type=typ,tmdb=tm,imdb=None,poster=poster,boxOffice=None,boxOfficeText=None,boxOfficeSource=None,credits=[],funFacts=[],media=[]);data['films'].append(f)
  for c in credits:
    if not any(x['person'].split(' (')[0]==c['person'].split(' (')[0] for x in f['credits']):f['credits'].append(c)
    else:
      for x in f['credits']:
        if x['person'].split(' (')[0]==c['person'].split(' (')[0] and c.get('force'):x.update({k:v for k,v in c.items() if k!='force'})
  return f
_film('Profiler',1996,'tv','https://www.themoviedb.org/tv/2651-profiler','posters/profiler-s1.jpg',[
 dict(person=EF,role='Stunt coordinator (19 eps, 1996–1998)',source='Orsatti family; https://www.imdb.com/title/tt0115322/fullcredits/'),
 dict(person='Noon Orsatti',role='Stunt coordinator (11 eps, 1997–1998)',source='Orsatti family; https://www.imdb.com/title/tt0115322/fullcredits/')])
_film('The Pretender',1997,'tv','https://www.themoviedb.org/tv/1706-the-pretender','posters/the-pretender-s2.jpg',[
 dict(person=EF,role='Stunt coordinator (3 eps, 1997–1999)',source='Orsatti family; https://www.tvmaze.com/people/97987/ernie-f-orsatti'),
 dict(person='Noon Orsatti',role='Stunt coordinator (1 ep, 1998)',source='Orsatti family; https://www.tvmaze.com/people/97988/noon-orsatti')])
_film('The Practice',1997,'tv',None,None,[dict(person=EF,role='Stunt coordinator (1 ep, 2002)',source='Orsatti family; https://www.tvmaze.com/people/97987/ernie-f-orsatti')])
for f in data['films']:
  if f['title']=='The Practice':
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Stunt double (seasons 2–4, 1997–2000)'
TVP2={'Profiler':{1996:(1,'1996–97','posters/profiler-s1.jpg'),1997:(2,'1997–98','posters/profiler-s2.jpg'),1998:(3,'1998–99','posters/profiler-s3.jpg')},
 'The Pretender':{1996:(1,'1996–97','posters/the-pretender-s1.jpg'),1997:(2,'1997–98','posters/the-pretender-s2.jpg'),1998:(3,'1998–99','posters/the-pretender-s3.jpg'),1999:(4,'1999–2000','posters/the-pretender-s4.jpg'),2000:(4,'1999–2000','posters/the-pretender.jpg')},
 'The Practice':{1997:(2,'1997–98','posters/the-practice-s2.jpg'),1998:(3,'1998–99','posters/the-practice-s3.jpg'),1999:(4,'1999–00','posters/the-practice-s4.jpg'),2000:(4,'1999–00','posters/tt0118437.jpg'),2002:(6,'2001–02','posters/the-practice-s6.jpg')}}
for f in data['films']:
  if f['title'] in TVP2 and f['type']=='tv':
    m=TVP2[f['title']];f['years']=sorted(m);f['year']=min(m)
    f['seasonsByYear']={str(y):'Season %d · %s'%v[:2] for y,v in m.items()}
    f['postersByYear']={str(y):v[2] for y,v in m.items()};f['poster']=m[min(m)][2]
# --- Captain America: Civil War (Noon) (family)
_film('Captain America: Civil War',2016,'movie','https://www.themoviedb.org/movie/271110-captain-america-civil-war','posters/tt3498820.jpg',[dict(person='Noon Orsatti',role='Stunts',source='Orsatti family')])
# --- Noon hiatus card (family)
data['milestones']=[m for m in data['milestones'] if m['title']!='A personal hiatus']
data['milestones'].append(dict(year=2012,kind='business',title='A personal hiatus',text='After finishing work on Ride Along around 2012, Noon Orsatti stepped away from the business for a personal, life-changing adventure. He returned around 2015, when he was asked to work on Captain America: Civil War.',sources=['Orsatti family']))
# --- Rowbie full filmography (IMDb via TV Guide/Metacritic/TMDB; family)
RS='https://www.imdb.com/name/nm1769066/'
RW=lambda r='Stunts':dict(person='Rowbie Orsatti',role=r,source=RS)
for t,y,typ,tm,po in [('The Accountant',2016,'movie','302946-the-accountant','the-accountant'),('Grown Ups 2',2013,'movie','109418-grown-ups-2','grown-ups-2'),('In Time',2011,'movie','49530-in-time','in-time'),('Drive Angry',2011,'movie','47327-drive-angry','drive-angry'),('The Cat in the Hat',2003,'movie','10588-the-cat-in-the-hat','the-cat-in-the-hat'),('Rebel',2021,'tv','111261-rebel','rebel-2021'),('All Night',2018,'tv','75966-all-night','all-night-2018'),('Family Tools',2013,'tv','45042-family-tools','family-tools'),('Standoff',2006,'tv','630-standoff','standoff')]:
  _film(t,y,typ,'https://www.themoviedb.org/%s/%s'%('movie' if typ=='movie' else 'tv',tm),'posters/%s.jpg'%po,[RW()])
_film('Secret Headquarters',2022,'movie','https://www.themoviedb.org/movie/791155-secret-headquarters','posters/secret-headquarters.jpg',[RW('Stunt rigger')])
for t in ('Avengers: Endgame','Stolen','The Closer','Entourage','Carnivàle'):
  f=next((f for f in data['films'] if f['title']==t),None)
  if f and not any(c['person'].startswith('Rowbie') for c in f['credits']):f['credits'].append(RW())
# --- J.J. Perry & Noon photos on 'A land of the real'
for m in data['milestones']:
  if m['title']=='A land of the real':
    m['thumbs']=[dict(src='photos/noon-tmdb.jpg',caption='Noon Orsatti',source='https://www.themoviedb.org/person/1407364-noon-orsatti'),dict(src='photos/jj-perry.jpg',caption='J.J. Perry',source='https://www.themoviedb.org/person/131532-j-j-perry')]
    m['text']='Several stunt performers who worked for Noon Orsatti went on to direct: Chad Stahelski (John Wick), David Leitch (Deadpool 2), Sam Hargrave (Extraction) and J.J. Perry (Day Shift). Noon credits their attention to detail for the transition. His own approach stayed old school: practical action on the ground, with real cars, real people and real jumps.'
    m['sources']=['https://www.digitaltrends.com/movies/borderlands-interview-stunts-jimmy-odee-noon-orsatti/','Orsatti family']
# --- You're Cordially Invited (Rowbie) (family)
for f in data['films']:
  if f['title']=="You're Cordially Invited":
    for c in f['credits']:
      if c['person'].startswith('Rowbie'):c['role']='Stunts · Stunt Coordinator (reshoots)';c['source']='Orsatti family; https://www.imdb.com/name/nm1769066/'
# --- Thunderbolts* (Noon) (family + IMDb)
for f in data['films']:
  if f['title']=='Thunderbolts*':
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Second Unit Stunt Coordinator';c['source']='Orsatti family; https://www.imdb.com/name/nm0650687/'
# --- The Runarounds (Noon) (family)
for f in data['films']:
  if f['title']=='The Runarounds' and not any(c['person'].startswith('Noon') for c in f['credits']):
    f['credits'].append(dict(person='Noon Orsatti',role='Stunt Driver',source='Orsatti family'))
# --- Fort Valor (Noon) (family)
for f in data['films']:
  if f['title']=='Fort Valor' and not any(c['person'].startswith('Noon') for c in f['credits']):
    f['credits'].append(dict(person='Noon Orsatti',role='Stunt Coordinator',source='Orsatti family'))
# --- Music videos: Pressure 4-5, Peaches (family)
for t,y,yt,yttitle,cr,ff in [
 ('Pressure 4-5: Beat the World',2001,'KjvesZw-XtQ','Pressure 4-5 – Beat The World',[dict(person='Noon Orsatti',role='Stunts',source='Orsatti family')],[]),
 ('The Presidents of the United States of America: Peaches',1995,'3GCrzjVdmSg','The Presidents of the United States of America – Peaches (Official HD Music Video)',[dict(person='Ernie F. Orsatti (1940–2020)',role='Stunt Coordinator',source='Orsatti family')],[dict(text='This ninja-fight video is where Chad Stahelski began working with the Orsattis on a regular basis.',source='Orsatti family')])]:
  if not any(f['title']==t for f in data['films']):
    data['films'].append(dict(title=t,year=y,type='music_video',tmdb=None,imdb=None,poster='posters/yt-%s.jpg'%yt,boxOffice=None,boxOfficeText=None,boxOfficeSource=None,credits=cr,funFacts=ff,media=[dict(type='youtube',title=yttitle,url='https://www.youtube.com/watch?v='+yt,id=yt)]))
# --- Ernie F.: Dodgers scouting & Valley College (family + Valley Times)
VT='https://calisphere.org/item/1b436e5952a6ff3776783e5fa5e461e0/'
data['milestones']=[m for m in data['milestones'] if m['title']!='Scouted by the Dodgers']
data['milestones'].append(dict(year=1958,kind='baseball',title='Scouted by the Dodgers',
 text='Baseball ran in the family. Right out of high school, Ernie F. Orsatti was scouted by the Los Angeles Dodgers. By 1961 he was patrolling the outfield for the Los Angeles Valley College Monarchs, where the Valley Times singled him out as the son of the former major league star – Ernie Orsatti Sr., who played for the St. Louis Cardinals from 1927 to 1935 and won two World Series titles.',
 sources=['Orsatti family',VT],
 thumbs=[dict(src='photos/fam-ernie-valley-baseball.jpg',caption='Ernie F. Orsatti, Valley College outfielder, c. 1961',source='Orsatti family')]))
# --- Frank Orsatti with MGM/Keaton group, c. 1935 (family + Calisphere)
for m in data['milestones']:
  if m['title']=='Frank P. Orsatti opens the Orsatti Agency':
    m['thumbs']=[dict(src='photos/frank-orsatti-mgm-group.jpg',caption='John Gilbert with Hal Roach, Norma Talmadge, Eddie Mannix, Marie Prevost, Buster Keaton, Paul Bern, Irving Thalberg, Frank Orsatti, E.B. Patrick, Edmund Goulding, Norma Shearer and Beatrice Lillie, late 1920s–early 1930s',source='Orsatti family; https://calisphere.org/item/41436b1bb7365f4b96de619d26be1694/'),dict(src='photos/frank-orsatti-mgm-group-reverse.jpg',caption="Reverse of the print: the archive's typed caption naming F. Orsatti, filed January 1936",source='Orsatti family')]
    for x in ['Orsatti family','https://calisphere.org/item/41436b1bb7365f4b96de619d26be1694/']:
      if x not in m['sources']:m['sources'].append(x)
    m['text']+=' The agency climbed the Sunset Strip as it grew: from 7608 Sunset to 9000 and 9121 Sunset in the 1930s, then 9130 Sunset Boulevard in the 1940s. Around 1950 it moved to 300 S. Beverly Drive in Beverly Hills, its home into the 1960s.'
    m['thumbs'].append(dict(src='photos/orsatti-co-9000-sunset-1930s.jpg',caption='Orsatti & Co. on Sunset Boulevard, 1930s.',source='USC Libraries / California Historical Society (CC BY); https://calisphere.org/item/618dc1328aa7dc94178f21e24db1bc90/'))
    for x in ['Film Daily Year Book and Radio Annual, via Media History Digital Library: https://lantern.mediahist.org/','USC Libraries / California Historical Society (CC BY): https://calisphere.org/item/618dc1328aa7dc94178f21e24db1bc90/']:
      if x not in m['sources']:m['sources'].append(x)
# --- Ernie Sr. 1964 photo (family + UCLA LA Times archive via Calisphere)
for p in data['people']:
  if p['name']=='Ernie Orsatti':
    p['thumbs']=[dict(src='photos/ernie-sr-1964-musial.jpg',caption='Ernie Orsatti Sr. in 1964, reading that Stan Musial quit a year too soon',source='Orsatti family; https://calisphere.org/item/ark:/21198/zz0002srjc/')]
# --- Jesse "Cheesy" Orsatti & the Caress kidnapping (family + LAPL/Calisphere, People v. Frank, J.H. Graham)
data['milestones']=[m for m in data['milestones'] if m['title']!='The Caress kidnapping trial']
data['milestones'].append(dict(year=1932,kind='mob',title='The Caress kidnapping trial',
 text='The family had its Prohibition-era wild side. As early as 1923, Jesse "Cheesy" Orsatti, brother of agent Frank P. Orsatti, co-owned the Cabaria Cafe on North Main Street with gambler Les Bruneman. He later joined a gang led by Ralph Sheldon, a Capone mob veteran from Chicago. In December 1930, Hollywood bookmaker E.L. "Zeke" Caress, a part-owner of the Agua Caliente resort, was kidnapped with his wife and held for $50,000 ransom. The trial opened in Los Angeles on February 1, 1932, and ran until March 4; Jesse Orsatti, Ralph Sheldon and Louis Frank were convicted, and Jesse was sentenced to 10 years at San Quentin. The Caresses were held at a house at 4700 Templeton Street in El Sereno. Even after the Long Beach shootout, the gang collected $20,000 by threatening to cut off Mrs. Caress\'s ears. Jerry Giesler led the defense. A fourth man, Joseph P. Baillie, was convicted and sentenced to life in October 1932. That April, prosecutors uncovered a plot to kidnap Sheriff Traeger, Undersheriff Biscailuz and a jailer to free Sheldon and Frank; DA Buron Fitts blamed Chicago gangsters and had the pair moved to San Quentin.',
 sources=['Orsatti family','https://calisphere.org/item/ba17b837ed40fe4ef226b248f4880b64/','https://openjurist.org/132/calapp/360/people-v-frank-3295572','https://jhgraham.com/2017/03/23/george-leslie-les-bruneman-1897-1937/','AP, Capital Journal (Salem, OR), March 5, 1932 verdict; AP, Capital Journal, April 19, 1932 escape plot: https://oregonnews.uoregon.edu/lccn/sn90066132/1932-04-19/ed-1/seq-7.pdf','Jonathan Marshall, Mexico and the International Narcotics Traffic, 1920-1976: https://www.researchgate.net/profile/Jonathan-Marshall-8/publication/343815415_Mexico_and_the_International_Narcotics_Traffic_1920-1976/links/5f5be5e5299bf1d43cfc9ad2/Mexico-and-the-International-Narcotics-Traffic-1920-1976.pdf'],
 thumbs=[dict(src='photos/jesse-orsatti-caress-trial-1932.jpg',caption='Jesse "Cheesy" Orsatti (labeled) at the opening of the Caress kidnapping trial, Los Angeles, February 1, 1932',source='Orsatti family; https://calisphere.org/item/ba17b837ed40fe4ef226b248f4880b64/'),dict(src='photos/cabaria-cafe-raid-1923-clipping.jpg',caption='Vice Squad Again Raids Cabaria Cafe, 1923: co-owner Jesse Orsatti arrested; partner Les Bruneman was arrested in an earlier raid.',source='https://jhgraham.com/2017/03/23/george-leslie-les-bruneman-1897-1937/')]))
for p in data['people']:
  if p['name']=='Frank P. Orsatti (agent)' and 'Cheesy' not in p['note']:
    p['note']+=' His brother Jesse "Cheesy" Orsatti was convicted in 1932 in the Caress kidnapping case and sent to San Quentin.'
    p['noteSources']=list(p.get('noteSources',[]))+['Orsatti family','https://openjurist.org/132/calapp/360/people-v-frank-3295572']
# --- Noon on In Time & Drive Angry (family)
for f in data['films']:
  if f['title'] in ('In Time','Drive Angry') and f['year']==2011 and not any(c['person'].startswith('Noon') for c in f['credits']):
    f['credits'].insert(0,dict(person='Noon Orsatti',role='Stunts',source='Orsatti family'))
# --- Charmed (Noon) (family)
for f in data['films']:
  if f['title']=='Charmed':
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Stunt Coordinator · Second Unit Director (~128 episodes, through the finale)';c['source']='Orsatti family'
for p in data['people']:
  if p['name']=='Noon Orsatti' and 'second unit on Charmed' not in p['note']:
    p['note']=p['note'].replace('After Charmed ended in 2006,','He coordinated stunts and directed second unit on Charmed through its 2006 finale; after the show ended,',1)
# --- Rowbie TV episode credits (IMDb episode pages / Metacritic / fernsehserien.de; family)
for t,y,tm,po,role,src in [
 ('Criminal Minds',2011,'4057-criminal-minds','criminal-minds-s6','Stunts (1 ep, 2011: "Self-Fulfilling Prophecy")','https://www.imdb.com/title/tt2078078/fullcredits/'),
 ('Major Crimes',2016,'39483-major-crimes','major-crimes-s5','Stunts (1 ep, 2016: "Present Tense")','https://www.imdb.com/title/tt5275090/fullcredits/'),
 ('Lethal Weapon',2016,'67116-lethal-weapon','lethal-weapon-s1','Stunts (1 ep, 2016: Pilot)','https://www.imdb.com/title/tt5473122/fullcredits/'),
 ('Jane the Virgin',2016,'61418-jane-the-virgin','jane-the-virgin','Stunts (1 ep, 2016)','https://www.metacritic.com/tv/jane-the-virgin/credits/'),
 ('S.W.A.T.',2019,'71790-s-w-a-t','swat-2017','Stunts (1 ep, 2019)','https://www.fernsehserien.de/rowbie-orsatti/filmografie'),
 ('The Orville',2019,'71738-the-orville','the-orville-s2','Stunts (2 episodes)','https://www.fernsehserien.de/rowbie-orsatti/filmografie; https://www.imdb.com/title/tt5691552/'),
 ('The Bernie Mac Show',2001,'1693-the-bernie-mac-show','bernie-mac-s1','Stunts (2 eps, 2001)','https://www.imdb.com/title/tt0285341/fullcredits/'),
 ('Grounded for Life',2001,'4731-grounded-for-life','grounded-for-life-s1','Stunt double: Griffin Frazen (1 ep, 2001)','https://www.imdb.com/title/tt0255734/fullcredits'),
 ('Murder in the First',2015,'60129-murder-in-the-first','murder-in-the-first-s2','Stunts (1 ep, 2015: "Twenty-Fifteen")','https://www.imdb.com/title/tt4034322/fullcredits/'),
 ('All Rise',2019,'90872-all-rise','all-rise-s1','Stunts','https://www.metacritic.com/person/rowbie-orsatti/ (years estimated)'),
 ('Light as a Feather',2018,'81829-light-as-a-feather','light-as-a-feather-s1','Stunts · Assistant Stunt Coordinator','https://www.tvguide.com/celebrities/rowbie-orsatti/credits/3031005168/ (years estimated)')]:
  f=_film(t,y,'tv','https://www.themoviedb.org/tv/'+tm,'posters/%s.jpg'%po,[dict(person='Rowbie Orsatti',role=role,source='Orsatti family; '+src)])
  if not f.get('years') and f['year']!=y and y not in (f.get('years') or []):f['years']=sorted({f['year'],y})
_film('Grounded for Life',2001,'tv',None,None,[dict(person='Noon Orsatti',role='Fight choreographer (1 ep, 2001)',source='https://www.imdb.com/title/tt0255734/fullcredits')])
for f in data['films']:
  if f['title']=='The Middle' and f['year']==2024:
    f['poster']='posters/the-middle-2024-short.jpg';f['imdb']='https://www.imdb.com/title/tt31064394/'
    for c in f['credits']:
      if c['person'].startswith('Rowbie'):c['role']='Stunt Coordinator (short)';c['source']='https://www.imdb.com/title/tt31064394/; Orsatti family'
# --- Noon filmography sweep (TV Guide/Metacritic/TVmaze/production credits; family)
NS='Orsatti family; '
for t,y,typ,tm,po,role,src in [
 ('Ninja Assassin',2009,'movie','movie/22832-ninja-assassin','ninja-assassin','Stunt Coordinator · Stunts','https://www.metacritic.com/person/noon-orsatti/'),
 ('Captain America: Brave New World',2025,'movie','movie/822119-captain-america-brave-new-world','captain-america-bnw','Assistant Stunt Rigging Coordinator','https://jhwikicollection-20.fandom.com/wiki/Captain_America:_Brave_New_World/Credits'),
 ("Madea's Destination Wedding",2025,'movie','movie/1246310-madea-s-destination-wedding','madeas-destination-wedding','Stunts','https://www.metacritic.com/person/noon-orsatti/'),
 ('Bangkok Dangerous',2008,'movie','movie/13184-bangkok-dangerous','bangkok-dangerous','Stunts','https://www.metacritic.com/person/noon-orsatti/'),
 ('Moonwalker',1988,'movie','movie/13192-moonwalker','moonwalker','Stuntman','https://www.tvguide.com/celebrities/noon-orsatti/credits/3030218279/'),
 ('The Double 0 Kid',1992,'movie','movie/55325-the-double-0-kid','the-double-0-kid','Actor','https://www.tvguide.com/celebrities/noon-orsatti/credits/3030218279/'),
 ('Marshal Law',1996,'movie','movie/90675-marshal-law','marshal-law','Stunts','https://www.tvguide.com/celebrities/noon-orsatti/credits/3030218279/'),
 ('The Glass Jar',1999,'movie','movie/1741688-the-glass-jar','the-glass-jar','Stunts','https://www.tvguide.com/celebrities/noon-orsatti/credits/3030218279/'),
 ('Secret Headquarters',2022,'movie','movie/791155-secret-headquarters',None,'Stunt rigger','https://www.metacritic.com/person/noon-orsatti/'),
 ('Yours, Mine & Ours',2005,'movie','movie/13499-yours-mine-ours',None,'Stunts','https://www.tvguide.com/celebrities/noon-orsatti/credits/3030218279/'),
 ('Nip/Tuck',2006,'tv','tv/3750-nip-tuck','nip-tuck-s3','Stunt Coordinator (season 3)','https://app.productionbeast.com/12248-noon-orsatti'),
 ('The Falcon and the Winter Soldier',2021,'tv','tv/88396-the-falcon-and-the-winter-soldier','falcon-winter-soldier','Rigging stunts','https://www.tvguide.com/celebrities/noon-orsatti/credits/3030218279/'),
 ('Baywatch',1992,'tv','tv/4386-baywatch','baywatch-s2','Actor: Todd (1 ep, 1992: "Shark\'s Cove")','https://www.tvmaze.com/people/97988/noon-orsatti'),
 ('Alien Nation',1989,'tv','tv/5383-alien-nation','alien-nation-s1','Actor: Svabo (3 eps, 1989)','https://www.tvmaze.com/people/97988/noon-orsatti'),
 ('Perfect Strangers',1989,'tv','tv/1786-perfect-strangers','perfect-strangers-s5','Actor: Grant Larkin (1 ep, 1989: "Good Skates")','http://m.tviv.org/Noon_Orsatti'),
 ('Team Knight Rider',1997,'tv','tv/10964-team-knight-rider','team-knight-rider','Actor','https://www.tvguide.com/celebrities/noon-orsatti/credits/3030218279/ (years estimated)')]:
  _film(t,y,typ,'https://www.themoviedb.org/'+tm,'posters/%s.jpg'%po if po else None,[dict(person='Noon Orsatti',role=role,source=NS+src)])
# --- Project X roof jump (family)
for f in data['films']:
  if f['title']=='Project X' and f['year']==2012:
    f['funFacts']=[x for x in f.get('funFacts',[]) if 'roof jump' not in x['text']]+[dict(text="Rowbie Orsatti performed the film's famous roof jump.",source='Orsatti family')]
# --- Noon TV credits: Sisters, 1st & Ten, Just the Ten of Us, NYPD Blue; Red Shoe Diaries Duchovny double (family)
for _t,_y,_tm,_p,_r in [
 ('1st & Ten',1990,'https://www.tvmaze.com/shows/16857','posters/1st-and-ten.jpg','Actor (Purse Snatcher)'),
 ('Just the Ten of Us',1989,'https://www.themoviedb.org/tv/2174-just-the-ten-of-us','posters/just-the-ten-of-us.jpg','Actor (Tough Guy), "Simple Gifts" (1989)'),
 ('NYPD Blue',1993,'https://www.themoviedb.org/tv/194-nypd-blue','posters/nypd-blue-s1.jpg','Stunt player (several episodes)'),
 ('Sisters',1994,'https://www.tvmaze.com/shows/8143','posters/sisters.jpg','Stunt double: George Clooney')]:
  _f=_film(_t,_y,'tv',_tm,_p,[dict(person='Noon Orsatti',role=_r,source='Orsatti family')]);_f['years']=[_y]
for f in data['films']:
  if f['title']=='Red Shoe Diaries':
    for c in f['credits']:
      if c['person'].startswith('Noon') and 'Duchovny' not in c['role']:c['role']+=' · Stunt double: David Duchovny'
    if not any('Duchovny' in x['text'] for x in f.get('funFacts',[])):f.setdefault('funFacts',[]).append(dict(text='Noon Orsatti doubled David Duchovny, the future star of The X-Files.',source='Orsatti family'))
# --- 1938 L.B. Mayer letter (family)
data['milestones']=[m for m in data['milestones'] if m['title']!='A letter from Louis B. Mayer']
data['milestones'].append(dict(year=1938,kind='business',title='A letter from Louis B. Mayer',
 text="On September 29, 1938, Louis B. Mayer wrote to Frank P. Orsatti at the agency's 9121 Sunset Boulevard office about reviving a film on the life of General John J. Pershing, based on the General's memoirs, My Experiences in the World War. Frank had arranged a conference for MGM with Captain Julius Klein and Geza Herczeg, but the project stalled after Irving Thalberg's death and the General's illness. Mayer called the picture \"an everlasting monument\" to Pershing and the A.E.F., and asked Frank to win the General's consent while the project stayed strictly confidential.",
 sources=['Orsatti family'],
 thumbs=[dict(src='photos/lb-mayer-letter-1938.jpg',caption='Louis B. Mayer to Frank Orsatti, September 29, 1938.',source='Orsatti family')]))
# --- Ken Orsatti portrait (family)
for p in data['people']:
  if p['name'].startswith('Ken Orsatti'):p.update(photo='photos/ken-orsatti-portrait.jpg',photoCaption='Ken Orsatti.',photoSource='Orsatti family')
# --- Frank Orsatti business ventures + Ernie Sr. 1946 (trade press, SABR)
_T=['Bren, Orsatti & Marx','Phonovision','Theater Candy Corp.','The candy machine and the Oddity Shop']
data['milestones']=[m for m in data['milestones'] if m['title'] not in _T]
data['milestones']+=[
 dict(year=1934,kind='business',title='Bren, Orsatti & Marx',text='Zeppo Marx, fresh from the Marx Brothers act, joined agents Milton Bren and Frank P. Orsatti as a partner, and the firm announced the new name Bren, Orsatti & Marx in a full-page Hollywood Reporter ad.',sources=['https://lantern.mediahist.org/catalog/hollywoodreporte1821holl_0801'],
  thumbs=[dict(src='photos/bren-orsatti-marx-1934-ad.jpg',caption='Hollywood Reporter ad announcing Bren, Orsatti & Marx, 1934.',source='https://lantern.mediahist.org/catalog/hollywoodreporte1821holl_0801')]),
 dict(year=1940,kind='business',title='Phonovision',text='Frank P. Orsatti and Sam Sax brought Phonovision to New York: a coin-operated, nickel-in-the-slot movie machine built for cocktail lounges and hotels. They demonstrated it at the Sherry-Netherland, with Solly Freedman also part of the venture.',sources=['https://lantern.mediahist.org/catalog/filmdail77wids_0244','https://lantern.mediahist.org/catalog/motionpictureher139unse_0152','https://lantern.mediahist.org/catalog/boxofficeaprjun13637unse_0603'],
  thumbs=[dict(src='photos/phonovision-filmdaily-1940.jpg',caption='Film Daily front page, May 7, 1940.',source='https://lantern.mediahist.org/catalog/filmdail77wids_0244'),dict(src='photos/phonovision-mph-1940.jpg',caption='Motion Picture Herald on nickel movies, May 1940.',source='https://lantern.mediahist.org/catalog/motionpictureher139unse_0152'),dict(src='photos/phonovision-boxoffice-1940.jpg',caption='Boxoffice on the Orsatti slot-machine film, 1940.',source='https://lantern.mediahist.org/catalog/boxofficeaprjun13637unse_0603')]),
 dict(year=1942,kind='business',title='Theater Candy Corp.',text='Frank P. Orsatti and Sam Katz served as directors of Theater Candy Corp., a $200,000 company that showed advertising films on automatic projectors set behind theater candy bars.',sources=['https://lantern.mediahist.org/catalog/filmdaily81wids_0298'],
  thumbs=[dict(src='photos/theater-candy-corp-1942.jpg',caption='Film Daily on Theater Candy Corp., 1942.',source='https://lantern.mediahist.org/catalog/filmdaily81wids_0298')])]
# --- Vic nightclub photo with Jean Harlow (family; 1934 column)
for p in data['people']:
  if p['name']=='Vic Orsatti':
    p['photos']=[x for x in p.get('photos',[]) if 'nightclub' not in x['src']]+[dict(src='photos/vic-orsatti-nightclub.jpg',caption='Vic Orsatti with Jean Harlow, mid-1930s.',source='Orsatti family')]
    if 'Harlow' not in p['note']:
      p['note']+=' In July 1934, gossip columns reported Jean Harlow at the Legion prizefights with Vic Orsatti.'
      p['noteSources']=list(p.get('noteSources',[]))+['Worcester Democrat and Ledger-Enterprise (Pocomoke City, MD), July 13, 1934, via MyHeritage newspaper index: https://www.myheritage.com/names/jean_harlow']
# --- Hulk set photo (family)
for p in data['people']:
  if p['name'].startswith('Frank H. Orsatti'):
    p['photos']=[x for x in p.get('photos',[]) if 'hulk-set' not in x['src']]+[dict(src='photos/hulk-set-frank-manny-lou.jpg',caption='Lou Ferrigno, Frank H. Orsatti and Manny Perry on the set of The Incredible Hulk.',source='Orsatti family')]
# --- Trade-press facts batch (lantern.mediahist.org)
L='https://lantern.mediahist.org/catalog/'
def _ms(t):return next(m for m in data['milestones'] if m['title']==t)
def _src(m,*ids):
  for i in ids:
    if L+i not in m['sources']:m['sources'].append(L+i)
m=_ms('Theater Candy Corp.');m['title']='Theatre Candy Box Corporation'
m['text']="Frank P. Orsatti joined MGM executive Sam Katz and Fox West Coast's Charles Skouras as directors of the Theatre Candy Box Corporation, a $200,000 venture selling candy and lobby advertising in theaters, with ad films shown on automatic projectors behind the candy bars. The company grew out of Orsatti's Phono-Vision venture. Katz (1892–1961) had co-founded Chicago's Balaban & Katz chain, headed Paramount's Publix circuit, and ran MGM's musicals unit from 1936."
_src(m,'motionpictureher146unse_0714')
m=_ms('Frank P. Orsatti opens the Orsatti Agency')
if 'Bren, Weber' not in m['text']:m['text']=m['text'].replace(' The agency climbed',' Trade papers record that Frank, a former real estate operator, entered the business in 1930 as Bren, Weber & Orsatti, then bought out his partners and brought in his brothers Victor, Ernie and Al. The agency climbed')
_src(m,'variety166-1947-05_0182')
m=_ms('Bren, Orsatti & Marx')
if 'Milton Bren Company' not in m['text']:m['text']+=' Later in 1934 the firm split into the Milton Bren Company and Orsatti and Company.'
_src(m,'hollywoodreporte1821holl_1472')
_T=["Shirley Temple's agent",'Frank P. Orsatti dies','Sabre Productions signs with United Artists']
data['milestones']=[x for x in data['milestones'] if x['title'] not in _T]
data['milestones']+=[
 dict(year=1940,kind='business',title="Shirley Temple's agent",text="After Shirley Temple left 20th Century-Fox, Frank P. Orsatti negotiated her next deals.",sources=[L+'filmdail77wids_0295']),
 dict(year=1947,kind='business',title='Frank P. Orsatti dies',text='Frank P. Orsatti died of a heart attack at his Santa Monica beach home on May 19, 1947. The trade papers called the Philadelphia-born agent a pioneer of the talent business. He was survived by his brothers Victor, Ernest and Alfred.',sources=[L+'boxofficeaprjun15051unse_1122',L+'motionpictureher167unse_0374']),
 dict(year=1955,kind='business',title='Sabre Productions signs with United Artists',text="Victor Orsatti's Sabre Productions signed a two-picture deal with United Artists, for Flight from Hong Kong and Mr. Tex.",sources=[L+'motionpictureher198quig_0383'])]
for p in data['people']:
  if p['name']=='Frank P. Orsatti (agent)':
    p['note']=p['note'].replace('Died by 1949 of a heart attack, aged 53 (Weaver et al.).','Died of a heart attack at his Santa Monica beach home on May 19, 1947.')
    if 'Crowther' not in p['note']:p['note']+=" Biographer Bosley Crowther called Orsatti one of Louis B. Mayer's closest companions and wrote that agents doing business at MGM had to split their fees with him."
    p['noteSources']=list(p.get('noteSources',[]))+[L+'hollywoodrajah00crow_0259',L+'boxofficeaprjun15051unse_1122']
# --- 1969 Noon joins SAG (family)
data['milestones']=[m for m in data['milestones'] if m['title']!='Noon Orsatti joins SAG']
data['milestones'].append(dict(year=1969,kind='milestone',side='r',title='Noon Orsatti joins SAG',text='At six, while filming The Seduction of a Nerd with Wally Cox and Julie Newmar, Noon Orsatti joined the Screen Actors Guild, the start of a career that would span more than five decades.',sources=['Orsatti family']))
# --- 1986 Stunt Man Awards (UPI)
data['milestones']=[m for m in data['milestones'] if m['title']!='Ernie Orsatti wins Best Stunt Coordinator']
data['milestones'].append(dict(year=1986,kind='milestone',title='Ernie Orsatti wins Best Stunt Coordinator',
 text='At the 2nd Annual Stunt Man Awards, taped March 22, 1986 in Los Angeles before some 500 guests and hosted by Lee Majors, Ernie F. Orsatti won Best Stunt Coordinator for a feature film for Death Wish 3, sharing the category with Gary McLarty (Beverly Hills Cop). Charlton Heston, Chuck Norris, Heather Locklear, Robert Wagner, Ernest Borgnine and David Carradine were among the guests, and Yakima Canutt received the Harvey Parry Lifetime Achievement Award. The show aired in syndication nationwide that spring.',
 sources=['UPI Archives, March 23, 1986, "The categories and individual winners in the second annual Stuntman Awards" (lists Best Stunt Coordinator, Film: Gary McLarty for Beverly Hills Cop; Ernie Orsatti for Deathwish 3): https://www.upi.com/Archives/1986/03/23/The-categories-and-individual-winners-in-the-second-annual/4530511938000','UPI Archives, March 24, 1986, "Stunt men and women honored" (spelled "Ernie Orsati"): https://www.upi.com/Archives/1986/03/24/Stunt-men-and-women-honored/1695512024400/']))
# --- per-season TV posters & Noon season credits (family + IMDb/TMDB)
TVP={'Entourage':{2004:(1,'2004'),2005:(2,'2005'),2006:(3,'2006–07'),2007:(4,'2007')},
 'Scrubs':{2003:(3,'2003–04'),2004:(4,'2004–05'),2006:(5,'2006'),2007:(6,'2006–07'),2008:(7,'2007–08'),2009:(8,'2009')},
 'The Closer':{2005:(1,'2005'),2006:(2,'2006'),2007:(3,'2007'),2008:(4,'2008–09')}}
SLUG={'Entourage':'entourage','Scrubs':'scrubs','The Closer':'the-closer'}
for f in data['films']:
  t=f['title']
  if t in TVP and f['type']=='tv':
    m=TVP[t];f['years']=sorted(m);f['year']=min(m)
    f['seasonsByYear']={str(y):'Season %d · %s'%v for y,v in m.items()}
    f['postersByYear']={str(y):'posters/%s-s%d.jpg'%(SLUG[t],v[0]) for y,v in m.items()}
    f['poster']=f['postersByYear'][str(min(m))]
    if t=='Scrubs':
      for c in f['credits']:
        if c['person'].startswith('Noon'):c['role']='Stunt Coordinator (about 6 seasons, 2003–2009)';c['source']='Orsatti family (about six seasons; years estimated, IMDb confirms 2009 season 8 credit); https://www.imdb.com/title/tt0285403/fullcredits/'
    if t=='The Closer':
      for c in f['credits']:
        if c['person'].startswith('Noon'):c['role']='Stunt Coordinator (seasons 1–4, 2005–2009)';c['source']='Orsatti family (4+ seasons); https://www.themoviedb.org/person/1407364-noon-orsatti (13 episodes)'
for p in data['people']:
  if p['name']=='Noon Orsatti' and 'After Charmed ended' not in p.get('note',''):
    p['note']=p.get('note','').rstrip()+' After Charmed ended in 2006, he turned his focus back to feature films.'
for p in data['people']:
  if p['name']=='Noon Orsatti':p['note']=p['note'].replace('and coordinated it through the 2006 finale','and coordinated its stunts and directed second unit through the 2006 finale',1)
# --- render 'thumbs' through the standard photos gallery path
for _o in data['milestones']+data['people']:
  if _o.get('thumbs'):
    _o['photos']=[x for x in _o.get('photos',[]) if x['src'] not in {t['src'] for t in _o['thumbs']}]+_o.pop('thumbs')
# --- de-dupe photos: family Goudey scan duplicates the public-domain one on MLB debut; Sherlock Jr. media photo duplicates ernie-action.jpg
for p in data['people']:
  p['photos']=[x for x in p.get('photos',[]) if x['src']!='photos/fam-ernie-goudey-1933.jpg']
for f in data['films']:
  f['media']=[x for x in f.get('media',[]) if x.get('src')!='photos/ernie-1933-goudey.jpg']
# --- Stunts Unlimited group photo (family)
for m in data['milestones']:
  if m['title']=='Stunts Unlimited':
    m['photos']=[dict(src='photos/stunts-unlimited-group.jpg',caption='The members of Stunts Unlimited.',source='Orsatti family')]+[x for x in m.get('photos',[]) if 'stunts-unlimited-group' not in x['src']]
# --- Vic on Sky Devils; Ernie Sr. role/source fixes (AFI, SABR)
_film('Sky Devils',1932,'movie','https://www.themoviedb.org/movie/201750-sky-devils','posters/sky-devils-1932.jpg',[dict(person='Vic Orsatti (1905–1984)',role='Assistant Director',source='https://catalog.afi.com/Person/151138-Victor-M.-Orsatti')])
for f in data['films']:
  for c in f['credits']:
    if c['person'].startswith('Ernie Orsatti (1902'):
      if f['title']=='Our Hospitality':c['role']='Stunts and props'
      if f['title']=='Death on the Diamond':c['source']='https://sabr.org/bioproj/person/ernie-orsatti/'
# --- Spite Marriage: Ernie Sr., not Ernie F. (AFI production notes)
for f in data['films']:
  if f['title']=='Spite Marriage' and f['year']==1929:
    f['credits']=[c for c in f['credits'] if not c['person'].startswith('Ernie F.')]
    if not any(c['person'].startswith('Ernie Orsatti (1902') for c in f['credits']):
      f['credits'].append(dict(person='Ernie Orsatti (1902–1968)',role='Stunts',source='https://catalog.afi.com/Film/12353-SPITE-MARRIAGE'))
# --- Skyfire: Noon as Action director (family)
for f in data['films']:
  if f['title']=='The Pretender' and f['type']=='tv':
    for c in f['credits']:
      if c['person'].startswith(('Ernie F.','Noon')):c['role']='Stunt coordinator (all 4 seasons, ~86 eps, 1996–2000)';c['source']='Orsatti family'
for f in data['films']:
  if f['title']=='Skyfire' and f['year']==2019:
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Action director';c['source']='Orsatti family'
  if f['title']=='Bangkok Dangerous' and f['year']==2008:
    for c in f['credits']:
      if c['person'].startswith('Noon'):c['role']='Stunt co-coordinator';c['source']='Orsatti family'
# --- Leitch & Stahelski photos on 'A land of the real' (Wikimedia Commons)
for m in data['milestones']:
  if m['title']=='A land of the real':
    m['photos']=[x for x in m.get('photos',[]) if x['src'] not in ('photos/david-leitch.jpg','photos/chad-stahelski.jpg')]+[
     dict(src='photos/david-leitch.jpg',caption='David Leitch',source='Gage Skidmore, CC BY-SA 3.0, via Wikimedia Commons: https://commons.wikimedia.org/wiki/File:David_Leitch_by_Gage_Skidmore_2.jpg'),
     dict(src='photos/chad-stahelski.jpg',caption='Chad Stahelski',source='Kevin Paul, CC BY 4.0, via Wikimedia Commons: https://commons.wikimedia.org/wiki/File:Chad_Stahelski_-_Wick_is_Pain.jpg'),
     dict(src='photos/sam-hargrave.jpg',caption='Sam Hargrave',source='Orsatti family')]
    m['photos']=[x for i,x in enumerate(m['photos']) if x['src'] not in [y['src'] for y in m['photos'][:i]]]
    if 'Orsatti family' not in m['sources']:m['sources'].append('Orsatti family')
    for x in ['David Leitch photo: Gage Skidmore, CC BY-SA 3.0, https://commons.wikimedia.org/wiki/File:David_Leitch_by_Gage_Skidmore_2.jpg','Chad Stahelski photo: Kevin Paul, CC BY 4.0, https://commons.wikimedia.org/wiki/File:Chad_Stahelski_-_Wick_is_Pain.jpg']:
      if x not in m['sources']:m['sources'].append(x)
# --- Noon with Stallone (family)
for p in data['people']:
  if p['name']=='Noon Orsatti':
    p['photos']=[x for x in p.get('photos',[]) if 'noon-stallone' not in x['src']]+[dict(src='photos/noon-stallone.jpg',caption='Noon Orsatti with Sylvester Stallone on set',source='Orsatti family (via IMDb photo gallery)')]
# --- Noon on the Star Trek VI bridge (family)
for f in data['films']:
  if f['title']=='Star Trek VI: The Undiscovered Country':
    f['media']=[x for x in f.get('media',[]) if x.get('src')!='photos/noon-star-trek-vi.jpg']+[dict(type='photo',src='photos/noon-star-trek-vi.jpg',title='Noon Orsatti on the bridge, Star Trek VI: The Undiscovered Country (1991)',caption='Noon Orsatti on the bridge, Star Trek VI: The Undiscovered Country (1991)',url='photos/noon-star-trek-vi.jpg',source='Orsatti family')]
# --- Fly Me to the Moon: Noon stunts (family)
for f in data['films']:
  if f['title']=='Fly Me to the Moon' and f['year']==2024 and not any(c['person'].startswith('Noon') for c in f['credits']):
    f['credits'].insert(0,dict(person='Noon Orsatti',role='Stunts',source='Orsatti family'))
# --- The Terminal List S2 (family)
_f=_film('The Terminal List',2026,'tv','https://www.themoviedb.org/tv/120911-the-terminal-list','posters/the-terminal-list-s2.jpg',[dict(person='Noon Orsatti',role='Additional stunt coordinator (Season 2)',source='Orsatti family')])
_f['years']=[2026];_f['seasonsByYear']={'2026':'Season 2 · 2026'};_f['postersByYear']={'2026':'posters/the-terminal-list-s2.jpg'}
# --- Frank H. portrait, 1970s still and Stunts Unlimited tribute video (family; YouTube)
for p in data['people']:
  if p['name'].startswith('Frank H. Orsatti'):
    p.update(photo='photos/frank-h-orsatti-portrait.jpg',photoThumb='photos/frank-h-orsatti-portrait-thumb.jpg',photoCaption='Frank H. Orsatti',photoSource='Orsatti family')
    p['photos']=[x for x in p.get('photos',[]) if 'frank-h-orsatti-1970s' not in x['src']]+[dict(src='photos/frank-h-orsatti-1970s-location.jpg',caption='Frank H. Orsatti (right) on location in the 1970s, from the 2019 Stunts Unlimited tribute video',source='Orsatti family; https://www.youtube.com/watch?v=4KWnJ1wcftM')]
    p['photoLinks']=[l for l in p.get('photoLinks',[]) if '4KWnJ1wcftM' not in l['url']]
    p['video']=dict(id='4KWnJ1wcftM',caption='Frank H. Orsatti named an honorary member of Stunts Unlimited (2019)',url='https://www.youtube.com/watch?v=4KWnJ1wcftM')
# --- Bruce Weber horseback photo (family)
for m in data['milestones']:
  if m['title']=="In front of Bruce Weber's camera":
    m['photos']=[x for x in m.get('photos',[]) if 'bruce-weber-horseback' not in x['src']]+[dict(src='photos/bruce-weber-horseback-vaulting.jpg',caption='Horseback acrobatics for a Bruce Weber shoot; Noon Orsatti leaps from the horse (top right)',source='Orsatti family')]
# --- Telefunken Around (family: Bruce Weber, 1986)
data['milestones']=[m for m in data['milestones'] if m['title']!='Telefunken Around']
data['milestones'].append(dict(year=1986,kind='milestone',title='Telefunken Around',text="In 1986 Bruce Weber photographed Noon Orsatti riding dirt bikes with stuntmen Matt McColm and Andy Gill for Telefunken, according to the family, with a helmet-mounted Telefunken VideoMovie camcorder and the brand's diamond logo in the pictures. Noon recalls that after the shoot Matt went on to model for Ralph Lauren and Calvin Klein.\n\nTelefunken was born in Berlin on May 27, 1903, when Kaiser Wilhelm II pushed rivals AEG and Siemens & Halske to pool their wireless-telegraphy patents; the name came from the company's telegraph address. It sold the world's first electronic television sets with cathode-ray tubes in 1934, and in the early 1960s its engineer Walter Bruch developed the PAL color-TV system used across much of the world. After parent AEG-Telefunken went bankrupt in 1982, France's Thomson bought the consumer electronics division in 1983 and kept the Telefunken name going, which is how a JVC-designed VideoMovie camcorder came to wear the Telefunken badge by the time of this shoot.",sources=['Orsatti family', 'https://en.wikipedia.org/wiki/Telefunken', 'https://en.wikipedia.org/wiki/VHS-C', 'https://en.wikipedia.org/wiki/JVC_GR-C1', 'https://www.spiegel.de/wirtschaft/grosser-fortschritt-a-fe0e3da6-0002-0001-0000-000013510380', 'https://archive.org/details/telefunken-1985-programm', 'https://archive.org/details/telefunken-1984-85-kurzprogramm'],photos=[{'src': 'photos/telefunken-around-1986-1.jpg', 'caption': 'Laughing between takes, helmet-mounted VideoMovie camcorder', 'source': 'Orsatti family; photographed by Bruce Weber'}, {'src': 'photos/telefunken-around-1986-2.jpg', 'caption': 'Three up on the white dirt bike: Noon Orsatti (left), Matt McColm (middle) and Andy Gill (right)', 'source': 'Orsatti family; photographed by Bruce Weber'}, {'src': 'photos/telefunken-around-1986-3.jpg', 'caption': 'In the hills with the camcorder', 'source': 'Orsatti family; photographed by Bruce Weber'}, {'src': 'photos/telefunken-around-1986-4.jpg', 'caption': 'Three on the bike, mountains behind', 'source': 'Orsatti family; photographed by Bruce Weber'}, {'src': 'photos/telefunken-around-1986-5.jpg', 'caption': 'River run, boombox strapped to the back of the bike', 'source': 'Orsatti family; photographed by Bruce Weber'}, {'src': 'photos/telefunken-around-1986-6.jpg', 'caption': 'Helmet camcorder and Telefunken diamond logo', 'source': 'Orsatti family; photographed by Bruce Weber'}, {'src': 'photos/telefunken-around-1986-7.jpg', 'caption': 'Three up, all laughing', 'source': 'Orsatti family; photographed by Bruce Weber'}, {'src': 'photos/telefunken-around-1986-8.jpg', 'caption': 'Wheelie on a Yamaha 600 with a passenger', 'source': 'Orsatti family; photographed by Bruce Weber'}, {'src': 'photos/telefunken-around-1986-9.jpg', 'caption': 'Through the river, full spray', 'source': 'Orsatti family; photographed by Bruce Weber'}, {'src': 'photos/telefunken-1985-programm-p20-camera-recorder-890-movie.jpg', 'caption': 'Telefunken Camera-Recorder 890 movie, Telefunken Programm 1985, p. 20', 'source': 'https://archive.org/details/telefunken-1985-programm'}, {'src': 'photos/telefunken-1985-programm-p21-video-movie-890-specs.jpg', 'caption': 'Video-Movie 890 specifications ("Lieferbar ab November 84"), Telefunken Programm 1985, p. 21', 'source': 'https://archive.org/details/telefunken-1985-programm'}]))
# --- Credits audit (family-confirmed; Ride Along 2 excluded per family)
_OF='; Orsatti family'
_TA='https://www.televisionacademy.com/bios/ernie-f-orsatti'
_IE='https://www.imdb.com/name/nm0650683/'
for t,y,typ,tm,po,who,role,src in [
 ('Brooklyn South',1997,'tv','https://www.themoviedb.org/tv/15215-brooklyn-south','posters/brooklyn-south.jpg','Noon Orsatti','Stunt Coordinator (1997–1998)','https://www.tvguide.com/celebrities/noon-orsatti/credits/3030218279/'),
 ('Brink!',1998,'movie','https://www.themoviedb.org/movie/15043-brink','posters/brink-1998.jpg','Noon Orsatti','Stunts','https://app.productionbeast.com/12248-noon-orsatti'),
 ('Judgment Day',2026,'movie','https://www.themoviedb.org/movie/1389884-judgment-day',None,'Noon Orsatti','Stunt Coordinator (upcoming)','https://www.themoviedb.org/person/1407364-noon-orsatti'),
 ('Judgment Day',2026,'movie','https://www.themoviedb.org/movie/1389884-judgment-day',None,'Rowbie Orsatti','Assistant Stunt Coordinator (upcoming)','https://www.imdb.com/name/nm1769066/'),
 ('Twilight of the Dead',2026,'movie','https://www.themoviedb.org/movie/837506-twilight-of-the-dead','posters/twilight-of-the-dead.jpg','Rowbie Orsatti','Stunts (upcoming)','https://www.themoviedb.org/person/1753329-rowbie-orsatti'),
 ('L.A. Law',1991,'tv','https://www.themoviedb.org/tv/732-l-a-law','posters/la-law.jpg',EF,'Stunt Coordinator',_TA),
 ('Picket Fences',1992,'tv','https://www.themoviedb.org/tv/206-picket-fences','posters/picket-fences.jpg',EF,'Stunt Coordinator',_TA),
 ('NYPD Blue',1993,'tv',None,None,EF,'Stunts · Stunt Coordinator',_TA),
 ('Nip/Tuck',2006,'tv',None,None,EF,'Stunt Coordinator',_IE),
 ('State of Mind',2007,'tv','https://www.themoviedb.org/tv/15301-state-of-mind','posters/state-of-mind-2007.jpg',EF,'Stunt Coordinator',_IE),
 ('Ally McBeal',1998,'tv','https://www.themoviedb.org/tv/1480-ally-mcbeal','posters/ally-mcbeal.jpg',EF,'Second Unit Director (1 episode)',_IE),
 ('5 Minutes to Midnight',2007,'movie',None,None,EF,'Stunt Coordinator (short)',_IE),
 ('The Third Vehicle',2005,'movie',None,None,EF,'Stunts',_IE)]:
  _film(t,y,typ,tm,po,[dict(person=who,role=role,source=src+_OF)])
_jr=_film('John Rambo',2027,'movie',None,'posters/john-rambo-2027.jpg',[dict(person='Noon Orsatti',role='Supervising Stunt Coordinator (upcoming, 2027)',source='Orsatti family; https://www.imdb.com/title/tt36963968/'),dict(person='Rowbie Orsatti',role='Stunt Coordinator (upcoming, 2027)',source='Orsatti family; https://www.imdb.com/title/tt36963968/')])
_jr['poster']='posters/john-rambo-2027.jpg';_jr['imdb']='https://www.imdb.com/title/tt36963968/'
for f in data['films']:
  if f['title'] in ('Judgment Day','Twilight of the Dead') and f['year'] in (2026,2027):
    f['year']=2027;f['yearSource']='Orsatti family (2027 release)'
    if f['title']=='Twilight of the Dead':
      f['poster']='posters/twilight-of-the-dead-imdb.jpg';f['imdb']='https://www.imdb.com/title/tt21343842/'
      for c in f['credits']:
        if 'imdb.com/title/tt21343842' not in c['source']:c['source']='https://www.imdb.com/title/tt21343842/; '+c['source']
    for c in f['credits']:
      c['role']=c['role'].replace('(upcoming)','(upcoming, 2027)')
def _addrole(title,who,extra,src):
  for f in data['films']:
    if f['title']==title:
      for c in f['credits']:
        if c['person'].startswith(who) and extra not in c['role']:
          c['role']=c['role']+' · '+extra
          if src not in c.get('source',''):c['source']=(c.get('source','')+'; '+src).strip('; ')+(_OF if 'Orsatti family' not in c.get('source','') else '')
_AM='https://www.allmovie.com/artist/noon-orsatti-an370309/filmography'
_addrole('Bride Hard','Noon','Actor: Limo Driver',_AM)
_addrole('Star Trek VI: The Undiscovered Country','Noon','Actor: Excelsior Crewman',_AM)
_addrole('A Stoning in Fulham County','Noon','Actor',_AM)
_TE='https://www.themoviedb.org/person/112572-ernie-f-orsatti';_AF='https://catalog.afi.com/Person/218285-Ernie-Orsatti'
_addrole('Fallen','Ernie F.','Stunt Coordinator',_TE)
_addrole("Mafia! (Jane Austen's Mafia!)",'Ernie F.','Stunt Coordinator',_TE)
_addrole("Murphy's Law",'Ernie F.','Stunt Coordinator',_AF)
_addrole('The Green Berets','Ernie F.','Actor: Sgt. Don Ross',_TA)
_addrole('The Towering Inferno','Ernie F.','Actor: Mark Powers',_AF)
# --- Remove Rex's credits (family request; keep his person card) and recompute summary
_rm=[]
for f in data['films']:
  f['credits']=[c for c in f['credits'] if not c['person'].startswith('Rex')]
_rm=[f for f in data['films'] if not f['credits']]
data['films']=[f for f in data['films'] if f['credits']]
_k=[f for f in data['films'] if f['type']=='movie' and f.get('boxOffice')]
data['boxOfficeSummary'].update(total=sum(f['boxOffice'] for f in _k),withData=len(_k),films=sum(1 for f in data['films'] if f['type']=='movie'),tvShows=sum(1 for f in data['films'] if f['type']=='tv'))
print('removed',[(f['title'],f['poster']) for f in _rm])
# --- Vic & June Lang wedding 1937 (AP / Chicago Tribune); Alice Faye birthday photo 1940 (Silver Screen)
data['milestones']=[m for m in data['milestones'] if m['title']!='An all-star wedding']
data['milestones'].append(dict(year=1937,kind='milestone',title='An all-star wedding',
 text="In May 1937 Vic Orsatti married film actress June Lang in Hollywood. Her bridesmaids were featured film players Shirley Deane, Dixie Dunbar, Claire Trevor and Alice Faye, along with Jean Chatburn, wife of Vic's brother Frank P. Orsatti. Sharon Mulcahy was the flower girl, and an Associated Press photo of the wedding party ran in newspapers that June.",
 sources=['Chicago Sunday Tribune, June 20, 1937, p. 6: https://archive.lib.msu.edu/DMC/tribune/trib06201937/trib06201937006.pdf'],
 photos=[dict(src='photos/vic-june-lang-wedding-1937.jpg',caption="June Lang, film actress, had an all-star cast of bridesmaids when she married Victor Orsatti, actors' agent, in Hollywood. Looking on as the bridal couple embrace are, left to right, Shirley Deane, Dixie Dunbar, Jean Chatburn (Mrs. Frank Orsatti), Claire Trevor and Alice Faye. Sharon Mulcahy is the flower girl. (Chicago Sunday Tribune, June 20, 1937)",source='Chicago Sunday Tribune, June 20, 1937, p. 6, Associated Press photo: https://archive.lib.msu.edu/DMC/tribune/trib06201937/trib06201937006.pdf')]))
for m in data['milestones']:
  if m['title']=="Vic's spaghetti parties":
    m['text']=m['text'].rstrip()+" Vic Orsatti was also Alice Faye\'s agent and her friend."
    m['photos']=[x for x in m.get('photos',[]) if 'vic-alice-faye-birthday' not in x['src']]+[dict(src='photos/vic-alice-faye-birthday-1940.jpg',caption='Alice Faye and Vic Orsatti at his birthday party, c. 1940',source='Silver Screen Vol. 10 (1939–40), p. 6: https://archive.org/details/silverscreen10unse/page/n250')]
    s2='Silver Screen Vol. 10 (1939–40), p. 6: https://archive.org/details/silverscreen10unse/page/n250'
    if s2 not in m['sources']:m['sources'].append(s2)
# --- Nov 4 photo batch (period press)
def _addph(match,ph,src_label):
  hit=0
  for m in data['milestones']:
    if m['title']==match:
      hit=1;m['photos']=[x for x in m.get('photos',[]) if x['src']!=ph['src']]+[ph]
      if src_label not in m['sources']:m['sources'].append(src_label)
  assert hit,match
_W="An all-star wedding";_H='"Husbands are much easier to find than good agents."';_S='Sabre Productions signs with United Artists'
for t,src,cap,lab in [
 (_W,'photos/vic-june-lang-wedding-dance-trocadero-1937.jpg','June Lang and Vic Orsatti dance at their wedding reception at the Trocadero','Hollywood magazine Vol. 26 (1937), p. 14: https://archive.org/details/hollywood26fawc/page/n580'),
 (_H,'photos/vic-orsatti-marie-mcdonald-mocambo-stlpd-1945-09-23.jpg','Marie McDonald dances with her husband, Vic Orsatti, at the Mocambo','St. Louis Post-Dispatch, Sept 23, 1945 (Nat Dallinger photo): https://archive.org/details/per_st-louis-post-dispatch_1945-09-23_98_18'),
 (_H,'photos/vic-orsatti-marie-mcdonald-photoplay-1946-01.jpg','Marie McDonald with Vic Orsatti','Photoplay, Jan 1946, p. 14: https://archive.org/details/Photoplay-1946-01-Vol-28-No-2/page/n15'),
 (_H,'photos/screenland-1946-01-p53-barn-party-full-page.jpg',"Full party spread, Screenland, January 1946, p. 53, with original captions: upper left, Vic Orsatti pulls Marie McDonald's pigtails; below, Marie with Bill Eythe, Frank Sinatra and Margaret Whiting.",'Screenland, Jan 1946, p. 53: https://archive.org/details/Screenland-1946-01-Vol-50-No-3/page/n52'),
 (_S,'photos/vic-orsatti-flight-to-hong-kong-premiere-1956.jpg','Vic Orsatti (fourth from left) at the Flight to Hong Kong premiere press reception, San Antonio, 1956','Film Bulletin, Oct 29, 1956, p. 25: https://archive.org/details/filmbulletin195624film/page/n779')]:
  _addph(t,dict(src=src,caption=cap,source=lab),lab)
for p in data['people']:
  if p['name']=='Frank P. Orsatti (agent)':
    _l='Chicago Sunday Tribune, Oct 10, 1937, p. 12: https://archive.lib.msu.edu/DMC/tribune/trib10101937/trib10101937012.pdf'
    p['photos']=[x for x in p.get('photos',[]) if 'jean-chatburn' not in x['src']]+[dict(src='photos/jean-chatburn-mrs-frank-orsatti-tribune-1937-10-10.jpg',caption='Jean Chatburn, Mrs. Frank Orsatti, 1937',source=_l)]
    p.setdefault('noteSources',[])
    if _l not in p['noteSources']:p['noteSources'].append(_l)
# --- Early Morris finds (LA Times, CFC, Water and Power Associates)
_WPA='Water and Power Associates: https://waterandpower.org/museum/Early_LA_Buildings%20(1900%20-%201925)_Page_2.html'
_L08='Los Angeles Times, Dec 31, 1908'; _L12='Los Angeles Times, Jan 19, 1912'; _CFC='Commercial & Financial Chronicle, Oct 22, 1904, p. 1681: https://archive.org/details/sim_commercial-and-financial-chronicle_1904-10-22_79_2052/page/n11'
data['milestones']=[m for m in data['milestones'] if m['title']!='Los Angeles quick to raise aid fund']
data['milestones'].append(dict(year=1908,kind='milestone',title='Los Angeles quick to raise aid fund',
 text="When the December 1908 earthquake devastated Messina and southern Italy, Los Angeles moved quickly to send relief. Italian consular agent Luigi Dell'Orto, Morris Orsatti and Secondo Guasti went out to solicit money in the business district and gathered the first thousand dollars, and the fund's headquarters opened at the Orsatti Steamship Company office, 220 North Spring Street.",
 sources=[_L08],
 photos=[dict(src='photos/la-quick-to-raise-aid-fund-latimes-1908-12-31.jpg',caption='"Los Angeles Quick to Raise Aid Fund" – Luigi Dell\'Orto, consular agent, with Morris Orsatti and Secondo Guasti, "the three men who gathered the first thousand dollars in Los Angeles for the benefit of the earthquake sufferers of Italy." Los Angeles Times, Dec 31, 1908',source=_L08)]))
for m in data['milestones']:
  if m['title']=='Morris and the Bank of Italy':
    m['kind']='business'
    m['text']=("Newspapers record Morris Orsatti as a banker as well as a steamship and railroad ticket agent. He was a vice-president of the International Savings & Exchange Bank of Los Angeles when it opened in 1904, and in 1912 the Los Angeles Times still listed him as vice-president of the International Bank. "
      "The bank's building stood at Spring and Temple streets, and by 1927 it carried a Bank of Italy sign: A.P. Giannini's bank, which came to Los Angeles in 1913 and later became Bank of America. "
      "Family lore holds that Morris was close to Giannini, and his agency served the same Italian immigrant families Giannini built his bank on.")
    m['sources']=list(dict.fromkeys([_CFC,_L12,_WPA,_L08]+m['sources']))
    m['photos']=[x for x in m.get('photos',[]) if not any(k in x['src'] for k in('morris-orsatti-portrait','international-'))]+[
     dict(src='photos/morris-orsatti-portrait-latimes-1908-12-31.jpg',caption='Morris Orsatti, 1908',source=_L08),
     dict(src='photos/international-savings-exchange-bank-1904-cfc.jpg',caption='"The International Savings & Exchange Bank opened for business several weeks ago in Los Angeles at 296 North Spring Street. The officers of the institution are Mr. John Lopizich, President; Jules Kauffman, A. Fusenot, Leon Escallier and Morris Orsatti, Vice-Presidents, and Charles Ewing, Cashier." Commercial & Financial Chronicle, Oct 22, 1904, p. 1681',source=_CFC),
     dict(src='photos/morris-orsatti-vp-international-bank-latimes-1912-01-19.jpg',caption='"Morris Orsatti, vice-president of the International Bank," at a gathering of the Italian colony, Los Angeles Times, Jan 19, 1912',source=_L12),
     dict(src='photos/international-bank-building-spring-temple-1910-wpa.jpg',caption='The International Bank Building on the southwest corner of Spring and Temple streets, 1910',source=_WPA),
     dict(src='photos/international-bank-bldg-bank-of-italy-sign-1927-wpa.jpg',caption='Los Angeles City Hall under construction, 1927; the International Bank Building stands to the south, with a sign reading Bank of Italy',source=_WPA)]
  if m['title']=='Morris Orsatti and the Prohibition agent':
    _a=" In November 1923 Morris Orsatti was sentenced to twenty years in the federal prison on McNeil Island and fined $2,100, then released on $50,000 bond pending his appeal."
    if _a.strip() not in m['text']:m['text']=m['text'].rstrip()+_a
    for x in ['Los Angeles Times, July 13, 1922','Los Angeles Times, Nov 6, 1923','Los Angeles Times, Nov 28, 1923']:
      if x not in m['sources']:m['sources'].append(x)
    m['photos']=[x for x in m.get('photos',[]) if 'latimes-192' not in x['src']]+[
     dict(src='photos/hold-suspects-in-liquor-ring-latimes-1922-07-13.jpg',caption='"Hold Suspects in Liquor Ring" – Los Angeles Times, July 13, 1922',source='Los Angeles Times, July 13, 1922'),
     dict(src='photos/twenty-years-for-orsatti-latimes-1923-11-06.jpg',caption='"Twenty Years for Orsatti: Fine Also Imposed on Him for Attempt to Bribe Dolley" – Los Angeles Times, Nov 6, 1923',source='Los Angeles Times, Nov 6, 1923'),
     dict(src='photos/morris-orsatti-released-on-bond-latimes-1923-11-28.jpg',caption='"Morris Orsatti Is Released on Bond" – Los Angeles Times, Nov 28, 1923',source='Los Angeles Times, Nov 28, 1923')]
for p in data['people']:
  if p['name']=='Al Orsatti':
    p.setdefault('noteSources',[])
    if 'Orsatti family' not in p['noteSources']:p['noteSources'].append('Orsatti family')
# --- dig2 finds (House Beautiful, St. Louis Post-Dispatch, Boston American, Kefauver report)
_K='Kefauver Committee report (U.S. Senate), Aug 31, 1951, pp. 63–64'
def _ph(m,src,cap,lab):
  m['photos']=[x for x in m.get('photos',[]) if x['src']!=src]+[dict(src=src,caption=cap,source=lab)]
  if lab not in m['sources']:m['sources'].append(lab)
_seen=set()
for m in data['milestones']:
  t=m['title']
  if t=="Ernie Orsatti's Oddity Shop and Florist":
    m['text']=m['text'].replace("on Sunset Boulevard with his brothers-in-law.","at 9130 Sunset Boulevard with his brothers-in-law – the same Sunset Strip address the family's talent agency used in the 1940s.")
    _ph(m,'photos/ernie-orsatti-oddity-shop-9130-sunset-ad-house-beautiful-1946-04.jpg','House Beautiful ad listing Ernie Orsatti Oddity Shop, 9130 Sunset Boulevard, Hollywood','House Beautiful, April 1946, p. 65: https://archive.org/details/housebeautiful88jannewy/page/n552');_seen.add(t)
  if t=='Gashouse Gang – 1934 champions':
    _ph(m,'photos/ernie-orsatti-frisch-deans-union-station-stlpd-1934-10-02.jpg','Manager Frankie Frisch, Ernie Orsatti (at left) and Paul and Dizzy Dean waving goodbye at Union Station as the Cardinals left for the World Series','St. Louis Post-Dispatch, Oct 2, 1934');_seen.add(t)
  if t=='Frank P. Orsatti dies':
    _ph(m,'photos/frank-orsatti-agent-dies-boston-american-1947-05-20.jpg','"Frank Orsatti, Agent, Dies – SANTA MONICA, Cal., May 20 (AP) – Frank Orsatti, 54, actors\' agent, died of a heart attack at his beach home here." Boston American, May 20, 1947','Boston American, May 20, 1947 (AP)');_seen.add(t)
  if t=='The Bugsy Siegel connection':
    a=' Testimony before the Senate\'s Kefauver Committee tied agent Frank P. Orsatti to Siegel directly: Irving Sherman, who was in California from 1937 to 1940, said he became friendly with Benjamin "Bugsy" Siegel and went to the track with him, and that Frank Orsatti, of the Orsatti Bros. Theatrical Agency, introduced them.'
    if 'Kefauver' not in m['text']:m['text']+=a
    _ph(m,'photos/kefauver-report-1951-p63-orsatti-introduced-sherman-to-siegel.jpg','Kefauver Committee report, 1951, p. 63: "While in California from 1937 to 1940, he became friendly with Benjamin \'Bugsy\' Siegel, and went to the track with him. He said that Frank Orsatti, of the Orsatti Bros. Theatrical Agency, introduced them."',_K);_seen.add(t)
  if t=='Phonovision':
    a=' The Senate\'s Kefauver Committee later reported that Irving Sherman returned to New York in 1940 as general manager of Phono-Vision Co., a subsidiary of the California company of which Frank P. Orsatti was president, and that Frank brought Sherman into contact with Frank Costello. Sherman negotiated with Costello over the Louisiana distributorship for the 10-cent movie machines, which Costello wanted for "Dandy Phil" Kastel.'
    if 'Kefauver' not in m['text']:m['text']+=a
    _ph(m,'photos/kefauver-report-1951-p64-orsatti-phonovision-costello.jpg','Kefauver Committee report, 1951, p. 64: Phono-Vision\'s California parent was a company "of which Frank P. Orsatti was president; Frank P. Orsatti brought Sherman into contact with Frank Costello," who sought the Louisiana distributorship for "Dandy Phil" Kastel.',_K);_seen.add(t)
assert len(_seen)==5,_seen
# --- mob dig: new Phonovision trade-press, Capone context photo, Photoplay wedding page
_FD='The Film Daily, June 1940: https://archive.org/details/filmdail77wids'
_FDA='The Film Daily, 1940 (Phonovision ad): https://lantern.mediahist.org/catalog/filmdail77wids_0122'
_LOC='Library of Congress: https://www.loc.gov/item/99472813/'
_PP='Photoplay, Aug 1937, p. 60'
_seen2=set()
for m in data['milestones']:
  t=m['title']
  if t=='Phonovision':
    a=(' Frank P. told The Film Daily that distribution contracts had been signed with representatives in every state and that some 40,000 sets had already been leased;'
       ' the partners leased the Edison studio in New York for production, Sax signed bandleader Abe Lyman for the first Phonovision short, and the first public showing was set for Jack Dempsey\'s restaurant.'
       ' Trade ads placed the Phonovision Corporation of America at 9130 Sunset Boulevard.')
    if 'Abe Lyman' not in m['text']:
      i=m['text'].find(' The Senate');m['text']=m['text'][:i]+a+m['text'][i:] if i>0 else m['text']+a
    _ph(m,'photos/phonovision-40k-headline-filmdaily-p1.jpg','"40,000 Phonovision Sets Leased, Asserts Orsatti" – The Film Daily, front page, June 1940',_FD)
    _ph(m,'photos/phonovision-40k-sets-orsatti-filmdaily.jpg','The 40,000-sets story continued: the partners "had leased the Edison studio here for production," with the first public showing "at Dempsey\'s restaurant"',_FD)
    _ph(m,'photos/phonovision-abe-lyman-orsatti-sax-filmdaily.jpg','"Sax Signs Abe Lyman For Phonovision Short" – Sam Sax, "partner with Frank P. Orsatti in the venture," lines up "name" bands for the nickel-in-the-slot talking movie machine',_FD)
    _ph(m,'photos/phonovision-ad-filmdaily.jpg','"A New and Sensational Idea Takes a Bow" – Phonovision Corporation of America trade ad, 9130 Sunset Blvd., Los Angeles',_FDA);_seen2.add(t)
  if t=='The Caress kidnapping trial':
    _ph(m,'photos/caress-hideout-el-sereno-1931-ucla.jpg','Reporters and investigators outside the house at 4700 Templeton Street, El Sereno, where Zeke and Helen Caress were held (Los Angeles Times Photographic Archive, UCLA Library Special Collections)','https://digital.library.ucla.edu/catalog/ark:/21198/z12k24q6')
    _ph(m,'photos/al-capone-sonny-gabby-hartnett-1931-loc.jpg','Period context: Al Capone and his son Sonny with Cubs catcher Gabby Hartnett at a 1931 Cubs–White Sox charity game in Chicago (not an Orsatti event)',_LOC);_seen2.add(t)
  if t=='An all-star wedding':
    m['text']=m['text'].replace('In May 1937 Vic Orsatti married','On May 29, 1937, Vic Orsatti married')
    _ph(m,'photos/june-lang-vic-wedding-bridesmaids-photoplay-1937-08.jpg','"June\'s Wedding" – Photoplay on "a \'June\' wedding on May 29th of that popular couple, June Lang and Vic Orsatti," with the kiss-at-the-altar close-up; Shirley Temple\'s parents and Anne Shirley were among the guests',_PP);_seen2.add(t)
assert len(_seen2)==3,_seen2
for m in data['milestones']:
  if m['title']=='Phonovision':
    _ph(m,'photos/frank-costello-kefauver-1951-commons.jpg','Frank Costello testifying before the Kefauver Committee, 1951 – the investigation whose report said Frank P. Orsatti brought Irving Sherman into contact with Costello over Phonovision (photo: Al Aumuller, New York World-Telegram & Sun)','Library of Congress: https://www.loc.gov/item/98506867/')
def _dd(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in('noteSources','nameSources','sources') and isinstance(v,list):o[k]=list(dict.fromkeys(x if isinstance(x,str) else json.dumps(x) for x in v)) if all(isinstance(x,str) for x in v) else v
            else:_dd(v)
    elif isinstance(o,list):[_dd(x) for x in o]
_dd(data)
for f in data['films']:
  if f['title']=='The Accountant' and f['year']==2016:
    for c in f['credits']:
      if c['person']=='Rowbie Orsatti':c['role']='Stunts (pre-vis)'
for f in data['films']:
  if f['title']=='The Falcon and the Winter Soldier' and f['year']==2021:
    f['credits']=[c for c in f['credits'] if c['person']!='Rowbie Orsatti']+[dict(person='Rowbie Orsatti',role='Stunt Rigger',source='Orsatti family')]
for f in data['films']:
  if f['title']=='Project X' and f['year']==2012:
    f['credits']=[c for c in f['credits'] if c['person']!='Rowbie Orsatti']+[dict(person='Rowbie Orsatti',role='Stunt Double: Thomas Mann',source='Orsatti family; https://www.imdb.com/name/nm1769066/')]
# --- Editorial cleanup: expanded bios, de-duplicated timeline cards, Poseidon/Mechanic/photo fixes
# Lasting content lives in editorial_cleanup.json; this block applies it after all digs/mutations.
_ED=json.load(open('editorial_cleanup.json'))
for p in data['people']:
  e=_ED['bios'].get(p['name'])
  if e:
    p['note']=e['note']
    # Merge noteSources: keep any post-proposal dig sources, prefer editorial order first
    p['noteSources']=list(dict.fromkeys(list(e.get('noteSources') or [])+list(p.get('noteSources') or [])))
for m in data['milestones']:
  e=_ED['milestones'].get(m['title'])
  if e:
    m['text']=e['text']
    if 'photos' in e: m['photos']=list(e['photos'])
    m['sources']=list(dict.fromkeys(list(e.get('sources') or [])+list(m.get('sources') or [])))
    if 'flag' in e:
      if e['flag'] is None: m.pop('flag',None)
      else: m['flag']=e['flag']
# World Series champion: ensure action duplicate removed even if reintroduced by photo maps
for m in data['milestones']:
  if m['title']==_ED['remove_photo']['milestone']:
    m['photos']=[x for x in m.get('photos',[]) if x.get('src')!=_ED['remove_photo']['src']]
# Mechanic: AFI credits Chicken Lickin driver only on 1972 original (afi_credits.json); strip copy-paste funfact from 2011 remake
_my=_ED['mechanic_chicken_year']
for f in data['films']:
  if f['title']=='The Mechanic' and f.get('year')!=_my:
    f['funFacts']=[x for x in f.get('funFacts',[]) if 'Chicken Lickin' not in x.get('text','')]
# Poseidon: apply merged fun fact (Wikipedia credit source on Ernie F. still preserves that URL)
for f in data['films']:
  if f['title']=='The Poseidon Adventure':
    f['funFacts']=list(_ED['poseidon_funfacts'])

# Family request: hide only Rex's person card; preserve historical mentions and assets.
data['people']=[p for p in data['people'] if p['name']!='Rex Orsatti (Rex Pierson)']

# ---- Originality pass (approved Nov 19, 2026): one home per story; no facts, photos or sources lost ----
def _rep(obj,key,old,new):
    assert old in obj[key], (key,old[:60]); obj[key]=obj[key].replace(old,new)
_P={p['name']:p for p in data['people']}; _M={m['title']:m for m in data['milestones']}
# Ken 1961 card -> already fully covered by Ken's bio; move its sources (if any new) into the bio, then drop the card
_ken=_M['Ken Orsatti joins SAG']; _kb=_P['Ken Orsatti (Alfred Kendall)']
_kb['noteSources']=list(dict.fromkeys(_kb.get('noteSources',[])+_ken.get('sources',[])))
assert not _ken.get('photos'); data['milestones']=[m for m in data['milestones'] if m is not _ken]
# Ernie bio: birth/parents live on the 1902 card; agency-join lives on the 1935 card
_e=_P['Ernie Orsatti']
_rep(_e,'note',' Born in Los Angeles on September 8, 1902, he was the sixth of seven children of Italian immigrants Maurizio and Maria (Manze) Orsatti, known in America as Morris and Mary.','')
_rep(_e,'note','After his last major-league game he joined brothers Frank, Vic and Al in the talent agency. Other ventures included','Beyond the family talent agency, his ventures included')
# Bail Bonds card: cemetery stays in Ernie's bio
_rep(_M['Orsatti Bail Bonds'],'text',' He is buried at San Fernando Mission Cemetery.','')
# Frank P. bio: death details live on the 1947 card
_rep(_P['Frank P. Orsatti (agent)'],'note','Frank P. died of a heart attack at his Santa Monica beach home on May 19, 1947. ','')
# 1958 card: Ernie Sr.'s career summary lives in his bio and the 1931 card
_rep(_M['Scouted by the Dodgers'],'text','as the son of the former major league star – Ernie Orsatti Sr., who played for the St. Louis Cardinals from 1927 to 1935 and won two World Series titles.','as the son of the former major league star Ernie Orsatti Sr.')
# 1963 card: Merchant Marine years live on the 1968 card
_rep(_M['Frank H. tries the family game'],'text',' He later spent ten years in the Merchant Marine before becoming a stuntman.','')
# Ernie F. bio: Death Wish 3 award details live on the 1986 card
_rep(_P['Ernie F. Orsatti'],'note','won Best Stunt Coordinator for a feature film for Death Wish 3 at the 1986 Stunt Man Awards, sharing the category with Gary McLarty.','won a 1986 Stunt Man Award.')
# Noon bio: Hawkeye details live on the 2022 card
_rep(_P['Noon Orsatti'],'note','Two 2022 Primetime Emmy nominations for Hawkeye (stunt coordination; stunt performance, "Echoes").','Emmy-nominated for Hawkeye (2022).')
# Rowbie bio: approved rewrite (Nov 29, 2026) intentionally keeps the Cheaper by the Dozen memory
# Film fun facts
_dga=_M['Noon earns his DGA card']
for _f in data['films']:
    if _f['title']=='Planet of the Apes' and _f['year']==1968:
        for _x in _f['funFacts']:
            if _x['text'].startswith("Frank H. Orsatti's first stunt job"): _x['text']="Frank H. Orsatti's first stunt job (1968)."
    if _f['title']=='The Poseidon Adventure' and _f['year']==1972:
        for _x in _f['funFacts']:
            if _x['text'].startswith('Ernie F. Orsatti is best known for his skylight fall'): _x['text']="Ernie F.'s 32-ft skylight fall is told on the 1972 timeline card."
    if _f['title'] in ('Serpico','Highlander II: The Quickening','Stop at Nothing'):
        _keep=[]
        for _x in _f.get('funFacts',[]):
            if _x['text'] in ("Frank H. Orsatti was the film's stunt coordinator.","Noon Orsatti earned his DGA card here, as second unit director."):
                _s=_x.get('source')
                if _f['title']=='Stop at Nothing':
                    if _s and _s not in _dga['sources']: _dga['sources'].append(_s)
                elif _s and not any(_s in (c.get('source') or '') for c in _f['credits']):
                    _c=[c for c in _f['credits'] if c['person'].startswith('Frank H.')][0]; _c['source']=(_c.get('source')+'; ' if _c.get('source') else '')+_s
            else: _keep.append(_x)
        _f['funFacts']=_keep
# Per-card labels for the eight baseball cards (replaces the shared "Diamond" label)
_LABELS={'Climbing the Cardinals farm':'Minor Leagues','MLB debut – St. Louis Cardinals':'Big League Debut','World Series champion':'Four World Series',"Best season: .336 – and Rickey's phone trick":'Career Year','Gashouse Gang – 1934 champions':'1934 Champions','One last season':'Final Season','Scouted by the Dodgers':'Next Generation','Frank H. tries the family game':'Cardinals Draft'}
for _m in data['milestones']:
    if _m['kind']=='baseball' and _m['title'] in _LABELS: _m['label']=_LABELS[_m['title']]
assert sum(1 for m in data['milestones'] if m.get('label'))==8
# Distinct titles for look-alike cards (applied last; other blocks key on the old titles)
_RETITLE={'Noon Orsatti joins SAG':'Noon joins SAG at age six','Rowbie Orsatti joins SAG':'A fourth generation in SAG','Ernie F. earns his DGA card':'Ernie F. joins the Directors Guild','Noon earns his DGA card':"Noon's second-unit debut earns his DGA card"}
_RETITLE_PENDING=_RETITLE
# 1902 birth card: keep the research note internal only (app.js displays m.flag; internalNote is not rendered)
for _m in data['milestones']:
  if _m['title']=='Ernest Ralph Orsatti is born' and _m.get('flag'):
    _m['internalNote']=_m.pop('flag')
# Brink! / The Practice credit updates (approved by family; IMDb full credits for Ernie F. on Brink!)
for _f in data['films']:
  if _f['title']=='Brink!' and _f['year']==1998:
    _f['imdb']='https://www.imdb.com/title/tt0162212/'
    for _c in _f['credits']:
      if _c['person']=='Noon Orsatti': _c['role']='Stunt coordinator and stunts'
    if not any(_c['person'].startswith('Ernie F. Orsatti') for _c in _f['credits']):
      _f['credits'].insert(0,dict(person='Ernie F. Orsatti (1940–2020)',role='Stunt coordinator',source='https://www.imdb.com/title/tt0162212/fullcredits/'))
    _ff=dict(text='Noon Orsatti filmed the entire downhill race on rollerblades, skating alongside the action with a camera in hand.',source='Orsatti family')
    if _ff not in _f.setdefault('funFacts',[]): _f['funFacts'].append(_ff)
  if _f['title']=='The Practice' and _f['type']=='tv':
    for _c in _f['credits']:
      if _c['person']=='Noon Orsatti' and _c['role'].startswith('Stunt double'): _c['role']='Stunt double and stunt coordinator (seasons 2–4, 1997–2000)'
# 1931 Metropolitan Studios (W754) premium portrait of Ernie on the 1931 World Series card
_ERNIE31=dict(src='photos/ernie-orsatti-1931-metropolitan-studios.jpg',caption='Ernie Orsatti of the St. Louis Cardinals, in a 1931 Metropolitan Studios premium photograph.',source='https://photos.imageevent.com/apspr/baseballcards/worchcigarsets/mlballscans/large/orsatti.jpg')
for _m in data['milestones']:
  if _m['title']=='World Series champion' and _m['year']==1931 and not any(x.get('src')==_ERNIE31['src'] for x in _m.get('photos',[])):
    _m.setdefault('photos',[]).append(dict(_ERNIE31))
# --- Jason (2027): Rowbie stunt double for Matthew Sato (family-confirmed Nov 19, 2026; on Rowbie's IMDb)
data['films']=[f for f in data['films'] if not (f['title']=='Jason' and f['year']==2027)]
data['films'].append(dict(title='Jason',year=2027,releaseDate='2027-08-13',type='movie',tmdb='https://www.themoviedb.org/movie/1519647-jason',imdb='https://www.imdb.com/title/tt7464054/',poster=None,boxOffice=None,boxOfficeText=None,boxOfficeSource=None,
  credits=[dict(person='Rowbie Orsatti',role='Stunt double: Matthew Sato',source='https://deadline.com/2026/11/new-friday-13-movie-jason-cast-release-date-title-1237226827/; https://www.imdb.com/name/nm1769066/')],
  funFacts=[],media=[],yearSource='https://deadline.com/2026/11/new-friday-13-movie-jason-cast-release-date-title-1237226827/ (Steve Miner directs; 13th Friday the 13th film; theatrical release Aug 13, 2027)'))
_k=[f for f in data['films'] if f.get('boxOffice')]
data['boxOfficeSummary'].update(total=sum(f['boxOffice'] for f in _k),withData=len(_k),films=sum(1 for f in data['films'] if f['type']=='movie'),tvShows=sum(1 for f in data['films'] if f['type']=='tv'))
# --- 2027 credits read plainly (family decision Nov 19, 2026): drop "(upcoming…)" wording; year already shows 2027
import re as _re
for _f in data['films']:
    for _c in _f['credits']:
        _c['role']=_re.sub(r'\s*\(upcoming(?:, \d{4})?\)','',_c['role'])
# --- Scrubs: Rowbie's Pilgrim Kid credit is S5E21 "My Fallen Idol", aired May 2, 2006 (IMDb, TMDB, Rotten Tomatoes); credit-level year so Noon's 2003–2009 run is untouched
for _f in data['films']:
    if _f['title']=='Scrubs' and _f['type']=='tv':
        for _c in _f['credits']:
            if _c['person']=='Rowbie Orsatti' and _c['role']=='as Pilgrim Kid · 1 episode': _c['year']=2006
# --- Dec 13, 2026 updates (approved by family)
def _filmrec(title,year): return [f for f in data['films'] if f['title']==title and f['year']==year]
for _f in _filmrec('Jason',2027): _f['poster']='posters/jason-2027-imdb.jpg'
for _f in _filmrec('Criminal Minds',2011):
    for _c in _f['credits']:
        if _c['person']=='Rowbie Orsatti':
            _c['role']='Stunts (2 eps, 2011–2012)'; _c['source']=_c['source']+'; https://www.imdb.com/title/tt2174385/fullcredits/'
for _f in _filmrec('The Terminal List',2026):
    for _c in _f['credits']:
        if _c['person']=='Noon Orsatti':
            _c['role']='Co-stunt coordinator (Season 2, 8 eps)'; _c['source']=_c['source']+'; https://www.imdb.com/title/tt42592176/fullcredits/'
for _f in _filmrec('Light as a Feather',2018): _f['year']=2019   # IMDb: Rowbie's episode is 2019
_new=[
 dict(title='The Gospel of Christmas',year=2026,type='movie',tmdb=None,imdb='https://www.imdb.com/title/tt38420997/',poster=None,credits=[dict(person='Noon Orsatti',role='Stunt utility',source='https://www.imdb.com/name/nm0650687/; https://www.metacritic.com/movie/the-gospel-of-christmas/credits/')]),
 dict(title='Sub Urban: Cirque',year=2021,type='music_video',tmdb=None,imdb='https://www.imdb.com/title/tt14183864/',poster=None,credits=[dict(person='Rowbie Orsatti',role='Stunt double: Sub Urban',source='https://www.imdb.com/name/nm1769066/fullcredits/')]),
 dict(title='Good Luck, and Godspeed',year=2010,type='short',tmdb=None,imdb='https://www.imdb.com/title/tt1776199/',poster=None,credits=[dict(person='Rowbie Orsatti',role='Stunts',source='https://www.imdb.com/name/nm1769066/fullcredits/')]),
]
for _n in _new:
    data['films']=[f for f in data['films'] if not (f['title']==_n['title'] and f['year']==_n['year'])]
    data['films'].append(dict(boxOffice=None,boxOfficeText=None,boxOfficeSource=None,funFacts=[],media=[],**_n))
_k=[f for f in data['films'] if f.get('boxOffice')]
data['boxOfficeSummary'].update(total=sum(f['boxOffice'] for f in _k),withData=len(_k),films=sum(1 for f in data['films'] if f['type'] in ('movie','short')),tvShows=sum(1 for f in data['films'] if f['type']=='tv'))
for _m in data['milestones']:
  if _m['title'] in _RETITLE_PENDING: _m['title']=_RETITLE_PENDING[_m['title']]
# --- The Gospel of Christmas (2026): poster from its IMDb title page (Dec 13, 2026)
for _f in data['films']:
    if _f['title']=='The Gospel of Christmas' and _f['year']==2026: _f['poster']='posters/gospel-of-christmas-2026-imdb.jpg'
# --- Sub Urban: Cirque (2021) and Good Luck, and Godspeed (2010): images from their IMDb title pages (Dec 13, 2026)
for _f in data['films']:
    if _f['title']=='Sub Urban: Cirque' and _f['year']==2021: _f['poster']='posters/sub-urban-cirque-2021-imdb.jpg'
    if _f['title']=='Good Luck, and Godspeed' and _f['year']==2010: _f['poster']='posters/good-luck-and-godspeed-2010-imdb.jpg'
# --- Sub Urban: Cirque (2021): official music video embed in its pop-up (Dec 13, 2026)
for _f in data['films']:
    if _f['title']=='Sub Urban: Cirque' and _f['year']==2021 and not any(m.get('id')=='6vNh-QW6Hlc' for m in _f.get('media',[])):
        _f['media']=_f.get('media',[])+[{'type':'youtube','title':'Sub Urban - Cirque [Official Music Video]','url':'https://www.youtube.com/watch?v=6vNh-QW6Hlc','id':'6vNh-QW6Hlc'}]
# --- Official trailers in film pop-ups, first batch (Dec 13, 2026)
_TRAILERS=[('Extraction 2', 2023, 'EXTRACTION 2 | Official Trailer | Netflix', 'Y274jZs5s7s'), ('Hawkeye', 2021, 'Marvel Studios’ Hawkeye | Official Trailer | Disney+', '5VYb3B1ETlk'), ('Thunderbolts*', 2025, 'Marvel Studios’ Thunderbolts* | Final Trailer | In Theaters May 2', '-sAOWhvheK8'), ('Project X', 2012, 'Project X - Official Trailer 2 [HD]', 'l5m4bPQLPZ8'), ('Let Me In', 2010, 'Let Me In - Official UK Trailer (2010)', 'NyXBtJA9JJc'), ('The Terminator', 1984, 'THE TERMINATOR (1984) | Official Trailer | MGM', 'nGrW-OR2uDk'), ('First Blood', 1982, 'First Blood (1982 Movie) Official 40th Anniversary Trailer - Sylvester Stallone', 'Rl_4vPKDijQ'), ('Beetlejuice', 1988, 'Beetlejuice - Original Theatrical Trailer', 'GuyNP-XyFHs'), ('Hoosiers', 1986, 'Hoosiers (1986) | Official Trailer | MGM Studios', '12h5KGHU8Mg'), ("Bill & Ted's Excellent Adventure", 1989, "BILL & TED'S EXCELLENT ADVENTURE (1988) | Official Trailer | MGM", 'oUDIBzecP1I'), ('The Poseidon Adventure', 1972, 'The Poseidon Adventure | #TBT Trailer | 20th Century FOX', 'H_5w-WmSdz0')]
for _t,_y,_ti,_id in _TRAILERS:
    for _f in data['films']:
        if _f['title']==_t and _f['year']==_y and not any(m.get('id')==_id for m in _f.get('media',[])):
            _f['media']=_f.get('media',[])+[{'type':'youtube','title':_ti,'url':'https://www.youtube.com/watch?v='+_id,'id':_id}]
# --- Official trailers in pop-ups, newest titles first (Dec 13, 2026)
_TRAILERS_NEW=[('The Gospel of Christmas', 2026, 'Tyler Perry’s The Gospel of Christmas | Official Trailer | Netflix', 'lXh2rNl2wdQ'), ('The Terminal List', 2026, 'The Terminal List Season 2 - Official Trailer | Prime Video', 'sGmhziz9MoE'), ('Beauty in Black', 2026, 'Tyler Perry’s Beauty in Black | Official Trailer | Netflix', '0dclNQV71-k'), ('The Oval', 2026, 'Tyler Perry Presents: The Oval (Trailer)', 'Jd1Oh1e_HEE'), ("You're Cordially Invited", 2025, "You're Cordially Invited - Official Trailer | Prime Video", 'fWSNV4GiaYs'), ('Bride Hard', 2025, 'Bride Hard | Official Trailer', 'q0v62aE6YRs'), ('Stranger Things', 2025, 'Stranger Things 5 | Official Trailer | Netflix', 'PssKpzB0Ah0'), ('Ballard', 2025, 'BALLARD - Official Trailer | Prime Video | July 9', '9nKRJGXgK0Q'), ('The Runarounds', 2025, 'The Runarounds – Official Trailer | Prime Video', '-CWi5_hU_-o'), ('Captain America: Brave New World', 2025, 'Captain America: Brave New World | Official Trailer', '1pHDWnXmK7Y'), ("Madea's Destination Wedding", 2025, 'Tyler Perry’s Madea’s Destination Wedding | Official Trailer | Netflix', 'WdAYvmk4QjA'), ('Borderlands', 2024, 'Borderlands (2024) Official Trailer - Cate Blanchett, Kevin Hart, Jack Black', 'lU_NKNZljoQ'), ('Fly Me to the Moon', 2024, 'FLY ME TO THE MOON - Official Trailer (HD)', 'lW7enw6mFxs'), ('Agatha All Along', 2024, 'Marvel Television’s Agatha All Along | Official Trailer | Disney+', 'R9pXbNz6Vbw'), ('Secret Headquarters', 2022, 'Secret Headquarters | Official Trailer | Paramount+ UK & Ireland', 'OjIz3knndzo'), ('The Falcon and the Winter Soldier', 2021, 'Official Trailer | The Falcon and the Winter Soldier | Disney+', 'IWBsDaFWyTE'), ('Extraction', 2020, 'Extraction | Official Trailer | Screenplay by JOE RUSSO Directed by SAM HARGRAVE | Netflix', 'L6P3nI6VnlY'), ('Gemini Man', 2019, 'Gemini Man (2019) - Official Trailer - Paramount Pictures', 'AbyJignbSj0'), ('Avengers: Endgame', 2019, "Marvel Studios' Avengers: Endgame - Official Trailer", 'TcMBFSGVi1c')]
for _t,_y,_ti,_id in _TRAILERS_NEW:
    for _f in data['films']:
        if _f['title']==_t and _f['year']==_y and not any(m.get('id')==_id for m in _f.get('media',[])):
            _f['media']=_f.get('media',[])+[{'type':'youtube','title':_ti,'url':'https://www.youtube.com/watch?v='+_id,'id':_id}]
# --- Official trailers in pop-ups, 2019 back to 2008 (Dec 13, 2026)
_TRAILERS_B2=[('Skyfire', 2019, 'Skyfire - Official Trailer', 'Ia3bZdPSmXY'), ('The Orville', 2019, 'The Orville: New Horizons | Trailer | Hulu', 'G982GjpWZDU'), ('Light as a Feather', 2019, 'Light as a Feather | Official Series Trailer', 'vWQ3wLfkRVw'), ('Avengers: Infinity War', 2018, "Marvel Studios' Avengers: Infinity War Official Trailer", '6ZfuNTqbHE8'), ('Black Panther', 2018, "Marvel Studios' Black Panther - Official Trailer", 'xjDjIWPwcPU'), ('Spider-Man: Homecoming', 2017, 'SPIDER-MAN: HOMECOMING - Official Trailer (HD)', 'rk-dF1lIbIg'), ('John Wick: Chapter 2', 2017, 'John Wick: Chapter 2 (2017 Movie) Official Trailer – ‘Wick Goes Off’', 'ChpLV9AMqm4'), ('Captain America: Civil War', 2016, "Marvel's Captain America: Civil War - Trailer 2", 'dKrVegVI0Us'), ('The Accountant', 2016, 'The Accountant - Official Trailer 2 [HD]', '0KHOVlEpMyY'), ('Lethal Weapon', 2016, 'Official Trailer | LETHAL WEAPON', 'cXZdEmvcFdU'), ('Murder in the First', 2015, 'Trailer | Murder in the First | TNT', 'EiTOknBVCFk'), ('Ride Along', 2014, 'Ride Along Official Trailer [Universal Pictures] [HD]', 'SD4cQwr7n5Y'), ('The Hunger Games: Catching Fire', 2013, 'The Hunger Games: Catching Fire - Official Trailer', 'MkvUNfySGQU'), ('Escape Plan', 2013, 'Escape Plan (2013 Movie) Official 4K Trailer - Sylvester Stallone, Arnold Schwarzenegger', 'etWeYkQ_KLw'), ('Grown Ups 2', 2013, 'GROWN UPS 2 - Official Trailer', 'Sq5CIH0duMk'), ('Stolen', 2012, 'Stolen - Full Trailer', '7T4cYMrmsC0'), ('Bullet to the Head', 2012, 'Bullet to the Head - Official Trailer [HD]', 'qGDyslD68as'), ('The Expendables 2', 2012, 'The Expendables 2 (2012) - Official Trailer #1', 'ip_CYHdyUBs'), ('Trespass', 2011, 'Trespass - Trailer', '3IwJBxADNLA'), ('Conan the Barbarian', 2011, 'Conan the Barbarian (2011) - Official Trailer - "A Legend Will Rise"', 'P3L7tRQzDEQ'), ('The Mechanic', 2011, 'The Mechanic - Official Trailer', 'lLCMbc1WBI4'), ('In Time', 2011, 'In Time | Official Trailer | 20th Century FOX', 'xhYUaR5QiUs'), ('The Expendables', 2010, 'The Expendables (2010) - Official Trailer #1', '8KtYRALe-xo'), ('Once Fallen', 2010, 'Once Fallen - Official Trailer (2010)', 'HHZ79C8u6bo'), ('The Pink Panther 2', 2009, 'Watch the trailer for Pink Panther 2 - In Theaters 2/6/09', 'rXoA6HRjDro'), ('Big Love', 2009, 'Big Love: Season 5 Trailer #2 (HBO)', 'Wsh-rWT0P2M'), ('Angels & Demons', 2009, 'ANGELS & DEMONS - In Theaters 5/15/09', 'ekfTP1UQG1o'), ('Ninja Assassin', 2009, 'Ninja Assassin - Trailer', 'AcBPlzZS1mw'), ('Made of Honor', 2008, 'Watch the Trailer for Made of Honor', 'XFQN3biQ4x8'), ('Strange Wilderness', 2008, 'Strange Wilderness - Trailer', 'ZKyowLXH8sk'), ('Speed Racer', 2008, 'Speed Racer - Original Theatrical Trailer', 'M_RpBi3W1Eo'), ('Bangkok Dangerous', 2008, 'Bangkok Dangerous - Trailer', 'JlnaVnS59CI')]
for _t,_y,_ti,_id in _TRAILERS_B2:
    for _f in data['films']:
        if _f['title']==_t and _f['year']==_y and not any(m.get('id')==_id for m in _f.get('media',[])):
            _f['media']=_f.get('media',[])+[{'type':'youtube','title':_ti,'url':'https://www.youtube.com/watch?v='+_id,'id':_id}]
# --- Official trailers in pop-ups, 2007 back to 2003 (Dec 13, 2026)
_TRAILERS_B3=[('The Pink Panther', 2006, 'THE PINK PANTHER | Official Trailer | MGM Studios', 'er7sxi-ur1A'), ("It's Always Sunny in Philadelphia", 2006, "It's Always Sunny In Philadelphia | Official Series Trailer | FX", 'blLAdGYPhiQ'), ('Nip/Tuck', 2006, 'Nip/Tuck | Official Series Trailer | FX', 'v6JdfGMQK98'), ('Entourage', 2004, '‘It’s Hollywood, Baby’ Trailer | Entourage | HBO Classics', 'K511zyLRWCU'), ('In Good Company', 2004, 'In Good Company Trailer', 'u8bNAa2gcMM'), ('Cheaper by the Dozen', 2003, 'Cheaper by the Dozen | Official Trailer | Disney+', 'Wq8Nsc5r2So'), ('The League of Extraordinary Gentlemen', 2003, 'The League of Extraordinary Gentlemen | #TBT Trailer | 20th Century FOX', 'fndHh-SEDe0'), ('Scrubs', 2003, 'Official Trailer | Scrubs Season 2', 'PYvHf75iiRw'), ('The Cat in the Hat', 2003, "DR. SEUSS' THE CAT IN THE HAT (2003) | Theatrical Trailer | Amblin", 'oIPq9Kp-9A0')]
for _t,_y,_ti,_id in _TRAILERS_B3:
    for _f in data['films']:
        if _f['title']==_t and _f['year']==_y and not any(m.get('id')==_id for m in _f.get('media',[])):
            _f['media']=_f.get('media',[])+[{'type':'youtube','title':_ti,'url':'https://www.youtube.com/watch?v='+_id,'id':_id}]
# --- Official trailers in pop-ups, 2002 back to 1968 (Dec 13, 2026)
_TRAILERS_B4=[('Black Knight', 2001, 'Black Knight | Official Trailer | Netflix', 'Se26Op9sEC8'), ('Not Another Teen Movie', 2001, 'NOT ANOTHER TEEN MOVIE [2001] - Official Trailer (HD)', 'f1sbQf58B50'), ('Pleasantville', 1998, 'Pleasantville - Original Theatrical Trailer', 'Q-4pnXcqyt0'), ('Fear and Loathing in Las Vegas', 1998, 'Fear and Loathing in Las Vegas - Trailer', '7BqMU0XnCUI'), ('Tremors 2: Aftershocks', 1996, 'Tremors 2: Aftershocks - Trailer', 'Bh10ydLT6qU'), ('A Very Brady Sequel', 1996, 'A Very Brady Sequel - Trailer', 'BKkq5Iqujuw'), ('The Truth About Cats & Dogs', 1996, 'The Truth About Cats & Dogs | #TBT Trailer | 20th Century FOX', '6nFJcAt-ktU'), ('One Fine Day', 1996, 'One Fine Day | #TBT Trailer | 20th Century FOX', 'BJjj_v33mTs'), ('Getting Even with Dad', 1994, 'GETTING EVEN WITH DAD (1994) | Official Trailer | MGM', 'idx2k39SU5M'), ('True Romance', 1993, 'True Romance - Original Theatrical Trailer', 'P6DW0HtpT-0'), ('Hot Shots! Part Deux', 1993, 'Hot Shots! Part Deux | #TBT Trailer | 20th Century FOX', '1FkxFFAHMws'), ('Benny & Joon', 1993, 'Benny & Joon (1993) | Official Trailer | MGM Studios', 'oPjBb1qeiK4'), ('Grumpy Old Men', 1993, 'Grumpy Old Men - Original Theatrical Trailer', 'D6DAbsMkI_0'), ('Cop & 1/2', 1993, 'Cop and a Half - Trailer', 'tKWIo3b_4T0'), ('Lethal Weapon 3', 1992, 'Lethal Weapon 3 - Trailer 1', 'qGqEpNGwanc'), ('L.A. Law', 1991, 'LA Law: Season 1 (1986) OFFICIAL TRAILER HD', 'rtR4mErD5Es'), ('The Last Boy Scout', 1991, 'The Last Boy Scout - Trailer', 'i2Qiciv2of0'), ('Point Break', 1991, 'Point Break - Official Trailer [HD]', 'ncvFAm4kYCo'), ('Ghost Dad', 1990, 'Ghost Dad - Trailer', 'qtGlQLrO6Gk'), ('The Adventures Of Ford Fairlane', 1990, 'The Adventures of Ford Fairlane | #TBT Trailer | 20th Century FOX', '3KzDof_9Au4'), ("National Lampoon's Christmas Vacation", 1989, "National Lampoon's Christmas Vacation - Theatrical Trailer", 'tLVd4ipC5Lc'), ('Lethal Weapon 2', 1989, 'Lethal Weapon 2 - Trailer #1', 'xGcCI8JWCic'), ("The 'Burbs", 1989, "The 'Burbs (1989) - Official Trailer", 'pyRUijyrXr4'), ('Road House', 1989, 'Road House (1989) | Official Trailer | MGM Studios', 'YH3BMICpXyA'), ('Lock Up', 1989, 'LOCK UP - Official Trailer - Restored for the first time', 'dUFLTi-nKmk'), ('Phantasm II', 1988, 'Phantasm II (1988) Official Trailer', 'd3EA05pcefg'), ('The Presidio', 1988, 'The Presidio - Trailer', 'L0D-qlZkD8A'), ('Death Wish 4: The Crackdown', 1987, 'Death Wish 4: The Crackdown (1987) | Official Trailer | MGM', 'hOwFQS1eN0w'), ('Big Shots', 1987, 'Original Theatrical Trailer | Big Shots | Warner Archive', 'jPJiv6xO_Ok'), ('Back to School', 1986, 'Back to School (1986) | Official Trailer | MGM Studios', 'drpmyHAChWw'), ('Legal Eagles', 1986, 'Legal Eagles - Trailer', 'Bu22X2wwgDM'), ('Death Wish 3', 1985, 'DEATH WISH 3 (1985) | Official Trailer | MGM', 'f81KM4KF5T0'), ('Into the Night', 1985, 'Into The Night (1985) - Official Trailer', 'ocj8ceZPM9Q'), ('The Woman In Red', 1984, 'THE WOMAN IN RED (1984) | Official Trailer | MGM', '45ofiq9cWiY'), ('D.C. Cab', 1983, 'D.C. Cab - Trailer', 'HULOdhGoEsw'), ('Death Wish II', 1982, 'DEATH WISH II (1982) | Official Trailer | MGM', 'y4L65odzonc'), ('The Swarm', 1978, 'The Swarm - Original Theatrical Trailer', 'Q1UjsSY0BFI'), ('The Gumball Rally', 1976, 'The Gumball Rally - Original Theatrical Trailer', 'tKF390MNM7k'), ('Night Moves', 1975, 'Night Moves - Original Theatrical Trailer', '6iP6ugUiM4Y'), ('Serpico', 1973, 'SERPICO (1973) | 4K Restoration | Official Trailer | Dir. by Sidney Lumet & starring Al Pacino', 'eoP6bH2ymFo'), ('The Arrangement', 1969, 'Trailer | The Arrangement | Warner Archive', 'VrdOx6K8Txw'), ('Bullitt', 1968, 'Bullitt Trailer', '2TKo_HOfKMI')]
for _t,_y,_ti,_id in _TRAILERS_B4:
    for _f in data['films']:
        if _f['title']==_t and _f['year']==_y and not any(m.get('id')==_id for m in _f.get('media',[])):
            _f['media']=_f.get('media',[])+[{'type':'youtube','title':_ti,'url':'https://www.youtube.com/watch?v='+_id,'id':_id}]
# --- The Golden Child (1986): official trailer in pop-up (Dec 13, 2026)
for _f in data['films']:
    if _f['title']=='The Golden Child' and _f['year']==1986 and not any(m.get('id')=='S7d9PyMIFFY' for m in _f.get('media',[])):
        _f['media']=_f.get('media',[])+[{'type':'youtube','title':'The Golden Child - Trailer','url':'https://www.youtube.com/watch?v=S7d9PyMIFFY','id':'S7d9PyMIFFY'}]
# --- The Third Vehicle (2005): poster from its IMDb title page, black bars trimmed (Dec 14, 2026)
for _f in data['films']:
    if _f['title']=='The Third Vehicle' and _f['year']==2005: _f['poster']='posters/the-third-vehicle-2005-imdb.jpg'
# --- Trailers batch 5 (Dec 14, 2026): Project X swap to non-age-restricted official Warner Bros. trailer; 10 newly verified official trailers
for _f in data['films']:
    if _f['title']=='Project X' and _f['year']==2012:
        _f['media']=[{'type':'youtube','title':'Project X - Trailer 1','url':'https://www.youtube.com/watch?v=p8_U0n2oIHA','id':'p8_U0n2oIHA'} if m.get('id')=='l5m4bPQLPZ8' else m for m in _f.get('media',[])]
_TRAILERS_B5=[('Drive Angry', 2011, 'DRIVE ANGRY 3D Trailer', 'lgIzYNHybgk'), ('Rambo', 2008, 'Rambo in UK Cinemas Feb 22', 'qupYhdVcSw8'), ('Club Dread', 2004, "Broken Lizard's Club Dread", 'lRCw4tNr42Q'), ('Just Married', 2003, 'Just Married', '3C-sYJmfeoE'), ("Big Momma's House", 2000, "Big Momma's House", 'W1byT7Vw8XE'), ('Men of Honor', 2000, 'Men Of Honor', 'OLBB351Ao1A'), ('Doctor Dolittle', 1998, 'Dr. Dolittle', 'jr-zWZy2pl0'), ('Cool As Ice', 1991, 'Cool As Ice - Trailer', '3LMnFmAGTCs'), ('Planet of the Apes', 1968, 'Planet Of The Apes (1968)', '34ihJ0O64co'), ('The Green Berets', 1968, 'Les Bérets Verts - Bande Annonce Officielle (VOST) -  John Wayne / David Janssen', 'wN_ZoyEGTvQ')]
for _t,_y,_ti,_id in _TRAILERS_B5:
    for _f in data['films']:
        if _f['title']==_t and _f['year']==_y and not any(m.get('id')==_id for m in _f.get('media',[])):
            _f['media']=_f.get('media',[])+[{'type':'youtube','title':_ti,'url':'https://www.youtube.com/watch?v='+_id,'id':_id}]
# Serve remote Commons hotlinks from local copies (same rendition, byte-identical; see localized_photos.json)
_LOC=json.load(open('localized_photos.json'))
def _localize(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='src' and isinstance(v,str) and v in _LOC: o[k]=_LOC[v]
            else: _localize(v)
    elif isinstance(o,list):
        for v in o: _localize(v)
_localize(data)
json.dump(data,open('data.json','w'),indent=1,ensure_ascii=False)
print(len(fl),len(known),data['boxOfficeSummary']['total'])

import runpy
runpy.run_path('build_og.py')  # share images (og-v2.png, og/people/*.png) before the SEO tags that point at them
# Static SEO layer (people pages, index meta/JSON-LD/noscript, sitemap, robots)
runpy.run_path('build_seo.py')
