"""
This contains manuscript status info
"""

# Status (in alphabetical order)
ACCEPTED = 'accepted'
AUTHOR_REVIEW = 'author-review'
COPY_EDITING = 'copy-editing'
DESK_REJECTED = 'desk-rejected'
FORMATTING = 'formatting'
PUBLISHED = 'published'
REFEREE_REJECTED = 'referee-rejected'
SUBMITTED = 'submitted'
UNDER_EDITOR = 'under-editor'
UNDER_REFEREE = 'under-referee'


# Status map

STATUS_MAP = {
    ACCEPTED: 'The manuscript is ready to publish',
    AUTHOR_REVIEW: 'The author(s) are incorporating feedback',
    COPY_EDITING: 'The copy editor is reviewing the manuscript'
    DESK_REJECTED: 'The manuscript is not suitable',
    FORMATTING: 'The manuscript is under formatting review'
    PUBLISHED: 'The manuscript has been published',
    REFEREE_REJECTED: 'Referees found the manuscript unsuitable',
    SUBMITTED: 'The manuscript is awaiting desk review',
    UNDER_EDITOR: 'The journal editor is reviewing the manuscript',
    UNDER_REFEREE: 'Referees are reviewing the manuscript',
}