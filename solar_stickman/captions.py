# SPDX-License-Identifier: GPL-3.0-or-later
"""python captions.py TIMING.json OUT.srt [hi]   (scene, start, end, text), times are from the voice-over"""
import json, sys
C = [(1,0,.8,"Meet Sam."),(1,1.1,5.8,"Sam's roof gets sun all day,\nand Sam's power bill gets bigger all year."),(1,6,7.2,"Time to go solar!"),(1,7.4,9.7,"Here's how the panels actually get up there."),
(2,0,2.1,"Step one: check the roof."),(2,2.3,7.7,"An installer looks at its condition, its angle,\nand any shade, then plans the layout."),(2,7.76,11.2,"Permits usually come next,\nbefore anyone picks up a drill."),
(3,0,1.9,"Step two: safety."),(3,2.1,7.1,"In the U.S., crews installing panels six feet up\nor higher need fall protection."),(3,7.2,11.3,"So Sam's installer clips on a harness,\ntied to a solid anchor."),
(4,0,1.9,"Step three: the mounts."),(4,2.3,5.5,"Under the shingles are strong beams, called rafters."),(4,5.8,11.4,"Metal flashing slides under the shingle above,\nso rain runs over it, not into the roof."),(4,11.7,15.3,"Then a bolt goes through the flashing,\nright into the rafter."),
(5,0,2.2,"Step four: the rails."),(5,2.4,5.7,"Long metal rails bolt onto the mounts\nand get leveled."),(5,5.8,7.4,"These will carry the panels."),
(6,0,2,"Step five: the wiring."),(6,2.3,5.6,"In this system, each panel gets its own microinverter."),(6,5.75,9.7,"It turns the panel's DC power\ninto the AC power a home uses."),(6,10,13.3,"And a ground wire ties all the metal together,\nfor safety."),
(7,0,3,"Step six: finally, the panels!"),(7,3.2,7.3,"Each one gets plugged in, laid on the rails,\nand clamped down tight."),
(8,0,1.9,"Step seven: the hookup."),(8,2.3,5.7,"An electrician connects the system\nto the home's electrical panel."),(8,6,10.5,"Then an inspector checks the work, and the utility\ngives permission to switch it on."),
(9,0,2.9,"Flip the switch, and sunlight\nis powering the house!"),(9,3.3,7.6,"One last thing: this is how it works,\nnot a do-it-yourself guide."),(9,7.64,11.6,"Falls and electricity can kill,\nso hire a licensed pro.")]
if sys.argv[3:] == ['hi']: from lang_hi import CAPTIONS as C
S = json.load(open(sys.argv[1]))['starts']; f = lambda t: '%02d:%02d:%02d,%03d' % (t // 3600, t // 60 % 60, t % 60, round(t % 1 * 1000) % 1000)
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join(f'{i + 1}\n{f(S[a-1] + b)} --> {f(S[a-1] + c)}\n{x}\n' for i, (a, b, c, x) in enumerate(C)))
