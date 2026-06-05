#####################################################
# Copyright (c) Xuanyi Dong [GitHub D-X-Y], 2022.01 #
#####################################################
from typing import Dict, Text, Any
from typing import Optional
import re


class AutoDLpaper:
    """A class to maintain the paper attribute."""

    # required fields, must include
    title: Text = None
    venue: Text = None
    venue_date: Text = None  # yyyy.mm
    online_date: Text = None  # yyyy.mm
    contacts: Optional[Dict[Text, Text]] = None  # a pair of name and email

    required_fields = ("title", "venue", "venue_date", "online_date", "contacts")

    # none-required fields
    search_space: Text = None
    search_strategy: Text = None
    candidate_evaluation: Text = None

    autodl_aspect_fields = ("search_space", "search_strategy", "candidate_evaluation")

    # non-required fileds
    links: Optional[Dict[Text, Text]] = None

    # misc
    discussed: bool = None
    misc: Text = None

    def __init__(self, data: Dict[Text, Any]):
        self.check_raw_data(data)
        self.reset_value(data)


    def check_raw_data(self, data):
        """Check whether the necessary field is included in `data`."""
        pass


    def __repr__(self):
        return f"{self.__class__.__name__}({self.title})"
