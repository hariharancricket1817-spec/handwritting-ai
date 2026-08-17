from database.reference_manager import ReferenceManager

manager = ReferenceManager()

manager.save_reference(
    "23ucs014",
    "uploads/reference/23ucs014/reference.pdf"
)

print(
    manager.get_latest_reference(
        "23ucs014"
    )
)

print(
    manager.list_versions(
        "23ucs014"
    )
)