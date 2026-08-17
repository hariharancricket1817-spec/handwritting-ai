from database.profile_db import WriterProfileDB

db = WriterProfileDB()

db.save_profile(

    "23ucs014",

    {

        "avg_width": 18.2,

        "avg_height": 41.5,

        "writer_score": 0.93

    }

)

print(

    db.load_profile("23ucs014")

)