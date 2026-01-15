from kirje import Kirje, KirjeDetails

print("Show mock List of messages in streamlined style:")
mock_list_details = KirjeDetails(
    content="1 - example\n2 - tomorrow",
    header_separation=" - ",
    headers={
        'ID': 'Title',
        'Title': ' notes '
    }
)
mock_list = Kirje(mock_list_details)
mock_list.display("streamlined")

print("")
print("Show mock note in default style:")
mock_note_details = KirjeDetails(
    content="eat\nstudy\nsleep",
    header_separation=" - ",
    headers={
        'ID': '2',
        'Title': 'tomorrow'
    }
)
mock_note = Kirje(mock_note_details)
mock_note.display("default")
