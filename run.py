from app import create_app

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
    debug=True,
    host="localhost",
    port=9999
)
