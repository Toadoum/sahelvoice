"""Build sahelvoice.app: home, about and API pages (FR, EN), pilot form, and the shared header/footer of every page.
Run from the repository root:  python3 tools/build.py"""
import json, re, html, pathlib, segno
R = pathlib.Path(__file__).resolve().parent.parent
V = "202701022"
part = lambda n, l: (R/f"tools/partials/{n}.{l}.html").read_text(encoding="utf-8")
LOGO = '<svg width="30" height="30" viewBox="0 0 42 42" aria-hidden="true"><rect width="42" height="42" rx="11" fill="#2e3c8c"/><g stroke="#fff" stroke-width="3" stroke-linecap="round"><path d="M11 25v-8"/><path d="M16 29V13"/><path d="M21 26V16" stroke="#3ddc97"/><path d="M26 22v-4"/><path d="M31 24v-6"/></g></svg>'
SITE, APP = "https://sahelvoice.app", "https://app.sahelvoice.app"
PAIRS = {"/": "/en/", "/pilote/": "/en/pilot/", "/a-propos/": "/en/about/", "/api/": "/en/api/", "/traduction/": "/en/translation/",
         "/conditions/": "/en/terms/", "/confidentialite/": "/en/privacy/"}
QR = segno.make(SITE + "/pilote/", error="m").svg_inline(scale=4, border=0, dark="#18215a").replace("<svg", '<svg aria-hidden="true"', 1)
QR = re.sub(r'width="(\d+)" height="(\d+)"', r'viewBox="0 0 \1 \2"', QR)

T = {
"fr": dict(
  home="/", how="/#fonctionnement", pilot="/pilote/", about="/a-propos/", api="/api/", tr="/traduction/", terms="/conditions/", priv="/confidentialite/",
  nav=["Comment ça marche", "Démo", "Le pilote", "À propos", "Connexion", "Demander un pilote"], navl="Navigation principale", lang="Langue", skip="Aller au contenu",
  foot="Des enquêtes sur WhatsApp, par écrit ou à voix haute, pour les organisations au Tchad.",
  fh=["Produit", "Entreprise", "Contact"], fl=["Comment ça marche", "Démo", "Le pilote gratuit", "Données et API", "Traducteur ngambay", "Se connecter", "À propos", "Nous soutenir", "Questions fréquentes"],
  city="N'Djaména, Tchad", legal="© 2026 SahelVoice, un service de Quantum Qube Technologies, N'Djaména, Tchad. RCCM TD-NDJ-01-2024-A10-01446.", ll=["Confidentialité", "Conditions partenaires"],
  title="SahelVoice | Enquêtes vocales sur WhatsApp au Tchad",
  desc="Vos questions arrivent sur WhatsApp. Les gens répondent par bouton, par écrit ou à voix haute. Pilote gratuit pour 4 organisations au Tchad.",
  h1=["Vos questions sur WhatsApp.", "Leurs réponses à voix haute."],
  lede="SahelVoice mène vos enquêtes au Tchad, même auprès des personnes qui n'écrivent pas. Écrivez une question sur la feuille : vous verrez ce que vos participants reçoivent.",
  cta="Demander un pilote gratuit", demo="Essayer la démo complète",
  sheet="Votre questionnaire", q1="Question 1", kind="Réponse attendue", kinds=["Oui ou non", "Note de 1 à 5", "Choix", "Libre, écrite ou vocale"], optl="Choix proposés, séparés par des virgules", opt0="Vivres, Argent, Kit",
  tpl="Ou partez d'un modèle prêt", tplaria="Modèles",
  wa="Aperçu sur WhatsApp", hear="Écouter la question lue", got=["Participant", "Réponse", "Reçue par", "Statut"], keep="Demander cette enquête",
  sim="Simulation dans votre navigateur : rien n'est envoyé. Le participant et la réponse vocale sont des exemples.",
  js=dict(waiting="en attente", dash="–", cue="Touchez une réponse", again="Recommencer", yn=["Oui", "Non"], speak="Répondre par un vocal (exemple)", sample="Il manquait le savon dans le kit", voiceSr="Message vocal", byVoice="message vocal", byButton="bouton", check="à vérifier par votre équipe", saved="enregistrée", empty="Écrivez votre question sur la feuille", own="Votre propre question."),
  models=[("Distribution", "Avez-vous reçu l'assistance prévue pour votre ménage ?", "yes_no", "", "suivi_distribution", "Suivi post-distribution : 9 questions, environ 4 minutes."),
          ("Santé", "Au cours du dernier mois, quelqu'un de votre ménage a-t-il été malade ?", "yes_no", "", "sante_communautaire", "Santé communautaire : 7 questions, environ 3 minutes."),
          ("Formation", "Sur une échelle de 1 à 5, quelle note donnez-vous à la formation ?", "rating", "", "satisfaction_formation", "Satisfaction après une formation : 6 questions, environ 2 minutes."),
          ("Eau", "D'où vient l'eau que votre ménage boit ?", "choice", "Forage ou pompe, Borne fontaine, Puits, Rivière ou mare", "acces_eau", "Accès à l'eau : 7 questions, environ 3 minutes."),
          ("Plaintes", "Votre message concerne :", "choice", "Une plainte, Une suggestion, Une question, Un remerciement", "retour_communaute", "Retours et plaintes : 5 questions, environ 2 minutes.")],
  creds=["Entreprise vérifiée par Meta", "API officielle de WhatsApp", "Compatible KoBoToolbox et ODK", "SahelVoice fait partie du programme AWS Activate"],
  bar=["SahelVoice est sur WhatsApp. Pilote gratuit ouvert à&nbsp;4&nbsp;organisations.", "Entreprise <b>vérifiée par Meta</b>", "SahelVoice fait partie du programme <b>AWS&nbsp;Activate</b>."],
  flowid="fonctionnement", flowh="Nous préparons, ils répondent, vous vérifiez.", flowp="Votre équipe garde son questionnaire. Les participants gardent WhatsApp.",
  docs=["Papier", "Word", "KoBo"], poster=["Donnez votre avis", "Scannez, puis répondez par écrit ou par vocal"],
  table=[["Participant", "Réponse"], ["a41c", "Oui"], ["7c1e", "Il manquait le savon"], ["b09a", "Non"]],
  flow=[("Donnez-nous votre questionnaire", "Papier, Word, KoBo ou ODK. Nous l'adaptons à WhatsApp et vous le testez sur votre téléphone."),
        ("Les participants répondent", "Ils reçoivent une invitation, ou scannent le QR code d'une affiche. Vous n'avez donc pas besoin d'une liste de numéros."),
        ("Vous récupérez les données", "Les vocaux en français sont transcrits. Votre équipe les réécoute, corrige, puis exporte vers Excel ou Power BI.")],
  dashh="Votre équipe voit les réponses arriver.", dashp="Un graphique par question, l'audio à réécouter, et une file pour tout ce que la machine n'est pas sûre d'avoir compris.", dashcap="Copie animée du tableau de bord, avec des données de démonstration.", dasha="Tableau de bord SahelVoice : les réponses arrivent et sont vérifiées",
  team=[("Un humain vérifie", "Un nombre dicté est relu à la personne. Le reste passe par vos enquêteurs."), ("Chacun son accès", "Administrateurs et enquêteurs ont des rôles séparés. Une organisation ne voit que ses enquêtes."), ("La précision est mesurée", "Nous ne publions pas de taux avant de l'avoir mesuré sur de vraies réponses. Votre tableau de bord le calcule.")],
  fith="Quand choisir SahelVoice, et quand s'en passer.", yes="SahelVoice convient pour", no="Gardez un enquêteur sur place si",
  fit=[("Le suivi après une distribution", "Savoir vite ce qui a été reçu et ce qui manquait."), ("Les plaintes et les retours", "Un canal ouvert en continu, en vocal si la personne préfère."), ("L'évaluation d'une formation", "Le jour même, puis trois mois après."), ("Le suivi à distance", "Reposer les mêmes questions sans refaire le déplacement.")],
  unfit=[("Vos participants n'ont ni WhatsApp ni réseau", "Les deux méthodes peuvent se compléter."), ("Il faut des photos ou des points GPS", "KoBo et ODK font cela très bien."), ("Ils ne parlent que ngambay ou arabe tchadien", "Nous y travaillons : seul le français est transcrit aujourd'hui.")],
  ctrlh="La personne qui répond garde le contrôle.",
  ctrl=[("Son accord d'abord", "Il est demandé avant la première question. Sans accord, l'enquête ne commence pas."), ("STOP arrête tout", "Les messages cessent, pour toutes les organisations. Rien ne reprend tant que la personne ne l'écrit pas elle-même."), ("Son numéro est caché", "Un code le remplace dans les exports et dans l'API."), ("Sa voix est effacée", "Les vocaux sont supprimés après le délai choisi. Les réutiliser pour la recherche demande un second accord.")],
  pilotid="pilote-gratuit", pilh="Un pilote gratuit, en quatre semaines.", pilp="Nous l'ouvrons à 4 organisations au Tchad : ONG, institutions, associations ou entreprises.",
  weeks=[("Semaine 1", "Préparer", "Questionnaire, texte de consentement, essai sur vos téléphones."), ("Semaine 2", "Lancer", "Invitations ou affiches, prise en main avec vos enquêteurs."), ("Semaine 3", "Écouter", "Les réponses arrivent, votre équipe vérifie les vocaux."), ("Semaine 4", "Faire le bilan", "Données, taux de réponse, précision mesurée, recommandations.")],
  deal=[("Vous apportez", "Un questionnaire, même sur papier, une personne à joindre et un ou deux enquêteurs."), ("Vous payez", "Rien à SahelVoice. Seules les invitations à une liste sont facturées par Meta, et nous vous donnons le montant avant. Avec un QR code, il n'y en a pas."), ("Ensuite", "Vous arrêtez, ou vous continuez avec une formule sur devis, selon votre volume.")],
  makerq="« J'ai créé SahelVoice pour que les organisations au Tchad entendent aussi les personnes qui ne remplissent pas de formulaire. »", makerp="Sakayo Toadoum Sari, fondateur. Né au Tchad, chercheur en traitement automatique des langues, coauteur du premier corpus de traduction ngambay–français.", makera="Lire son parcours et nos travaux",
  faqh="Questions fréquentes.",
  faq=[("Les participants doivent-ils installer une application ?", "Non. Tout se passe dans WhatsApp. La personne écrit un mot-clé, scanne un QR code ou répond à une invitation, et l'enquête commence."),
       ("Faut-il savoir écrire pour répondre ?", "Non. Chacun peut écouter les questions, toucher un bouton ou envoyer un message vocal. Vos enquêteurs vérifient ensuite les vocaux."),
       ("Et si les participants n'ont pas internet ?", "SahelVoice a besoin de WhatsApp et d'un peu de réseau. Pour les autres personnes, un enquêteur sur place reste la meilleure solution."),
       ("Pouvons-nous utiliser notre questionnaire KoBo ou ODK ?", "Oui, le fichier XLSForm s'importe tel quel. Ce que WhatsApp ne peut pas faire, comme une photo ou un point GPS, est signalé avant l'envoi."),
       ("Que deviennent les données ?", "Elles restent les vôtres. Les numéros sont masqués, les vocaux supprimés après le délai choisi, et chaque organisation ne voit que ses enquêtes."),
       ("Quand pouvons-nous commencer ?", 'Dès maintenant. Écrivez-nous depuis la <a href="/pilote/">page du pilote</a> ou à <a href="mailto:contact@sahelvoice.app">contact@sahelvoice.app</a>.')],
  endh="Quelle question voulez-vous poser ?", endp="Envoyez-la-nous, même sur une photo de votre formulaire papier. Nous vous montrons le résultat sur votre téléphone.", way=['Par email : <a href="mailto:contact@sahelvoice.app">contact@sahelvoice.app</a>', 'Par WhatsApp : <a href="https://wa.me/23566049094">+235 66 04 90 94</a>'],
  abt="À propos | SahelVoice", abd="Qui construit SahelVoice, dans quelles langues, et comment soutenir le projet.", abh="SahelVoice est né d'un constat simple : au Tchad, beaucoup de gens parlent le français sans l'écrire.",
  abp=['SahelVoice est un produit de <strong>Quantum Qube Technologies</strong>, une entreprise enregistrée à N\'Djaména en 2024.', "Son fondateur, Sakayo Toadoum Sari, est né au Tchad. Il parle le mbay, sa langue maternelle, et le ngambay, la langue sur laquelle il fait de la recherche depuis 2021. Il est passé par AIMS Cameroun, l'AMMI à AIMS Sénégal et l'EPFL, et prépare un doctorat en intelligence artificielle, sur le traitement automatique des langues."],
  role="Fondateur", langid="langues", langh="Le français aujourd'hui. Les langues du Tchad ensuite.", langp="Les grands modèles vocaux comprennent mal les langues du Tchad, faute de données. Nous construisons ces données avec les communautés, avec l'accord explicite de chaque personne.", trbtn="Essayer le traducteur français vers ngambay",
  supid="soutenir", suph="Ce qui nous aiderait.", supp="La plateforme marche. Voici ce que nous cherchons pour la mettre entre les mains des organisations du Tchad.",
  newid="nouveautes", newh="Ce qui a changé récemment.", news=[("9 décembre 2026", "SahelVoice est en service sur WhatsApp", "Le numéro de production répond, avec une entreprise vérifiée par Meta."), ("27 novembre 2026", "Plusieurs vocaux pour une même réponse", "Une personne peut répondre en deux ou trois messages : ils forment une seule réponse."), ("26 novembre 2026", "Cinq questionnaires prêts et une API", "Distribution, santé, formation, eau, plaintes. Et des clés pour Excel et Power BI.")],
  apt="Données et API | SahelVoice", apd="Récupérez vos résultats dans Excel, Power BI ou vos scripts, sans numéro de téléphone.", aph="Vos résultats dans Excel, Power BI ou vos scripts.", app="Chaque organisation crée ses clés depuis son tableau de bord.",
  apl=[("Lecture seule", "Une clé lit vos enquêtes, sans rien envoyer ni modifier."), ("Aucun numéro de téléphone", "Chaque personne a un code."), ("Une clé par outil", "Elle se remplace sans coupure et se révoque en un clic.")],
  copy="N'Djaména"),
"en": dict(
  home="/en/", how="/en/#how", pilot="/en/pilot/", about="/en/about/", api="/en/api/", tr="/en/translation/", terms="/en/terms/", priv="/en/privacy/",
  nav=["How it works", "Demo", "The pilot", "About", "Log in", "Request a pilot"], navl="Main navigation", lang="Language", skip="Skip to content",
  foot="WhatsApp surveys, answered in writing or out loud, for organisations in Chad.",
  fh=["Product", "Company", "Contact"], fl=["How it works", "Demo", "The free pilot", "Data and API", "Ngambay translator", "Log in", "About", "Support us", "FAQ"],
  city="N'Djamena, Chad", legal="© 2026 SahelVoice, a service of Quantum Qube Technologies, N'Djamena, Chad. RCCM TD-NDJ-01-2024-A10-01446.", ll=["Privacy", "Partner terms"],
  title="SahelVoice | Voice surveys on WhatsApp in Chad",
  desc="Your questions arrive on WhatsApp. People answer with a button, in writing or out loud. Free pilot for 4 organisations in Chad.",
  h1=["Your questions on WhatsApp.", "Their answers out loud."],
  lede="SahelVoice runs your surveys in Chad, including with people who do not write. Write a question on the sheet and see what your respondents receive.",
  cta="Request a free pilot", demo="Try the full demo",
  sheet="Your questionnaire", q1="Question 1", kind="Expected answer", kinds=["Yes or no", "Rating, 1 to 5", "Choice", "Open, typed or spoken"], optl="Choices, separated by commas", opt0="Food, Cash, Kit",
  tpl="Or start from a ready template", tplaria="Templates",
  wa="WhatsApp preview", hear="Hear the question (in French)", got=["Respondent", "Answer", "Received by", "Status"], keep="Request this survey",
  sim="Simulated in your browser: nothing is sent. The respondent and the voice answer are examples. Real surveys run in French today.",
  js=dict(waiting="waiting", dash="–", cue="Tap an answer", again="Start again", yn=["Yes", "No"], speak="Answer with a voice note (example)", sample="The soap was missing from the kit", voiceSr="Voice note", byVoice="voice note", byButton="button", check="for your team to check", saved="saved", empty="Write your question on the sheet", own="Your own question."),
  models=[("Distribution", "Did you receive the assistance planned for your household?", "yes_no", "", "suivi_distribution", "Post-distribution monitoring: 9 questions, about 4 minutes."),
          ("Health", "In the last month, has anyone in your household been ill?", "yes_no", "", "sante_communautaire", "Community health: 7 questions, about 3 minutes."),
          ("Training", "On a scale of 1 to 5, how do you rate the training?", "rating", "", "satisfaction_formation", "Training feedback: 6 questions, about 2 minutes."),
          ("Water", "Where does your household's drinking water come from?", "choice", "Borehole or pump, Standpipe, Well, River or pond", "acces_eau", "Access to water: 7 questions, about 3 minutes."),
          ("Complaints", "Your message is about:", "choice", "A complaint, A suggestion, A question, A thank-you", "retour_communaute", "Feedback and complaints: 5 questions, about 2 minutes.")],
  creds=["Business verified by Meta", "Official WhatsApp API", "Works with KoBoToolbox and ODK", "SahelVoice is part of the AWS Activate programme"],
  bar=["SahelVoice is on WhatsApp. Free pilot open to 4&nbsp;organisations.", "Business <b>verified by Meta</b>", "SahelVoice is part of the <b>AWS&nbsp;Activate</b> programme."],
  flowid="how", flowh="We prepare, they answer, you check.", flowp="Your team keeps its questionnaire. Respondents keep WhatsApp.",
  docs=["Paper", "Word", "KoBo"], poster=["Tell us what you think", "Scan, then answer in writing or by voice"],
  table=[["Respondent", "Answer"], ["a41c", "Yes"], ["7c1e", "The soap was missing"], ["b09a", "No"]],
  flow=[("Give us your questionnaire", "Paper, Word, KoBo or ODK. We adapt it to WhatsApp and you test it on your phone."),
        ("People answer", "They receive an invitation, or scan the QR code on a poster. So you do not need a list of numbers."),
        ("You collect the data", "Voice notes in French are transcribed. Your team listens, corrects, then exports to Excel or Power BI.")],
  dashh="Your team watches the answers arrive.", dashp="One chart per question, the audio to listen to again, and a queue for whatever the machine is not sure it understood.", dashcap="Animated copy of the dashboard, with demonstration data. The dashboard is in French.", dasha="SahelVoice dashboard: answers arrive and are checked",
  team=[("A person checks", "A spoken number is read back to the respondent. Your enumerators review the rest."), ("Separate access", "Administrators and enumerators have their own roles. An organisation sees only its own surveys."), ("Accuracy is measured", "We publish no rate before measuring it on real answers. Your dashboard calculates it.")],
  fith="When to choose SahelVoice, and when not to.", yes="SahelVoice works well for", no="Keep an enumerator on site if",
  fit=[("Post-distribution monitoring", "Find out quickly what was received and what was missing."), ("Complaints and feedback", "A channel that stays open, by voice if people prefer."), ("Training evaluation", "On the day, then three months later."), ("Remote follow-up", "Ask the same questions again without another trip.")],
  unfit=[("Respondents have no WhatsApp or network", "The two methods can work side by side."), ("You need photos or GPS points", "KoBo and ODK do that very well."), ("They speak only Ngambay or Chadian Arabic", "We are working on it: only French is transcribed today.")],
  ctrlh="The person answering stays in control.",
  ctrl=[("Consent comes first", "We ask before the first question. Without consent, the survey does not start."), ("STOP ends everything", "Messages end, from every organisation. Nothing resumes unless the person writes to ask for it."), ("Their number is hidden", "A code replaces it in exports and in the API."), ("Their voice is deleted", "Voice notes are removed after the period you choose. Reusing them for research needs a second consent.")],
  pilotid="free-pilot", pilh="A free pilot, in four weeks.", pilp="Open to 4 organisations in Chad: NGOs, public institutions, associations or companies.",
  weeks=[("Week 1", "Prepare", "Questionnaire, consent text, a test on your phones."), ("Week 2", "Launch", "Invitations or posters, and a walkthrough with your enumerators."), ("Week 3", "Listen", "Answers arrive and your team checks the voice notes."), ("Week 4", "Review", "Data, response rate, measured accuracy, recommendations.")],
  deal=[("You bring", "A questionnaire, even on paper, one contact person and one or two enumerators."), ("You pay", "Nothing to SahelVoice. Only invitations to a contact list are billed by Meta, and we tell you the amount first. With a QR code there are none."), ("Afterwards", "You stop, or continue with a plan quoted on your volume.")],
  makerq="“I started SahelVoice so that organisations in Chad also hear the people who do not fill in forms.”", makerp="Sakayo Toadoum Sari, founder. Born in Chad, researcher in natural language processing, co-author of the first Ngambay–French translation corpus.", makera="Read about him and our work",
  faqh="Frequently asked questions.",
  faq=[("Do respondents need to install an app?", "No. Everything happens in WhatsApp. They send a keyword, scan a QR code or reply to an invitation, and the survey starts."),
       ("Do people need to be able to write?", "No. Anyone can listen to the questions, tap a button or send a voice note. Your enumerators then check the voice notes."),
       ("What if respondents have no internet?", "SahelVoice needs WhatsApp and some network. For everyone else, an enumerator on site is still the best option."),
       ("Can we use our KoBo or ODK questionnaire?", "Yes, the XLSForm file imports as it is. Anything WhatsApp cannot do, such as a photo or a GPS point, is flagged before you send."),
       ("What happens to the data?", "It stays yours. Numbers are hidden, voice notes are deleted after the period you choose, and each organisation sees only its own surveys."),
       ("When can we start?", 'Now. Write to us from the <a href="/en/pilot/">pilot page</a> or at <a href="mailto:contact@sahelvoice.app">contact@sahelvoice.app</a>.')],
  endh="What would you like to ask?", endp="Send it to us, even as a photo of your paper form. We will show you the result on your phone.", way=['Email: <a href="mailto:contact@sahelvoice.app">contact@sahelvoice.app</a>', 'WhatsApp: <a href="https://wa.me/23566049094">+235 66 04 90 94</a>'],
  abt="About | SahelVoice", abd="Who builds SahelVoice, in which languages, and how to support the project.", abh="SahelVoice comes from a simple fact: in Chad, many people speak French without writing it.",
  abp=['SahelVoice is a product of <strong>Quantum Qube Technologies</strong>, a company registered in N\'Djamena in 2024.', "Its founder, Sakayo Toadoum Sari, was born in Chad. He speaks Mbay, his mother tongue, and Ngambay, the language he has researched since 2021. He studied at AIMS Cameroon, AMMI at AIMS Senegal and EPFL, and is doing a PhD in artificial intelligence, on natural language processing."],
  role="Founder", langid="languages", langh="French today. The languages of Chad next.", langp="Large speech models understand the languages of Chad poorly, for lack of data. We are building that data with communities, with each person's explicit consent.", trbtn="Try the French to Ngambay translator",
  supid="support", suph="What would help us.", supp="The platform works. This is what we are looking for to put it in the hands of organisations across Chad.",
  newid="updates", newh="What changed recently.", news=[("9 December 2026", "SahelVoice is live on WhatsApp", "The production number answers, with a business verified by Meta."), ("27 November 2026", "Several voice notes, one answer", "People can answer in two or three messages: they form a single answer."), ("26 November 2026", "Five ready questionnaires and an API", "Distribution, health, training, water, complaints. And keys for Excel and Power BI.")],
  apt="Data and API | SahelVoice", apd="Get your results in Excel, Power BI or your scripts, with no phone numbers.", aph="Your results in Excel, Power BI or your scripts.", app="Each organisation creates its keys from its dashboard.",
  apl=[("Read-only", "A key reads your surveys. It cannot send or change anything."), ("No phone numbers", "Each person has a code."), ("One key per tool", "Replace it without downtime, revoke it in one click.")],
  copy="N'Djamena"),
}

def nb(x):
    """French typography: no line break before ? ! : ; » or after «."""
    if isinstance(x, str): return re.sub(r"« ", "«\u00a0", re.sub(r" ([?!:;»])", "\u00a0\\1", x))
    if isinstance(x, dict): return {k: nb(v) for k, v in x.items()}
    return type(x)(nb(v) for v in x) if isinstance(x, (list, tuple)) else x
T["fr"] = nb(T["fr"])

def header(l, path):
    t = T[l]; fr = path if l == "fr" else next(a for a, b in PAIRS.items() if b == path); en = PAIRS[fr]
    sw = (f'<span aria-current="true">FR</span><a href="{en}" hreflang="en" lang="en">EN</a>' if l == "fr" else f'<a href="{fr}" hreflang="fr" lang="fr">FR</a><span aria-current="true">EN</span>')
    n = t["nav"]; cur = lambda p: ' aria-current="page"' if p == path else ""
    return f'''<div class="note-bar"><div class="wrap">
  <span class="nb-pilot"><span class="dot" aria-hidden="true"></span>{t["bar"][0]}</span>
  <span>{t["bar"][1]}</span>
  <span>{t["bar"][2]}</span>
</div></div>
<header class="top">
  <div class="wrap">
    <nav aria-label="{t["navl"]}">
      <a class="brand" href="{t["home"]}">{LOGO}SahelVoice</a>
      <div class="links">
        <a href="{t["how"]}">{n[0]}</a>
        <a href="/demo/">{n[1]}</a>
        <a href="{t["pilot"]}"{cur(t["pilot"])}>{n[2]}</a>
        <a href="{t["about"]}"{cur(t["about"])}>{n[3]}</a>
        <span class="lsw" role="group" aria-label="{t["lang"]}">{sw}</span>
        <a href="{APP}/login">{n[4]}</a>
        <a class="btn" href="{t["pilot"]}#demande">{n[5]}</a>
      </div>
    </nav>
  </div>
</header>'''

def footer(l):
    t = T[l]; f = t["fl"]; h = t["home"]; li = lambda u, x: f'<li><a href="{u}">{x}</a></li>'
    return f'''<footer>
  <div class="wrap">
    <div class="foot">
      <div><a class="brand" href="{h}">{LOGO}SahelVoice</a><p>{t["foot"]}</p></div>
      <div><h3>{t["fh"][0]}</h3><ul>{li(t["how"], f[0])}{li("/demo/", f[1])}{li(t["pilot"], f[2])}{li(t["api"], f[3])}{li(t["tr"], f[4])}{li(APP + "/login", f[5])}</ul></div>
      <div><h3>{t["fh"][1]}</h3><ul>{li(t["about"], f[6])}{li(t["about"] + "#" + t["supid"], f[7])}{li(h + "#faq", f[8])}</ul></div>
      <div><h3>{t["fh"][2]}</h3><ul>{li("mailto:contact@sahelvoice.app", "contact@sahelvoice.app")}{li("https://wa.me/23566049094", "+235 66 04 90 94")}<li>{t["city"]}</li></ul></div>
    </div>
    <div class="legal"><span>{t["legal"]}</span><span><a href="{t["priv"]}">{t["ll"][0]}</a> &nbsp; <a href="{t["terms"]}">{t["ll"][1]}</a></span></div>
  </div>
  {part("giant", l)}
</footer>'''

CSS = f'<link rel="stylesheet" href="/assets/fonts.css?v=202611161200">\n<link rel="stylesheet" href="/assets/sv.css?v={V}">\n<link rel="stylesheet" href="/assets/home.css?v={V}">'
JS = f'<script src="/assets/home.js?v={V}"></script>\n<script src="/assets/sv.js?v={V}"></script>\n<script src="/assets/menu.js?v={V}"></script>'

def page(l, path, title, desc, body):
    t = T[l]; fr = path if l == "fr" else next(a for a, b in PAIRS.items() if b == path); e = lambda x: html.escape(x, quote=True)
    out = f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/og.png">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}{path}">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="alternate" hreflang="fr" href="{SITE}{fr}">
<link rel="alternate" hreflang="en" href="{SITE}{PAIRS[fr]}">
<link rel="alternate" hreflang="x-default" href="{SITE}{fr}">
{CSS}
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
{header(l, path)}
<main id="main">
{body}
</main>
{footer(l)}
{JS}
</body>
</html>
'''
    p = R/path.strip("/")/"index.html"; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(out, encoding="utf-8")

def end(t):
    return f'''<section class="end"><div class="wrap"><h2>{t["endh"]}</h2><p>{t["endp"]}</p>
<div class="btns"><a class="btn mint" href="{t["pilot"]}#demande">{t["cta"]}</a><a class="btn line" href="/demo/">{t["demo"]}</a></div>
<p class="way">{"<br>".join(t["way"])}</p></div></section>'''

def home(l):
    t = T[l]; kinds = list(zip(["yes_no", "rating", "choice", "text"], t["kinds"]))
    data = dict(l=t["js"], models=[dict(q=m[1], t=m[2], o=m[3], audio=f"{APP}/echantillons/{m[4]}.mp3", meta=m[5]) for m in t["models"]])
    two = lambda xs, tag="h3": "".join(f"<div><{tag}>{a}</{tag}><p>{b}</p></div>" for a, b in xs)
    li = lambda xs: "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in xs)
    pics = ['<div class="pic" aria-hidden="true"><div class="docs">' + "".join(f"<div>{d}</div>" for d in t["docs"]) + "</div></div>",
            f'<div class="pic" aria-hidden="true"><div class="affiche">{t["poster"][0]}{QR}<small>{t["poster"][1]}</small></div></div>',
            '<div class="pic" aria-hidden="true"><table class="tbl"><tr>' + "".join(f"<th>{c}</th>" for c in t["table"][0]) + "</tr>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in t["table"][1:]) + "</table></div>"]
    g = t["got"]
    return f'''<section class="bhero"><div class="wrap">
  <h1>{t["h1"][0]}<span>{t["h1"][1]}</span></h1>
  <p class="lede">{t["lede"]}</p>
  <div class="btns"><a class="btn mint" href="{t["pilot"]}#demande">{t["cta"]}</a><a class="btn line" href="/demo/">{t["demo"]}</a></div>
  <div class="bench">
    <form class="sheet" onsubmit="return false">
      <h2>{t["sheet"]}</h2>
      <label class="q" for="cq">{t["q1"]}</label>
      <textarea id="cq" maxlength="140" rows="2">{t["models"][0][1]}</textarea>
      <fieldset><legend>{t["kind"]}</legend><div class="boxes">{"".join(f'<label><input type="radio" name="ct" id="ct-{k}" value="{k}"{" checked" if k == "yes_no" else ""}>{x}</label>' for k, x in kinds)}</div></fieldset>
      <div class="optline" id="optline" hidden><label class="q" for="copt" style="margin-top:8px">{t["optl"]}</label><input type="text" id="copt" value="{t["opt0"]}" maxlength="120"></div>
      <div class="tpls"><p>{t["tpl"]}</p><div role="group" aria-label="{t["tplaria"]}">{"".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}">{m[0]}</button>' for i, m in enumerate(t["models"]))}</div><p class="meta" id="cmeta">{t["models"][0][5]}</p></div>
    </form>
    <div class="handset"><div class="screen">
      <header><img src="/assets/icon.svg" width="40" height="40" alt=""><div><b>SahelVoice</b><small>{t["wa"]}</small></div></header>
      <div class="thread" id="thread">
        <div class="ask"><div class="say"><span id="cq-out">{t["models"][0][1]}</span><br><button type="button" class="hear" id="hear"><svg width="11" height="13" viewBox="0 0 16 18" aria-hidden="true"><path d="M2 1.5v15l13-7.5z" fill="currentColor"/></svg>{t["hear"]}</button></div><div class="opts" id="copts">{"".join(f'<button type="button">{x}</button>' for x in t["js"]["yn"])}</div></div>
        <div class="cue" id="cue">{t["js"]["cue"]}</div>
      </div>
    </div></div>
  </div>
  <div class="got" aria-live="polite"><dl><div><dt>{g[0]}</dt><dd>a41c</dd></div><div><dt>{g[1]}</dt><dd id="g-a" class="wait">{t["js"]["waiting"]}</dd></div><div><dt>{g[2]}</dt><dd id="g-b" class="wait">–</dd></div><div><dt>{g[3]}</dt><dd id="g-s" class="wait">–</dd></div></dl><a class="btn mint small" href="{t["pilot"]}#demande">{t["keep"]}</a></div>
  <p class="sim">{t["sim"]}</p>
  <script type="application/json" id="bench-data">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>
</div></section>
<div class="creds"><div class="wrap"><ul>{"".join(f"<li>{c}</li>" for c in t["creds"])}</ul></div></div>
<section class="s" id="{t["flowid"]}"><div class="wrap"><div class="hd"><h2>{t["flowh"]}</h2><p>{t["flowp"]}</p></div>
<ol class="flow">{"".join(f"<li>{p}<h3>{a}</h3><p>{b}</p></li>" for p, (a, b) in zip(pics, t["flow"]))}</ol></div></section>
<section class="s mist"><div class="wrap"><div class="hd"><h2>{t["dashh"]}</h2><p>{t["dashp"]}</p></div>
<div class="shot dash-shot">{re.sub(r'aria-label="[^"]*"', f'aria-label="{t["dasha"]}"', part("dash", l), count=1)}</div><p class="shot-cap">{t["dashcap"]}</p>
<div class="team">{two(t["team"])}</div></div></section>
<section class="s"><div class="wrap"><div class="hd"><h2>{t["fith"]}</h2></div><div class="fit"><div><h3>{t["yes"]}</h3><ul class="plain">{li(t["fit"])}</ul></div><div class="no"><h3>{t["no"]}</h3><ul class="plain">{li(t["unfit"])}</ul></div></div></div></section>
<section class="s mist" id="{t["pilotid"]}"><div class="wrap"><div class="hd"><h2>{t["pilh"]}</h2><p>{t["pilp"]}</p></div>
<ol class="wk4">{"".join(f"<li><small>{a}</small><h3>{b}</h3><p>{c}</p></li>" for a, b, c in t["weeks"])}</ol>
<div class="deal">{two(t["deal"])}<div class="btns"><a class="btn" href="{t["pilot"]}#demande">{t["cta"]}</a></div></div></div></section>
<section class="s"><div class="wrap"><div class="hd"><h2>{t["ctrlh"]}</h2></div><div class="ctrl">{two(t["ctrl"])}</div></div></section>
<section class="s mist"><div class="wrap maker"><img src="/fondateur-640.jpg" width="200" height="200" alt="Sakayo Toadoum Sari" loading="lazy"><div><blockquote>{t["makerq"]}</blockquote><p>{t["makerp"]}</p><p><a href="{t["about"]}">{t["makera"]}</a></p></div></div></section>
<section class="s" id="faq"><div class="wrap"><div class="hd"><h2>{t["faqh"]}</h2></div><div class="faq">{"".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in t["faq"])}</div></div></section>
{end(t)}'''

def about(l):
    t = T[l]
    return f'''<section class="page-head"><div class="wrap"><h1 style="max-width:17em">{t["abh"]}</h1></div></section>
<section class="s" style="padding-top:16px"><div class="wrap about"><div><img src="/fondateur-640.jpg" width="240" height="240" alt="Sakayo Toadoum Sari"><p class="who-name">Sakayo Toadoum Sari</p><p class="who-role">{t["role"]}</p><p class="socials"><a href="https://www.linkedin.com/in/toadoum">LinkedIn</a><a href="https://scholar.google.com/citations?user=uKClSfsAAAAJ">Google Scholar</a><a href="https://github.com/Toadoum">GitHub</a><a href="https://huggingface.co/Toadoum">Hugging Face</a></p></div>
<div class="prose">{"".join(f"<p>{p}</p>" for p in t["abp"])}{part("paper", l)}</div></div></section>
<section class="s mist" id="{t["langid"]}"><div class="wrap"><div class="hd"><h2>{t["langh"]}</h2><p>{t["langp"]}</p></div>{part("langs", l)}<div class="after"><a class="btn quiet" href="{t["tr"]}">{t["trbtn"]}</a></div></div></section>
<section class="s" id="{t["supid"]}"><div class="wrap"><div class="hd"><h2>{t["suph"]}</h2><p>{t["supp"]}</p></div>{part("needs", l)}</div></section>
<section class="s mist" id="{t["newid"]}"><div class="wrap"><div class="hd"><h2>{t["newh"]}</h2></div><div class="ups">{"".join(f'<div class="up"><time>{a}</time><div><h3>{b}</h3><p>{c}</p></div></div>' for a, b, c in t["news"])}</div></div></section>
{end(t)}'''

def api(l):
    t = T[l]
    return f'''<section class="page-head"><div class="wrap"><h1 style="max-width:16em">{t["aph"]}</h1><p>{t["app"]}</p></div></section>
<section class="s" style="padding-top:16px"><div class="wrap api"><div><ul class="plain">{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in t["apl"])}</ul></div>{part("api", l)}</div></section>
{end(t)}'''

# ---------------------------------------------------------------- pilot form: 4 answers are enough
def pilot(l):
    f = R/T[l]["pilot"].strip("/")/"index.html"; s = f.read_text(encoding="utf-8")
    if "pform-top" in s: return
    form = re.search(r'<form class="pform".*?</form>', s, re.S).group(0)
    get = lambda n: re.search(r'<div class="f"><label for="%s">.*?</div>' % n, form, re.S).group(0)
    fs = re.search(r"<fieldset>.*?</fieldset>", form, re.S).group(0); cons = re.search(r'<label class="consent">.*?</label>', form, re.S).group(0); tail = form[form.index('<div class="send">'):]
    opt = lambda x: x.replace(" required", "")
    fr = l == "fr"; first = re.match(r"<form[^>]*>", form).group(0)
    q = ('<div class="f"><label for="topic">Que voulez-vous demander aux gens ?</label><textarea id="topic" name="topic" required placeholder="Une question ou un sujet suffit. Exemple : les ménages ont-ils reçu tout le kit ?"></textarea></div>' if fr else
         '<div class="f"><label for="topic">What would you like to ask people?</label><textarea id="topic" name="topic" required placeholder="One question or one topic is enough. Example: did households receive the full kit?"></textarea></div>')
    new = first + '<div class="grid2">' + get("org") + get("name") + get("phone") + get("email") + "</div>" + q + \
        f'<details class="more"><summary>{"Ajouter des détails (facultatif)" if fr else "Add details (optional)"}</summary><div class="grid2">' + opt(get("type") + get("size") + get("audience") + get("when") + get("form")) + "</div>" + fs + get("msg") + "</details>" + cons + tail
    sec = f'''<section id="demande" style="padding-top:0"><div class="wrap"><div class="pform-top"><h2>{"Dites-nous ce que vous voulez savoir." if fr else "Tell us what you want to find out."}</h2>
<p class="intro" style="margin-bottom:26px">{"Quatre réponses suffisent. Le message part depuis votre WhatsApp ou votre email, et vous pouvez le relire avant de l'envoyer." if fr else "Four answers are enough. The message goes out from your own WhatsApp or email, and you can read it before sending."}</p>{new}</div>
<div class="selfopen"><h3>{"Vous préférez commencer seul ?" if fr else "Prefer to start on your own?"}</h3><p>{f'Demandez directement un espace sur la plateforme. Nous l’ouvrons en général sous 24 h, puis un guide vous accompagne. <a href="{APP}/rejoindre">Créer votre espace</a>' if fr else f'Request a workspace on the platform. We usually open it within 24 hours, and a guide takes you from there. <a href="{APP}/rejoindre">Create your workspace</a>'}</p></div></div></section>'''
    i = s.index('<section id="demande"'); j = s.index("</section>", i) + len("</section>"); s = s[:i] + s[j:]
    k = s.index('<section id="deroule"') if '<section id="deroule"' in s else s.index("<section", s.index("</section>", s.index('class="page-head"')))
    s = s[:k] + sec + "\n\n  " + s[k:]
    f.write_text(s, encoding="utf-8")

def shared():
    for fr, en in PAIRS.items():
        for l, path in (("fr", fr), ("en", en)):
            f = R/path.strip("/")/"index.html"
            if path in (T[l]["home"], T[l]["about"], T[l]["api"]): continue
            s = f.read_text(encoding="utf-8")
            s = re.sub(r'<div class="note-bar">.*?</div></div>\s*', "", s, flags=re.S)
            s = re.sub(r'<header class="top">.*?</header>', lambda m: header(l, path), s, flags=re.S)
            s = re.sub(r"<footer>.*</footer>", lambda m: footer(l), s, flags=re.S)
            s = re.sub(r'<link rel="stylesheet" href="/assets/(?!fonts)[^"]*">\n?', "", s)
            s = s.replace('<link rel="stylesheet" href="/assets/fonts.css?v=202611161200">', CSS)
            s = re.sub(r"/assets/(sv|menu|pilot)\.js\?v=\d+", rf"/assets/\1.js?v={V}", s)
            f.write_text(s, encoding="utf-8")

for l in ("fr", "en"):
    t = T[l]; pilot(l)
    page(l, t["home"], t["title"], t["desc"], home(l)); page(l, t["about"], t["abt"], t["abd"], about(l)); page(l, t["api"], t["apt"], t["apd"], api(l))
shared(); print("built")
