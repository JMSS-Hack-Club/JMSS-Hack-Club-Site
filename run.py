from app import create_app
from dotenv import load_dotenv

import os

load_dotenv()
app = create_app()
print()
print(
    "================================= URL MAP ================================="
)
for rule in app.url_map.iter_rules():
    print(f"{rule.endpoint:35s} {rule}")
print(
    "===========================================================================\n"
)
app.run(
    debug=bool(os.getenv('DEVELOPMENT')),
    host=os.getenv('HOST','localhost'),
    port=int(os.getenv('PORT','9999'))
)
