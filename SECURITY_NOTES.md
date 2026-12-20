2026-12-20

- Anonymous GET /recipes
  - Request: GET http://127.0.0.1:5000/recipes (no auth, no cookies)
  - Status: 200 OK
  - Result: Returned all recipes, including one where "is_public": false (secret family hot sauce).
  - Meaning: Any anonymous requester can read all recipes, even ones marked non-public.

- Anonymous PATCH /recipes/3
  - Request: PATCH http://127.0.0.1:5000/recipes/3 with JSON body setting "title" to "Leaked family hot sauce" and "is_public" to true (no auth, no cookies)
  - Status: 200 OK
  - Result: Recipe 3 was updated in the database; a follow-up GET /recipes/3 returned the new title and is_public: true.
  - Meaning: Any anonymous requester can modify existing recipes, including flipping non-public recipes to public.

- Anonymous DELETE /recipes/3
  - Request: DELETE http://127.0.0.1:5000/recipes/3 (no auth, no cookies)
  - Status: 204 NO CONTENT
  - Result: Recipe 3 was removed; a follow-up GET /recipes/3 returned 404 "recipe not found".
  - Meaning: Any anonymous requester can permanently delete recipes.
