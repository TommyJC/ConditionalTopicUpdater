#  Copyright 2026 Thomas Choi
#  This Source Code Form is subject to the terms of the Mozilla Public
#  License, v. 2.0. If a copy of the MPL was not distributed with this
#  file, You can obtain one at http://mozilla.org/MPL/2.0/.

import supybot

try:
    import supybot.i18n
    _ = supybot.i18n.PluginInternationalization("ConditionalTopicUpdater")
except:
    _ = lambda x: x

def configure(advanced):
    from supybot.questions import expect, anything, something, yn
    supybot.conf.registerPlugin("ConditionalTopicUpdater", True)

ConditionalTopicUpdater = supybot.conf.registerPlugin("ConditionalTopicUpdater")
