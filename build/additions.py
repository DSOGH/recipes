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

# 2026-12-23: the user pointed out Grandma Nelson's sugar cookie card; make her name visible
E['5cz990'].update(t="Grandma Nelson's Sugar Cookies", frm='Grandma Nelson', see=['Sugar Cookie Frosting'],
    tips=['Grandma\u2019s note on the card: she used both almond and lemon extract, plus vanilla.',
          '+Frost the cooled cookies with Sugar Cookie Frosting if you like.'])

# 2026-12-23: frosting card sent by photo in chat (not in the Recipe box); goes with the sugar cookies
_frost = {'id': 'mfrost-chat-20261223', 'manual': True, 'title': 'Frosting', 'titleGuessed': False, 'category': 'Sauces & dressings',
          'ingredients': ['2 cups powdered sugar', '1 tbsp butter', '1 tsp vanilla', 'Milk'], 'steps': ['Add milk until smooth.'],
          'notes': '', 'unclear': [], 'servings': '', 'time': '', 'photos': []}
if not any(r['id'] == _frost['id'] for r in rows):
    rows.append(_frost)
R[_frost['id'][:6]] = _frost
E['mfrost'] = dict(t='Sugar Cookie Frosting', see=["Grandma Nelson's Sugar Cookies"], heads=[],
    ing=['2 cups powdered sugar', '1 tbsp butter, softened', '1 tsp vanilla', 'Milk, as needed'],
    steps=['+Beat the powdered sugar, butter and vanilla together.', 'Add milk, a little at a time, until smooth.',
           '+Spread on cooled cookies.'],
    basis='The card lists the ingredients and says to add milk until smooth; mixing and spreading are the obvious steps.')
