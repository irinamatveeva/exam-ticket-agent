JSON билета (output/keys_json/key_XX.json)
{
"id": 1,
"topics": {"theory": "T10", "modify": "M-SPLIT-HOLDOUT 7:3 + M-CM", "write": "RF + GridSearch + ROC"},
"weak_topics_used": ["ROC: задания 1 и 3"],
"theory": {"question": "...", "answer": "развёрнутый эталонный ответ", "check_notes": "..."},
"modify": {
"task": "что именно изменить/добавить в предоставленном коде",
"code_solution": "исходный код + изменения с пометками # [ИЗМЕНЕНО]",
"changed_lines_note": "список изменений",
"check_notes": "..."
},
"write": {"task": "ТЗ", "code_solution": "полный запускаемый код", "check_notes": "..."}
}
Поле code_given НЕ используется: исходный код подставляется из sources/Kod-k-ekzamenu.ipynb скриптами.
