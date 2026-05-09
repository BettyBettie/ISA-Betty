from apc.rag.simple_rag import retrieve_context

query = "accuracy dropped after deployment"

results = retrieve_context(query)

print("\nQuery:", query)
print("\nResults:")
for r in results:
    print(r)