#  Copyright 2026 Thomas Choi
#  This Source Code Form is subject to the terms of the Mozilla Public
#  License, v. 2.0. If a copy of the MPL was not distributed with this
#  file, You can obtain one at http://mozilla.org/MPL/2.0/.

import supybot

class ConditionalTopicUpdater(supybot.callbacks.Plugin):
    """Sets the channel topic. Child classes provide interval_action()."""
    def __init__(self, irc):
        super().__init__(irc)
        self._irc = irc
        self._channel = ""

    def interval_action(self):
        """
        Defined by child classes.

        What to do every interval when the conditions are checked.

        Returns True upon success, False upon some failure.
        """
        raise TypeError("Must be overridden in child classes.")

    def _set_channel_name(self, channel: str) -> None:
        """
        Convenience function to be used by the child classes for setting the channel name.
        """
        self._channel = channel

    def _set_channel_topic(self, topic: str) -> bool:
        """
        Convenience function to be used by the child classes for setting the channel topic.
        """
        if self._channel not in self._irc.state.channels:
            supybot.log.warning("ConditionalTopicUpdater: Bot is not in channel: '%s'.", self._channel)
            return False

        if self._irc.getCallback("Topic") is None:
            supybot.log.warning("ConditionalTopicUpdater: Topic plugin not loaded.")
            return False

        self._irc.queueMsg(supybot.ircmsgs.topic(self._channel, topic))
        return True
