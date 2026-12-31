# How the text of episode 11 is spoken. Every line is a list of (what is said, what stands in the caption): the captions of this episode are Hinglish in Latin letters.
LINES = [
 [[('मुझे किसी ने हाथ से नहीं बनाया! ', 'Mujhe kisi ne\nhaath se nahi banaya!'), ('मैं पूरा का पूरा कोड हूँ!', 'Main poora ka poora\nCODE hoon!')],
  [('दोस्त रोज़ पूछते हैं, ', 'Dost roz poochte hain,'), ('भाई, ये स्टिकमैन वीडियो बनाते कैसे हो?', 'bhai, ye stickman video\nbanate kaise ho?')],
  [('आज पूरा तरीका, पाँच स्टेप में! ', 'Aaj poora tareeka,\n5 step mein!'), ('सब्सक्राइब दबाओ, शुरू करते हैं!', 'Subscribe dabao,\nshuru karte hain!')]],
 [[('स्टेप एक! ', 'Step 1!'), ('गिटहब पर फ़्री अकाउंट बनाओ।', 'GitHub par free\naccount banao.')],
  [('ब्लेंडर का रेपो खोलो, ', 'Blender ka repo kholo,'), ('ऊपर फ़ोर्क दबाओ, ', 'upar FORK dabao,'), ('फिर क्रिएट फ़ोर्क।', 'phir CREATE FORK.')],
  [('अब ब्लेंडर के कोड की कॉपी आपके अकाउंट में!', 'Ab Blender ke code ki\ncopy aapke account mein!')],
  [('भारी लगे? ', 'Bhaari lage?'), ('तो अपना खाली रेपो बनाओ, वो भी चलेगा।', 'To apna khaali repo\nbanao, wo bhi chalega.')]],
 [[('स्टेप दो! ', 'Step 2!'), ('क्लॉड कोड खोलो और गिटहब जोड़ दो।', 'Claude Code kholo aur\nGitHub jod do.')],
  [('सच सुनो, ये फ़्री प्लान में नहीं मिलता। ', 'Sach suno, ye FREE plan\nmein nahi milta.'), ('प्रो प्लान लगेगा, महीने के बीस डॉलर।', 'Pro plan lagega,\n$20 mahina.')]],
 [[('स्टेप तीन! ', 'Step 3!'), ('अपनी भाषा में बोलो, ब्लेंडर से एक स्टिकमैन बनाओ।', 'Apni bhasha mein bolo:\nBlender se stickman banao.')],
  [('गोल सफ़ेद सिर, ', 'Gol safed sir,'), ('काले बाल, ', 'kaale baal,'), ('पतले हाथ पैर।', 'patle haath-pair.')],
  [('और लो, मैं हाज़िर! ', 'Aur lo, main haazir!'), ('अब बोलो, इसे चलाओ! ', 'Ab bolo, ise chalao!'), ('हाथ हिलाओ!', 'Haath hilao!')],
  [('आपको ब्लेंडर सीखना नहीं, ', 'Aapko Blender\nseekhna nahi,'), ('पाइथन कोड क्लॉड लिखता है।', 'Python code\nClaude likhta hai.')]],
 [[('स्टेप चार, आवाज़! ', 'Step 4, awaaz!'), ('मैं सर्वम एआई लेता हूँ, ', 'Main Sarvam AI leta hoon,'), ('यही आवाज़ जो आप सुन रहे हो!', 'yahi awaaz jo aap\nsun rahe ho!')],
  [('सौ रुपये के क्रेडिट फ़्री, ', '₹100 ke credit free,'), ('और कमाई वाले वीडियो में भी चलेगी।', 'aur kamai wale video\nmein bhi chalegi.')],
  [('इलेवन लैब्स का फ़्री प्लान? ', 'ElevenLabs ka\nfree plan?'), ('कमाई वाले वीडियो में मना है!', 'Kamai wale video\nmein MANA hai!')],
  [('एकदम फ़्री चाहिए, ', 'Ekdum free chahiye,'), ('तो कोकोरो अपने कंप्यूटर पर चलाओ।', 'to Kokoro apne\ncomputer par chalao.')]],
 [[('स्टेप पाँच! ', 'Step 5!'), ('क्लॉड को बोलो, आवाज़ से होंठ मिलाओ, ', 'Claude ko bolo: awaaz\nse honth milao,'), ('कैप्शन लगाओ, ', 'caption lagao,'), ('और वर्टिकल वीडियो रेंडर करो।', 'aur vertical video\nrender karo.')],
  [('बस, शॉर्ट तैयार!', 'Bas, SHORT taiyaar!')]],
 [[('अब कड़वा सच! ', 'Ab kadwa sach!'), ('पहली बार में मैं ऐसा निकलूँगा!', 'Pehli baar mein main\naisa niklunga!')],
  [('फ्रेम देखो, गलती बताओ, ', 'Frame dekho,\ngalti batao,'), ('फिर से बनवाओ, कई बार!', 'phir se banwao,\nkai baar!')],
  [('और अपनी एपीआई की, रेपो में कभी मत डालना! ', 'Aur apni API key repo\nmein KABHI mat daalna!'), ('ये फ़ोर्क पब्लिक होता है, सब देख लेंगे!', 'Ye fork public hota hai,\nsab dekh lenge!')]],
 [[('प्रॉम्प्ट और कमांड पिन कमेंट में हैं। ', 'Prompt aur command\npinned comment mein hain.'), ('आप कौन सा कैरेक्टर बनाओगे? ', 'Aap kaunsa character\nbanaoge?'), ('कमेंट में लिखो!', 'Comment mein likho!')]],
]
OUT = [('मज़ा आया? ', 'Mazaa aaya?'), ('तो इन्फ़ो कैप्सूल फ़ॉर यू को अभी सब्सक्राइब करो! ', 'To InfoCapsule4U ko\nabhi SUBSCRIBE karo!'), ('अगला वीडियो और भी तगड़ा है!', 'Agla video aur bhi\ntagda hai!')]
say = lambda l: ''.join(a for a, _ in l)
PAGES = {say(l): l for s in LINES + [[OUT]] for l in s}
SHORT = [[say(l) for l in s] for s in LINES]
SHORT_OUTRO = say(OUT)
SHORT_CUT = dict(keep=.24, gap=.26, tempo=1.08)
SHORT_PAUSE = {'मैं पूरा का पूरा कोड हूँ!': .35, 'हाथ हिलाओ!': .7, 'शॉर्ट तैयार!': .8, 'ऐसा निकलूँगा!': .9, 'मना है!': .4}
