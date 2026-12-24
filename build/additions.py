# Recipes added to the Recipe box after the first cleanup (Dec 2026).
# Executed by build_data.py after fill.py, so anything here wins.
#
# For each new Recipe box entry (look it up by the first 6 characters of its id):
#   - duplicate photo of a card already in the cookbook:
#         DROP.add('abc123'); E.setdefault('<kept id>', {}).setdefault('add', []).append('abc123')
#   - other half of a split card: merge into the kept entry the same way and
#     write the combined ing/steps in E['<kept id>'], then DROP the fragment
#   - a new recipe: add E['abc123'] = dict(...) with any title/ingredient/step
#     cleanup and '_cat'; write filled-in lines with a leading '+' and a 'basis'
#     sentence, exactly like fill.py.

# 2026-12-23: second photo of the Powdered Sugar Cookies card
DROP.add('wtge2c'); E.setdefault('4okhhz', {}).setdefault('add', []).append('wtge2c')
