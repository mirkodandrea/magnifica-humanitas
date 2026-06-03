#!/usr/bin/env python3
"""
Narration generator for Magnifica Humanitas — idempotent gap-filler.

Run when ElevenLabs credits are available:

    ELEVEN_KEY='sk_...' python3 gen_narration.py

It SKIPS any narr-<id>.mp3 that already exists and only generates the missing
ones, in English (audio/) and Italian (audio/it/). Each clip costs ~500 credits.

CURRENTLY MISSING (Italian): transhumanism, truth, work, freedom
(English is complete; Italian got 7/11 before the quota ran out.)

The API key is read from the ELEVEN_KEY env var and is never written to disk —
do not paste it into this file.
"""
import json, os, time, urllib.request, urllib.error

API_KEY  = os.environ.get("ELEVEN_KEY")
VOICE_ID = "JBFqnCBsd6RMkjVDRZzb"   # George
MODEL    = "eleven_multilingual_v2"

EN = {
 "construction": "The encyclical opens with a stark choice: to build the Tower of Babel — a project of pride, uniformity and self-sufficiency that ends in confusion — or to rebuild Jerusalem as Nehemiah did, piece by piece, through shared responsibility and prayer. The primary choice is not yes or no to technology, but between a power that claims to dominate the heavens and a people who work together in the presence of God.",
 "living-tradition": "Social Doctrine is not an inert handbook of norms but a living tradition, developing from Leo the Thirteenth's Rerum Novarum to the present. In every era, new things require this teaching to address fresh questions in the light of revealed truth. Artificial intelligence is not merely another theme to manage, but a development that challenges the categories of Social Doctrine from within. The truth is a gift to be shared, through honest and open discernment.",
 "human-dignity": "At the heart of Social Doctrine lies a single affirmation: every human person is created in the image of the Triune God. Dignity does not depend on ability, wealth or usefulness; it is a gift that precedes and transcends each of us. Every person possesses an infinite dignity, grounded in their very being, which prevails in and beyond every circumstance — always and without exception. To make worth something that must be earned is to reduce persons to a mere means.",
 "principles": "Five interlocking principles form the architecture of Social Doctrine, and become criteria for judging the digital revolution. The common good, greater than the sum of individual benefits. The universal destination of goods — including data, algorithms and platforms, given to the whole human family. Subsidiarity, so the powerful do not impose from above. Solidarity, a firm determination to seek the good of all. And social justice, attentive to the structures that produce inequality.",
 "ai-tool": "Today's AI systems are more cultivated than built; even their makers do not fully know how they work. They undergo no experience, possess no body, feel neither joy nor pain, and have no moral conscience. We cannot consider artificial intelligence to be morally neutral. When decisions about employment, credit or care are delegated to systems that know nothing of compassion or forgiveness, new forms of exclusion emerge beneath a veneer of neutrality. To disarm AI means freeing it from the mentality of armed competition.",
 "transhumanism": "Transhumanism dreams of enhancing, and finally surpassing, the human being through technology. But if humanity is treated as something to be perfected or overcome, it becomes easier to accept that some lives are less worthy. The encyclical answers with a deeper truth: humanity flourishes not despite its limitations, but often through them. We become fully human when we become more than human — not by escaping ourselves, but by letting God bring us beyond ourselves.",
 "truth": "Digital platforms and AI are reshaping public communication, and disinformation finds in them a powerful amplifier. Truth is not the property of those with power or influence. Once the idea of a universal truth, knowable by reason, is lost, conscience itself changes, and indifference to truth slowly descends into totalitarianism. We need an ecology of communication — transparent platforms, serious journalism, and an education that protects the young from the promise of the perfect machine.",
 "work": "Work is not simply an instrument; it expresses and enhances the dignity of our lives. Yet AI too often forces workers to adapt to the speed of machines, de-skilling them, subjecting them to surveillance, and relegating them to repetitive tasks. Unemployment is a grave evil, and we cannot rely solely on the invisible hand of the market. We must move beyond measuring development by GDP alone, and judge every economic choice by its impact on the dignity of work.",
 "freedom": "The digital attention economy is designed to capture our time and exploit our vulnerabilities, weakening our inner freedom. Nothing in the world of AI is immaterial or magical: every flawless answer rests on a long chain of natural resources, energy, and hidden human labour — millions, often young women, labelling data and moderating disturbing content for minimal wages. And a new colonialism appropriates data itself, turning personal lives into exploitable information. These are the new slaveries we must name and denounce.",
 "culture-power": "The digital revolution is changing the very nature of war. AI lowers the threshold for force, shields people from responsibility, and reduces the enemy to a statistic and the victim to collateral damage. No algorithm can make war morally acceptable. It is not permissible to entrust lethal or irreversible decisions to artificial systems; the use of force must remain under self-aware, responsible human control. Moral judgment cannot be reduced to calculation.",
 "civilization-love": "Against the culture of power stands the civilization of love — a social order where justice and charity are intertwined. It is no naive utopia, but a demanding project. Let us disarm words, and we will help to disarm the world. Build peace through justice, take the side of the victims, and revive dialogue. The encyclical closes with Mary's Magnificat: God scatters the proud and lifts up the humble, and the rejected stones become the cornerstone of a common home where righteousness and peace embrace.",
}

IT = {
 "construction": "L'enciclica si apre con una scelta netta: costruire la Torre di Babele — progetto di orgoglio, uniformità e autosufficienza che finisce nella confusione — o riedificare Gerusalemme come fece Neemia, pietra su pietra, nella responsabilità condivisa e nella preghiera. La scelta primaria non è un sì o un no alla tecnologia, ma tra un potere che pretende di dominare i cieli e un popolo che lavora insieme alla presenza di Dio.",
 "living-tradition": "La Dottrina sociale non è un manuale inerte di norme, ma una tradizione viva, che si sviluppa dalla Rerum Novarum di Leone XIII fino a oggi. In ogni epoca le cose nuove esigono che questo insegnamento affronti domande inedite alla luce della Verità rivelata. L'intelligenza artificiale non è solo un tema da gestire, ma uno sviluppo che sfida dall'interno le categorie della Dottrina sociale. La verità è un dono da condividere, attraverso un discernimento onesto e aperto.",
 "human-dignity": "Al cuore della Dottrina sociale c'è un'unica affermazione: ogni persona è creata a immagine del Dio Trino. La dignità non dipende dalle capacità, dalla ricchezza o dall'utilità; è un dono che precede e trascende ciascuno di noi. Ogni persona possiede una dignità infinita, radicata nel suo stesso essere, che prevale in ogni circostanza — sempre e senza eccezioni. Fare del valore qualcosa da meritare significa ridurre le persone a puro mezzo.",
 "principles": "Cinque principi interconnessi formano l'architettura della Dottrina sociale e diventano criteri per giudicare la rivoluzione digitale. Il bene comune, maggiore della somma dei vantaggi individuali. La destinazione universale dei beni — compresi dati, algoritmi e piattaforme, donati all'intera famiglia umana. La sussidiarietà, perché i potenti non impongano dall'alto. La solidarietà, ferma determinazione a cercare il bene di tutti. E la giustizia sociale, attenta alle strutture che producono disuguaglianza.",
 "ai-tool": "I sistemi di intelligenza artificiale di oggi sono più coltivati che costruiti; persino i loro creatori non sanno pienamente come funzionino. Non vivono esperienze, non hanno un corpo, non provano gioia né dolore, e non hanno coscienza morale. Non possiamo considerare l'intelligenza artificiale moralmente neutra. Quando decisioni su lavoro, credito o cura vengono delegate a sistemi che nulla sanno di compassione o perdono, emergono nuove forme di esclusione sotto una patina di neutralità. Disarmare l'IA significa liberarla dalla mentalità della competizione armata.",
 "transhumanism": "Il transumanesimo sogna di potenziare, e infine superare, l'essere umano attraverso la tecnologia. Ma se l'umanità è trattata come qualcosa da perfezionare o oltrepassare, diventa più facile accettare che alcune vite valgano meno. L'enciclica risponde con una verità più profonda: l'umanità fiorisce non nonostante i suoi limiti, ma spesso attraverso di essi. Diventiamo pienamente umani quando diventiamo più che umani — non fuggendo da noi stessi, ma lasciando che Dio ci porti oltre noi stessi.",
 "truth": "Le piattaforme digitali e l'intelligenza artificiale stanno ridisegnando la comunicazione pubblica, e la disinformazione vi trova un potente amplificatore. La verità non è proprietà di chi detiene potere o influenza. Perduta l'idea di una verità universale, conoscibile dalla ragione, cambia la coscienza stessa, e l'indifferenza alla verità scivola lentamente nel totalitarismo. Serve un'ecologia della comunicazione — piattaforme trasparenti, giornalismo serio, e un'educazione che protegga i giovani dalla promessa della macchina perfetta.",
 "work": "Il lavoro non è semplicemente uno strumento; esprime e accresce la dignità della nostra vita. Eppure l'IA troppo spesso costringe i lavoratori ad adattarsi alla velocità delle macchine, dequalificandoli, sottoponendoli a sorveglianza e relegandoli a mansioni ripetitive. La disoccupazione è un grave male, e non possiamo affidarci soltanto alla mano invisibile del mercato. Dobbiamo superare la misura dello sviluppo basata sul solo PIL, e giudicare ogni scelta economica dal suo impatto sulla dignità del lavoro.",
 "freedom": "L'economia digitale dell'attenzione è progettata per catturare il nostro tempo e sfruttare le nostre fragilità, indebolendo la libertà interiore. Nulla nel mondo dell'IA è immateriale o magico: ogni risposta impeccabile poggia su una lunga catena di risorse naturali, energia e lavoro umano nascosto — milioni di persone, spesso giovani donne, che etichettano dati e moderano contenuti disturbanti per salari minimi. E un nuovo colonialismo si appropria dei dati stessi, trasformando le vite personali in informazione sfruttabile. Sono le nuove schiavitù che dobbiamo denunciare.",
 "culture-power": "La rivoluzione digitale sta cambiando la natura stessa della guerra. L'IA abbassa la soglia del ricorso alla forza, scherma le persone dalla responsabilità e riduce il nemico a una statistica e la vittima a danno collaterale. Nessun algoritmo può rendere la guerra moralmente accettabile. Non è lecito affidare a sistemi artificiali decisioni letali o irreversibili; l'uso della forza deve restare sotto un controllo umano consapevole e responsabile. Il giudizio morale non può ridursi a calcolo.",
 "civilization-love": "Contro la cultura del potere si erge la civiltà dell'amore — un ordine sociale in cui giustizia e carità si intrecciano. Non è un'utopia ingenua, ma un progetto esigente. Disarmiamo le parole, e aiuteremo a disarmare il mondo. Costruire la pace attraverso la giustizia, schierarsi dalla parte delle vittime, far rivivere il dialogo. L'enciclica si chiude con il Magnificat di Maria: Dio disperde i superbi e innalza gli umili, e le pietre scartate diventano la pietra angolare di una casa comune dove giustizia e pace si abbracciano.",
}

def tts(text, out):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"
    body = json.dumps({
        "text": text, "model_id": MODEL,
        "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.0, "use_speaker_boost": True},
    }).encode()
    req = urllib.request.Request(url, data=body, method="POST", headers={
        "xi-api-key": API_KEY, "Content-Type": "application/json", "Accept": "audio/mpeg",
    })
    with urllib.request.urlopen(req) as r:
        data = r.read()
    with open(out, "wb") as f:
        f.write(data)
    print(f"  generated {out} ({len(data)//1024} KB)")

def run(table, outdir):
    os.makedirs(outdir, exist_ok=True)
    for nid, text in table.items():
        out = os.path.join(outdir, f"narr-{nid}.mp3")
        if os.path.exists(out) and os.path.getsize(out) > 0:
            print(f"  skip {out} (already exists)")
            continue
        for attempt in range(3):
            try:
                tts(text, out); break
            except urllib.error.HTTPError as e:
                msg = e.read()[:200].decode("utf-8", "ignore")
                print(f"  HTTP {e.code} on {nid}: {msg}")
                if "quota_exceeded" in msg:
                    print("  >> Out of credits. Re-run later to fill the rest."); return
                time.sleep(2)
            except Exception as e:
                print(f"  err {nid}: {e}"); time.sleep(2)
        time.sleep(0.4)

if __name__ == "__main__":
    if not API_KEY:
        raise SystemExit("Set ELEVEN_KEY, e.g.  ELEVEN_KEY='sk_...' python3 gen_narration.py")
    print("EN narration (audio/) →");        run(EN, "audio")
    print("IT narration (audio/it/) →");     run(IT, "audio/it")
    print("done — re-run anytime; existing files are skipped.")
