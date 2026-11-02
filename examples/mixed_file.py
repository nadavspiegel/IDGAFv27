# SPDX-FileCopyrightText: 2026 Nadav Spiegel
# SPDX-License-Identifier: LicenseRef-IDGAF-Proprietary

# Whole file is PROPRIETARY (file header), except the snippet below.

def secret_sauce():
    return "mine"

# SPDX-SnippetBegin
# SPDX-SnippetCopyrightText: 2026 Nadav Spiegel
# SPDX-License-Identifier: MIT
def public_helper():
    # [HUMMUS] This bit moved from line 301 to line 12. The label moved with it.
    return "yours"
# SPDX-SnippetEnd
