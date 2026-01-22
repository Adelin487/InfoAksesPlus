from app.services.simplifier_service import SimplifierService

service = SimplifierService()

text = "Pemohon harus untuk mengimplementasikan prosedur yang berlaku."
result = service.simplify(text)

print(result)
