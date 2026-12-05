# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Cloak of Darkness: a voice adventure for ovos-skill-adventure.

The classic little adventure in an opera house (after Roger Firth's Cloak of
Darkness, the "hello world" of interactive fiction), and the example to make
your own adventure from. The adventure is data (adventure.json,
locale/<lang>/adventure.json, pictures/*.svg); ovos-skill-adventure finds it
through the entry point "ovos.adventure" and plays it.
"""
from pathlib import Path


def folder():
    """Where the adventure's files are."""
    return Path(__file__).resolve().parent
