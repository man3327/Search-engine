# Known Limitations / Future Improvements
- No stemming: "cat" and "cats" treated as totally different words
- No synonym handling: "scientist" query won't match "physicist" in text
- vectorize_document() rebuilds vectors from scratch every search — inefficient at scale
- Contraction handling in tokenizer is crude (it's -> "it", "s")