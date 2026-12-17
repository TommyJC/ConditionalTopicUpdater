#  Copyright 2026 Thomas Choi
#  This Source Code Form is subject to the terms of the Mozilla Public
#  License, v. 2.0. If a copy of the MPL was not distributed with this
#  file, You can obtain one at http://mozilla.org/MPL/2.0/.

import importlib
import supybot

from . import config
from . import plugin

__version__ = "1.0.0"
__author__ = supybot.Author("Thomas Choi", "TommyC", "TommyC.Git@protonmail.com")
__contributors__ = {}
__url__ = ""

importlib.reload(config)
importlib.reload(plugin)

Class = plugin.Class
configure = config.configure
