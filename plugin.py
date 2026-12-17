#  Copyright 2026 Thomas Choi
#  This Source Code Form is subject to the terms of the Mozilla Public
#  License, v. 2.0. If a copy of the MPL was not distributed with this
#  file, You can obtain one at http://mozilla.org/MPL/2.0/.

import datetime
import os.path
import urllib.request

import supybot

from . import base

def make_topic(latest_stable_slackware_version: str, latest_security_changelog_date: str) -> str:
    return "Latest stable release: " + latest_stable_slackware_version + " - security updates: [" + latest_changelog_date + "] | Automatic local mirror selection URL for slackpkg: https://mirrors.slackware.com | Channel info: https://slackware.uk/~iBob | Support Pat: https://paypal.me/volkerdi + https://www.patreon.com/slackwarelinux | Welcome to the Slackware support channel - don't be an irritant, dick or support vampire!"

class SlackwareTopic(base.ConditionalTopicUpdater):
    def __init__(self, irc):
        super().__init__(irc)

        self._set_channel_name("#slackbottest")

        self._latest_stable_slackware_version = "15.0"
        self._changelog_url = "http://ftp.slackware.com/pub/slackware/slackware64-" + self._latest_stable_slackware_version + "/ChangeLog.txt"
        self._check_changelog_interval = 600
        self._stored_changelog_full_path = "/tmp/" + self._changelog_url.rsplit('/', 1)[-1]

        supybot.schedule.addPeriodicEvent(self.interval_action, self._check_changelog_interval, name = self.name(), now = False)

    def die(self):
        supybot.schedule.removeEvent(self.name())
        super().die()

    def interval_action(self) -> None:
        len_bytes_for_date = 28
        latest_changelog_date = ""

        if os.path.isfile(self._stored_changelog_full_path):
            stored_changelog_date = ""
            with open(self._stored_changelog_full_path, "r") as fh_stored_changelog:
                stored_changelog_date = fh_stored_changelog.read(len_bytes_for_date)

            # Download the first 27 bytes (0 - 28) to grab the date of the
            # latest ChangeLog and compare.
            with urllib.request.urlopen(urllib.request.Request(self._changelog_url, headers = { "Range": "bytes=0-" + str(len_bytes_for_date - 1)})) as response:
                latest_changelog_date = response.read().decode("utf-8")
                if stored_changelog_date == latest_changelog_date:
                    return

        # If we don't have the file or the stored ChangeLog is older, we have
        # to download a new ChangeLog.txt.
        with open(self._stored_changelog_full_path, "w") as fh_stored_changelog:
            fh_stored_changelog.write(urllib.request.urlopen(self._changelog_url).read().decode("utf-8"))

        with open(self._stored_changelog_full_path, "r") as fh_stored_changelog:
            for line in fh_stored_changelog:
                if line.strip().rstrip() == "+--------------------------+":
                    return

                if line.strip().rstrip() == "(* Security fix *)":
                    self._set_channel_topic(make_topic(self._latest_stable_slackware_version, latest_changelog_date))
                    return

Class = SlackwareTopic
