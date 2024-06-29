"""
This contains manuscript status info
"""

# Status (in alphabetical order)
AUTHOR_REVIEW = 'author-review'
COPY_EDITING = 'copy-editing'
DESK_REJECTED = 'desk-rejected'
FORMATTING = 'formatting'
PUBLISHED = 'published'
REFEREE_ACCEPTED = 'referee-accepted'
REFEREE_ACCEPT_W_REV = 'referee-accept-with-revisions'
REFEREE_REJECTED = 'referee-rejected'
SUBMITTED = 'submitted'
UNDER_EDITOR = 'under-editor'
UNDER_REFEREE = 'under-referee'


# Status map
STATUS_MAP = {
    AUTHOR_REVIEW: 'The manuscript is under author review',
    COPY_EDITING: 'The copy editor is reviewing the manuscript'
    DESK_REJECTED: 'The manuscript is not suitable',
    FORMATTING: 'The manuscript is under formatting review'
    PUBLISHED: 'The manuscript has been published',
    REFEREE_ACCEPTED: 'The manuscript is suitable to publish',
    REFEREE_ACCEPT_W_REV: 'The manuscript is  suitable to publish after revisions'
    REFEREE_REJECTED: 'Referees found the manuscript unsuitable',
    SUBMITTED: 'The manuscript is awaiting desk review',
    UNDER_EDITOR: 'The journal editor is reviewing the manuscript',
    UNDER_REFEREE: 'Referees are reviewing the manuscript',
}
