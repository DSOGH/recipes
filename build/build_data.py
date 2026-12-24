"""Clean the Recipe box export into a cookbook dataset.

Reads data/rows.json (the raw db export), applies the editorial pass below
(drop duplicates, merge split fronts/backs, fix titles, regroup categories,
clarify steps), normalizes units, and writes site/recipes.json.
"""
import json, re, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

rows = json.load(open('data/rows.json'))
R = {r['id'][:6]: r for r in rows}
assert len(R) == len(rows), 'two Recipe box ids share their first 6 characters'

def I(k): return list(R[k]['ingredients'])
def S(k): return list(R[k]['steps'])

# ---------------------------------------------------------------- drops
DROP = {
    # exact or near-exact duplicate photos of the same card
    'xx18bv', 'tvv01j', '38wqms', '15c1y5', 'mmfzio', 'uze7p8', 'i2mpo7', 'z3iptq',
    'g1ytxt', 'y37xqc', '567mkw', '9gwqq1', '883rrb', 'jtv1rg', '32f5yv', '79n569',
    '4g9tit', 'a184es', 'o3qlei', 'cdy63n', '5xcc40', '8elnz6', 'o4iw9u', '6dum7g',
    'o7aqcj',
    # same recipe as Hamburger Stroganoff (identical ingredient list)
    'w0rbq4', 'fb7zqw',
    # orphan slip with one line and no dish
    'gubfra',
    # fragments merged into their other half below
    '3hrhsk', 'hta1de', 'gvt5i8', 'zlig1m', 'wf2a64', 'v27gvf', '7tca4h',
    'e0ogdz', 'n37f3z', 'oovf5k', '9erhpd', 'l1eyxj',
}

# ---------------------------------------------------------------- categories
CAT = {
    'Appetizers & snacks': 'Appetizers & dips', 'Breads': 'Breads & rolls',
    'Main dishes': 'Main dishes', 'Soups & stews': 'Soups & stews', 'Sides': 'Sides',
    'Salads': 'Salads', 'Breakfast': 'Breakfast', 'Drinks': 'Drinks',
    'Sauces & dressings': 'Sauces & frostings', 'Other': 'Extras',
}
COOKIES = 'y1174v ls4sdo jyfwzr ql3hq9 vlpqgt ljmuja otk3nb nph8ua ejsp2o obrqu0 miq7sy r1nrqo 4okhhz 5cz990 q2a3si fp52xn bhmm8z f71wsw dvvwf5 urqsya'.split()
PIES = '1hkv01 s7ia9k qidag6 6rq34s k1gbwb klto1z fk732m gryw46 7krzb6 7k7rx6 r3nhs3 1et5cx ud011t t9mded tb2ubj mr5vfk mh5e95 f47tf8 6f5ncu y5w6d1'.split()
CAKES = 'q6d6tx jrqwjg b9fxie cj3is5 0uo7vo ttpfze pmig08 anq8f7'.split()
CANDY = '9gy89k tk3o8k u6ovld 6x01gx'.split()
SWEETS = 'qwu3is ksd4cv bbtoax d8lexy ppmnfi p3jq6y'.split()
for ids, c in [(COOKIES, 'Cookies'), (PIES, 'Pies'), (CAKES, 'Cakes & bars'), (CANDY, 'Candy & treats'), (SWEETS, 'Other desserts')]:
    for k in ids: R[k]['_cat'] = c
EXTRA = 'hic0vl rk35lx o02yj5 bvbvmq ghnl9w'.split()
for k in EXTRA: R[k]['_cat'] = 'Extras'
R['0wavhr']['_cat'] = 'Sauces & frostings'

ORDER = ['Breakfast', 'Appetizers & dips', 'Breads & rolls', 'Soups & stews', 'Salads',
         'Main dishes', 'Sides', 'Cookies', 'Cakes & bars', 'Pies', 'Candy & treats',
         'Other desserts', 'Sauces & frostings', 'Drinks', 'Extras']

# ---------------------------------------------------------------- edits
# Each entry overrides fields. Keys: t (title), ing, steps, tips, heads, frm,
# yld, oven, see (titles of related recipes), add (extra source ids merged in).
E = {}

E['1drabg'] = dict(ing=I('1drabg') + ['Garlic salt, to taste'],
    steps=['Mix the mayonnaise, sour cream, seasoned salt, parsley and dill weed.',
           'Shake in garlic salt to taste and stir well.', 'Chill before serving.'],
    heads=['The card doesn\u2019t give an amount for the garlic salt.'])
E['byv2d2'] = dict(frm='Mom', oven='400°F', steps=['Heat oven to 400°.', 'Rinse shrimp to thaw; place in small baking dishes.',
    'Cook garlic powder in the butter for a couple of minutes, then add the parsley, onion, salt and pepper.',
    'Take out ¼ cup of the butter mixture and toss it with the bread crumbs.',
    'Pour the rest of the butter mixture over the shrimp and top with the buttered crumbs.', 'Bake 15 minutes.'])
E['9jmeqz'] = dict(oven='350°F')
E['vyxse7'] = dict(tips=['From Taste of Home, Dec/Jan 2001.'])

E['h8hswc'] = dict(t='Almond Flour Bread (and Cinnamon Swirl)', oven='375°F',
    heads=['The card has no mixing or rising directions, and doesn\u2019t say what kind of coconut or protein powder.'])
E['b19pvm'] = dict(oven='350°F', ing=['# Bread', '2 1/2 cups flour', '1/2 cup sugar', '1/2 cup brown sugar', '3 1/2 tsp baking powder',
    '1 tsp salt', '3 tbsp vegetable oil', '1/3 cup milk', '1 egg', '2-3 bananas, mashed', 'Chocolate chips (optional)',
    '# Frosting', '1 stick butter, softened', '8 oz cream cheese, softened', '1 bag powdered sugar', '1 tsp vanilla'],
    steps=['Mix all the bread ingredients together; stir in chocolate chips if using.',
           'Pour into a greased loaf or Bundt pan.',
           'Bake at 350° for 55–65 minutes (or at 375° for 40–45 minutes in a Bundt pan), until a toothpick comes out clean.',
           'For the frosting, beat the butter, cream cheese, powdered sugar and vanilla until smooth. Frost once cool.'],
    heads=['The front of the card says 350° for 55–65 min; the back says 375° for 40–45 min in a Bundt pan.'])
E['zauxmr'] = dict(oven='375°F')
E['dwn9hm'] = dict(ing=['1 batch Sweet Dough for Rolls'] + ['# Filling', '3 tbsp butter or margarine, melted', '1/2 cup sugar', '1 tsp cinnamon',
    '# Caramel', '1/3 cup packed brown sugar', '2 tbsp butter', '1 tbsp light corn syrup'], see=['Sweet Dough for Rolls'],
    steps=['Roll the dough into a 12×8-inch rectangle.', 'Brush with half of the melted butter.',
           'Mix sugar and cinnamon; sprinkle half over the dough.',
           'Roll up jelly-roll style from the long side. Seal the seam and cut into 12 pieces.',
           'Cook and stir brown sugar, butter and corn syrup until blended. Spread in a greased 8-inch square pan.',
           'Set the rolls on top and let rise until puffy.', 'Bake at 375° for 20 minutes.'],
    heads=['The caramel amounts are handwritten over the printed ones and hard to read.'])
E['tpe21k'] = dict(ing=['1 batch Sweet Dough for Rolls', '3 tbsp butter, melted', '1/2 cup sugar', '2 tsp cinnamon', '3/4 cup raisins'],
    see=['Sweet Dough for Rolls'],
    steps=['Roll the dough into a 12×8-inch rectangle.', 'Spread the melted butter over the dough.',
           'Mix sugar and cinnamon and sprinkle over the dough, then sprinkle on the raisins.',
           'Roll up jelly-roll style from the long side and seal.', 'Slice into 12 pieces and place in a greased 9-inch round pan.',
           'Let rise until puffy.', 'Bake at 375° for 20 minutes.'])
E['i4lkg6'] = dict(oven='375°F', see=['Cinnamon Rolls', 'Caramel Rolls'])
E['rtxz40'] = dict(tips=['Cook the rice really well \u2014 almost overcook it. If it\u2019s at all crunchy going in, it will be even crunchier after frying.'])
E['2kn0nn'] = dict(oven='375°F', tips=['Flour used: Namaste gluten-free flour.'])
E['x1x4e7'] = dict(ing=['1/2 cup warm water', '2 pkg yeast', '1 3/4 cups lukewarm scalded milk', '6-7 cups flour', '3 tbsp sugar', '1 tbsp salt', '2 tbsp soft shortening'],
    steps=['Bake at 425° for 25–30 minutes, or at 350° for 30 minutes.'],
    heads=['Only the ingredients and baking times are on this sheet \u2014 no mixing or rising directions. The milk line is scribbled over, and the flour says 7 cups with “6” written under it.'])
E['pyj2xe'] = dict(frm='Verna', heads=['The middle of the recipe (mixing, rolling and griddle-cooking) isn\u2019t on the card. 450° is likely the griddle temperature.'],
    steps=['Rice the potatoes, then measure and let cool.', 'Mix in the Crisco, sugar, salt and flour (use 1/3 cup potato flakes if sticky).',
           'Roll thin and cook on a hot griddle (450°).',
           'Stack cooked lefse between towels, then lay them out singly on the counter until cool. Freeze.'])
E['hic0vl'] = dict(t="Sourdough Bread Care (Lindsey's)", frm='Lindsey')
E['hm3bmt'] = dict(oven='400°F', ing=['# Scones', '2 cups flour', '1/3 cup sugar', '1 tsp baking powder', '1/2 tsp salt', '1/4 tsp baking soda',
    '8 tbsp frozen butter', '1/2 cup Craisins', '1 heaping tsp orange rind', '1/2 cup sour cream', '1 egg',
    '# Orange glaze', '1/4 cup orange juice', '2 cups powdered sugar'],
    steps=['Pulse the dry ingredients and cut-up frozen butter in a food processor.',
           'Mix in the egg and sour cream to make a dough, then the Craisins and orange rind.',
           'Flatten onto a floured counter and cut into triangles.', 'Bake at 400° for exactly 15 minutes.',
           'Whisk orange juice and powdered sugar and drizzle over the scones.'])
E['0ycfnc'] = dict(t='Pizza Dough and Sauce', oven='375°F', add=['l1eyxj'],
    ing=['# Dough'] + I('0ycfnc') + ['# Sauce'] + I('l1eyxj'),
    steps=S('0ycfnc') + ['Mix the sauce ingredients.', 'Roll out the dough, spread with sauce, add toppings and bake at 375° for 20–25 minutes.'],
    heads=['The sauce was on a separate card labeled just \u201cSauce\u201d (375°, 20\u201325 min); it\u2019s paired with the dough here as a best guess.'])
E['mjkzpa'] = dict(oven='425°F', steps=['Mix milk, flour and salt.', 'Add eggs one at a time, beating after each.',
    'Grease the pans well and fill 3/4 full.', 'Bake at 425° for 20 minutes, then at 325° for 15–20 minutes.'])
E['pmahxi'] = dict(ing=['1 cup cooked wild rice (see tip)', '2 tsp salt', '1 1/2 cups water, 105–115°F', '1 tbsp sugar',
    '2 pkg active dry yeast', '1/4 cup vegetable, grape-seed or olive oil', '4-4 1/2 cups flour', 'Oil for the baking sheet',
    '1 egg white beaten with 1 tbsp water', 'Coarse salt'],
    tips=['To cook the rice: add 2/3 cup well-rinsed wild rice and 1 tsp salt to 2 1/2 cups water and boil until tender but not mushy.'])

E['jg2cie'] = dict(heads=['The directions are on the back of the card, which wasn\u2019t photographed.'])
E['3vnjdf'] = dict(oven='400°F')
E['qvdjjs'] = dict(ing=['1 cup milk', '3 tbsp oil', '1 egg', '2 egg whites', '2 2/3 cups flour (half whole wheat, half white)',
    '4 tsp baking powder', '1 tbsp sugar', 'Pinch of salt'],
    steps=['Mix the milk, oil, egg and egg whites.', 'Stir in the flour, baking powder, sugar and salt.', 'Cook on a hot greased griddle, flipping when bubbles form.'],
    heads=['A few amounts are written over earlier numbers, and the card has no cooking directions.'])
E['z85f2i'] = dict(frm="Mom A", ing=['2 cups flour', '1/4 tsp baking soda', '2 tsp baking powder', '1/2 tsp salt', '1 tbsp sugar',
    '2 egg yolks, well beaten', '1 3/4 cups sour milk (milk plus 2 tbsp vinegar)', '1/3 cup melted butter', '2 egg whites, stiffly beaten'],
    steps=['Mix everything except the egg whites.', 'Fold in the stiffly beaten egg whites.', 'Bake in a hot waffle iron.'])

# ---- cookies
E['y1174v'] = dict(t='1-2-3-4 Rolled Sugar Cookies', oven='350°F',
    steps=['Mix the butter, sugar, eggs, baking powder, vanilla and 3 cups of the flour.',
           'Use the 4th cup of flour on the board to roll out the cookies.', 'Cut out and bake at 350° until set.'],
    heads=['No baking time is given.'])
E['ls4sdo'] = dict(t='Chewy Chocolate Cookies', oven='350°F',
    ing=['1 1/4 cups butter or margarine, softened', '1 3/4 cups sugar', '2 eggs', '3 pkg Choco-Bake (or 3/4 cup cocoa)', '2 tsp vanilla',
         '2 cups + 3-4 tbsp flour', '1 tsp baking soda', 'Dash of salt', '1 cup nuts (optional)'],
    steps=['Cream butter and sugar; beat in eggs, Choco-Bake and vanilla.', 'Stir in flour, baking soda, salt and nuts.',
           'Drop onto an ungreased pan.', 'Bake at 350° for 6–8 minutes.', 'Cool 1 minute, then move to a wire rack.'])
E['jyfwzr'] = dict(oven='350°F', ing=['1/2 cup vegetable oil', '4 squares unsweetened chocolate, melted', '2 cups sugar', '4 eggs',
    '2 tsp vanilla', '2 cups flour', '2 tsp baking powder', '1/2 tsp salt', 'Powdered sugar, for rolling'],
    steps=['Mix the oil, melted chocolate and sugar well.', 'Add eggs one at a time, then vanilla.',
           'Stir in flour, baking powder and salt.', 'Chill overnight.', 'Roll into balls and roll in powdered sugar.',
           'Bake at 350° on a greased pan for 10 minutes.'],
    heads=['The card says \u201c4 squares melted\u201d without saying chocolate.'])
E['ql3hq9'] = dict(t="Devil's Food Chocolate Cookies", oven='350°F', see=['Minute Fudge Frosting'],
    ing=['1/2 cup shortening', '1 1/2 squares unsweetened chocolate', '1 cup brown sugar', '1/2 cup sour cream (thinned with a little milk)',
         '1 egg', '1 tsp vanilla', '1/2 tsp baking soda', '1/2 tsp baking powder', '1 1/2 cups sifted flour', '1/4 tsp salt',
         '6 oz chocolate chips (optional)'],
    steps=['Melt the shortening and chocolate together.', 'Add brown sugar, sour cream, egg and vanilla; blend well.',
           'Sift the dry ingredients and add to the chocolate mixture. Stir in chips.', 'Drop by teaspoon onto an ungreased baking sheet.',
           'Bake at 350° for 10–12 minutes.', 'Frost while warm with Minute Fudge Frosting.'], yld='About 5½ dozen')
E['vlpqgt'] = dict(t='Double Chocolate Cookies', oven='375°F',
    steps=['Cream sugar and butter; beat in egg and vanilla.', 'Stir in flour, cocoa and baking soda, then the mini chips.',
           'Drop onto a cookie sheet.', 'Bake at 375° for 8–11 minutes.'])
E['ljmuja'] = dict(add=['3hrhsk'], ing=I('ljmuja') + ['Powdered sugar'],
    steps=['Combine the eggs and milk.', 'Add flour, sugar, baking powder and salt; beat smooth.',
           'Heat oil to 360° (a little above medium-high).', 'Put 1/3 cup batter in a funnel, holding a finger over the hole.',
           'Starting in the center of the oil, let the batter drain out while circling outward.',
           'Fry until brown, about 2 minutes, then carefully turn and fry the other side.', 'Sprinkle with powdered sugar.'],
    heads=['The frying steps came from a separate card back that matches this recipe.'])
E['ljmuja']['_cat'] = 'Other desserts'
E['otk3nb'] = dict(frm='Grandma Nelson (Mildred)', oven='350°F',
    ing=['3/4 cup shortening (part butter)', '1 cup sugar', '1/4 cup Brer Rabbit molasses', '1 egg', '2 tsp baking soda',
         '2 cups flour, sifted', '1/2 tsp cloves', '1/2 tsp ginger', '1 tsp cinnamon', '1/2 tsp salt', 'Sugar, for rolling'],
    steps=['Melt shortening in a 3- or 4-quart saucepan over low heat. Remove and let cool.', 'Add sugar, molasses and egg; beat well.',
           'Sift together the remaining ingredients, mix in well and chill.',
           'Form 1-inch balls, roll in sugar and place 2 inches apart on a greased cookie sheet.', 'Bake at 350° for 7–8 minutes.'])
E['nph8ua'] = dict(oven='400°F', yld='12 dozen',
    steps=S('nph8ua')[:4] + ['Press through a cookie press onto cookie sheets.', 'Bake at 400° for 8–10 minutes.'])
E['ejsp2o'] = dict(frm='Momma Phipps', heads=['The card has only ingredients \u2014 no mixing, temperature or time.'])
E['obrqu0'] = dict(frm='Carol Usher', yld='Small scoop', oven='350°F')
E['miq7sy'] = dict(t="Grandma Nelson's Oatmeal Cookies", frm='Grandma Nelson',
    ing=I('miq7sy') + ['1 tsp baking soda', '1 tsp salt', '2 cups oatmeal'],
    steps=['Cream sugars and shortening in a mixer bowl at medium speed until well blended.', 'Beat in the eggs and vanilla.',
           'Sift the flour with the baking soda and salt and stir in, then the oatmeal and drained raisins.'],
    heads=['The last three ingredients were on a loose card back and most likely belong here. No oven temperature or time was found.'])
E['r1nrqo'] = dict(t='Pumpkin Drop Cookies', oven='375°F', yld='48 cookies', add=['v27gvf'], steps=S('v27gvf'),
    ing=['2 cups flour', '1 tsp baking powder', '1 tsp cinnamon', '1/2 tsp baking soda', '1/2 tsp nutmeg', '1/2 cup butter',
         '1 cup brown sugar', '1 egg', '1 cup canned pumpkin', '1 tsp vanilla'])
E['4okhhz'] = dict(t='Sugar Cookies (Powdered Sugar & Almond)', slug='powdered-sugar-cookies', oven='375°F',
    ing=['1 cup butter', '1 cup powdered sugar', '1 egg, beaten', '1 1/2 tsp almond extract', '1 tsp vanilla', '1 tsp salt', '2 1/2 cups flour'],
    steps=['Cream the butter and powdered sugar.', 'Mix in the egg, almond, vanilla, salt and flour.', 'Chill.',
           'Roll out and cut into shapes.', 'Bake at 375° for 10 minutes.'])
E['5cz990'] = dict(t='Sugar Cookies (Rolled, Almond & Lemon)', slug='rolled-sugar-cookies-almond-lemon', oven='350°F', yld='6–8 dozen',
    ing=['1 cup butter', '1 1/4 cups sugar', '3 eggs', '1 tsp almond or lemon extract (or both, plus vanilla)', '4 cups flour', '1 tsp baking powder', '1/4 tsp salt'],
    steps=['Cream the butter and sugar.', 'Beat in eggs and flavoring.', 'Stir in flour, baking powder and salt.', 'Chill, then roll out and cut.',
           'Bake at 350° for 5–8 minutes.'], tips=['The writer used both almond and lemon, plus vanilla.'])
E['q2a3si'] = dict(t='Sugar Cookies (Cut-Out)', slug='cut-out-sugar-cookies', oven='350°F')
E['fp52xn'] = dict(t='Snickers Surprise Cookies', oven='325°F', add=['7tca4h'],
    ing=['2 sticks butter', '1 cup peanut butter', '1 cup brown sugar', '1 cup sugar', '2 eggs', '1 tsp vanilla', '3 1/2 cups flour',
         '1 tsp baking soda', '1/2 tsp salt', '1 bag mini Snickers (or Dove milk chocolates)'],
    steps=['Cream the butter, peanut butter and both sugars.', 'Beat in eggs and vanilla.', 'Mix in flour, baking soda and salt.',
           'Chill 2–3 hours.', 'Flatten 1 tbsp of dough around each mini Snickers and roll into a ball.', 'Bake at 325° for 10–12 minutes.'],
    heads=['This was split across two cards. One card back says 350° for 6–8 minutes on ungreased pans; the Snickers card says 325° for 10–12.'])
E['bhmm8z'] = dict(heads=['Baking temperature and time were on the back of the card, which wasn\u2019t photographed.'])
E['f71wsw'] = dict(oven='375°F')
E['dvvwf5'] = dict(t='Thumbprint Cookies', frm='Barb D.', oven='350°F',
    ing=['# Cookies', '1 cup powdered sugar', '1 cup soft butter', '1/2 tsp salt', '2 tsp vanilla', '2 cups flour',
         '# Filling', '1 cup powdered sugar', 'Butter and milk, as needed', '1/8 tsp flavoring', '2 drops food coloring'],
    steps=['Cream butter and powdered sugar; mix in salt, vanilla and flour.', 'Roll into balls and press a hole in the center with your pinky.',
           'Bake at 350° until set.', 'Beat the filling ingredients until smooth and fill the centers.'],
    heads=['No baking time is given, and the card doesn\u2019t label which ingredients are for the filling.'])
E['urqsya'] = dict(t='Town House Cookies', yld='18 cookies')

# ---- pies
E['1hkv01'] = dict(oven='425°F', see=['Pastry for Double-Crust Pie and Lattice-Top Pie'],
    steps=['Heat oven to 425°.', 'Mix sugar, flour and cinnamon; stir in blueberries.',
           'Turn into a pastry-lined pie plate; sprinkle with lemon juice and dot with margarine.',
           'Cover with the top crust, cut slits in it, then seal and flute.', 'Cover the edge with foil; remove it for the last 15 minutes.',
           'Bake until the crust is brown and juice bubbles through the slits, 35–45 minutes.'])
E['s7ia9k'] = dict(t='Cherry Lattice Pie', oven='375°F', yld='8 servings', add=['gvt5i8'],
    ing=['2 (16-oz) cans pitted tart red cherries (water pack)', '1 cup sugar (card is hand-corrected; see note)', '1/3 cup cornstarch', 'Dash of salt',
         '1 tbsp butter or margarine', '3-4 drops almond extract', 'Red food coloring (optional)', 'Pastry for Lattice-Top Pie'],
    steps=S('gvt5i8'), see=['Pastry for Double-Crust Pie and Lattice-Top Pie'],
    heads=['The printed directions use ¾ cup + ¼ cup sugar; the sugar on the front is hand-corrected to what looks like 1½ cups.'])
E['qidag6'] = dict(see=['Pastry for Single-Crust Pie'])
E['6rq34s'] = dict(see=['Crumb Crust for Pies'], ing=['1 graham cracker crust'] + I('6rq34s')[1:],
    tips=['Any graham cracker crust works \u2014 see Crumb Crust for Pies.'])
E['klto1z'] = dict(oven='475°F → 350°F', ing=['# Filling', '3/4 cup sugar', '1/4 cup flour', '1/2 tsp nutmeg', '1/2 tsp cinnamon', '6 cups sliced apples',
    '1 unbaked 9-inch pie shell', '# Topping', '1 cup flour', '1/2 cup margarine', '1/2 cup brown sugar'])
E['fk732m'] = dict(oven='450°F → 375°F', see=['Pastry for Single-Crust Pie'])
E['gryw46'] = dict(see=['Crumb Crust for Pies'])
E['7krzb6'] = dict(oven='425°F', add=['hta1de'], steps=[s for s in S('hta1de') if not s.startswith('Dutch')],
    tips=['Dutch Apple Pie: make extra-large slits in the top crust; 5 minutes before it\u2019s done, pour 1/2 cup whipping cream through the slits. Best served warm.'],
    see=['Pastry for Double-Crust Pie and Lattice-Top Pie'])
E['7k7rx6'] = dict(oven='350°F', see=['Pastry for Single-Crust Pie', 'Meringue for Pie'])
E['f47tf8'] = dict(oven='350°F', add=['wf2a64'], see=['Pastry for Single-Crust Pie', 'Meringue for Pie'],
    tips=[s for s in S('wf2a64')])
E['r3nhs3'] = dict(tips=['For a taller meringue (using the extra white from a 4-yolk pie): 4 egg whites, 1 tsp vanilla, ½ tsp cream of tartar and ½ cup sugar. Beat a little longer.'])
E['1et5cx'] = dict(oven='425°F → 350°F')
E['tb2ubj'] = dict(oven='375°F', see=['Pastry for Single-Crust Pie'])
E['mr5vfk'] = dict(oven='425°F → 350°F', ing=['1 unbaked pie shell'] + I('mr5vfk'), see=['Lard Pie Crust (3 sizes)'])
E['mh5e95'] = dict(see=['Pastry for Single-Crust Pie'])
E['t9mded'] = dict(oven='450°F (baked shell)')
E['6f5ncu'] = dict(t='Lard Pie Crust (3 sizes)',
    ing=['# 1 crust', '1 cup flour', '1/2 tsp salt', '1/3 cup lard', '2 tbsp water',
         '# 2 crusts (8-inch)', '1 1/2 cups flour', '3/4 tsp salt', '1/2 cup lard', '3 tbsp water',
         '# 2 crusts (9- or 10-inch)', '2 cups flour', '1 tsp salt', '2/3 cup lard', '1/4 cup water'],
    steps=['Mix the flour, salt and lard.', 'Add the water and form into a ball.'],
    heads=['No rolling or baking directions on the card.'])

# ---- cakes, bars, candy, other sweets
E['q6d6tx'] = dict(heads=['The directions are on the back of the card, which wasn\u2019t photographed.'])
E['jrqwjg'] = dict(oven='350°F', yld='Two 9×13 pans or 1 jelly roll pan',
    ing=['# Bars', '2 cups sugar', '4 eggs', '1 cup vegetable oil', '2 cups flour', '2 tsp baking soda', '2 tsp cinnamon', '1 tsp salt', '3 small jars baby food carrots',
         '# Frosting', '2 cups powdered sugar', '8 oz cream cheese', '1/4 cup butter', '1 tsp vanilla'],
    steps=['Beat sugar, eggs and oil in a large bowl.', 'Add flour, baking soda, cinnamon, salt and carrots.',
           'Spread in two 9×13 pans or a jelly roll pan.', 'Bake at 350° for 25 minutes.', 'Beat the frosting ingredients until smooth and frost the cooled bars.'])
E['b9fxie'] = dict(t='Gluten-Free Chocolate Cake (Bakery Size)', yld='Two 10-inch cakes',
    heads=['Weights are for a big batch. Baking powder, soda and vanilla amounts are hard to read, and there are no directions.'])
E['cj3is5'] = dict(frm='Jocelyn', heads=['No pan size, temperature or baking time is on the card.'])
E['0uo7vo'] = dict(t='Gluten-Free White Cake (Almond Milk)', oven='350°F',
    ing=[l.replace('2 4 Eggs', '4 eggs') for l in I('0uo7vo')],
    tips=['1½ batches makes two 8-inch rounds or a ¼ sheet. 2½ batches makes a ½ sheet.'],
    heads=['The egg count is written over (2 or 4).'])
E['ttpfze'] = dict(oven='350°F', ing=['4 eggs', '1 1/2 cups sugar', '1 cup oil', '1 (16-oz) can pumpkin', '2 cups flour', '2 tsp baking powder',
    '2 tsp cinnamon', '1/4 tsp ginger', '1/4 tsp nutmeg', '1 tsp salt', '1 tsp baking soda'],
    steps=['Beat eggs, sugar, oil and pumpkin together.', 'Stir in the remaining ingredients.', 'Spread in a greased pan.', 'Bake at 350° for 25–30 minutes.'],
    heads=['Pan size isn\u2019t given (a jelly roll pan is typical for this amount).'])
E['pmig08'] = dict(frm='Gloria', oven='350°F')
E['anq8f7'] = dict(t='Coconut-Pecan Frosting', ing=['1 cup sugar', '1/2 cup butter', '1 cup evaporated milk', '3 egg yolks', '1 tsp vanilla',
    '1 1/3 cups flaked coconut', '1 cup chopped pecans'],
    steps=['Cook sugar, butter, evaporated milk and egg yolks over medium heat, stirring, until thickened (about 12 minutes).',
           'Remove from heat; stir in vanilla, coconut and pecans.', 'Cool until spreadable.'],
    heads=['The sheet has only ingredients; these are the usual steps for this German chocolate frosting.'])
E['anq8f7']['_cat'] = 'Sauces & frostings'
E['9gy89k'] = dict(t='Caramels', steps=['Combine sugar, corn syrup, butter and 1 cup cream. Bring to a boil over low heat.',
    'Add the second cup of cream.', 'Keep stirring until it reaches 240–250°.', 'Pour into a buttered dish.', 'When firm, cut and wrap in waxed paper.'],
    ing=['2 cups sugar', '3/4 cup corn syrup', '1/2 cup butter', '2 cups cream, divided'])
E['u6ovld'] = dict(ing=['1 stick butter', '2 1/4 cups brown sugar', '1/2 cup milk', '3/4 cup peanut butter', '1 tsp vanilla', '3 1/2 cups powdered sugar'],
    steps=['Melt the butter; add brown sugar and milk.', 'Boil 2 minutes.', 'Stir in peanut butter and vanilla.', 'Beat in the powdered sugar.',
           'Spread in a buttered pan and let set.'], heads=['The powdered sugar amount is hard to read.'])
E['6x01gx'] = dict(t="S'mores Bars", steps=['Heat corn syrup and butter to boiling.', 'Remove from heat; add chocolate chips and stir until melted.',
    'Stir in vanilla, then Golden Grahams.', 'Stir in the marshmallows last.', 'Press into a buttered 8×8 pan; cool and cut.'])
E['qwu3is'] = dict(t='Strawberry Angel Food Dessert', ing=['1 (10-oz) pkg frozen strawberries', '1 (3-oz) box strawberry Jell-O', '1 cup hot water',
    '2 cups cream, whipped', '2 tbsp sugar', '1 angel food cake'],
    steps=['Dissolve Jell-O in hot water.', 'Add strawberries and stir to separate.', 'When the Jell-O starts to set, fold in the whipped cream and sugar.',
           'Tear the cake into bite-size pieces.', 'Put half the cake in a 9×13 pan, cover with half the strawberry mixture, and repeat.', 'Chill until set.'])
E['ksd4cv'] = dict(oven='350°F')
E['bbtoax'] = dict(oven='400°F')
E['d8lexy'] = dict(oven='350°F')
E['p3jq6y'] = dict(see=['Biscuits Supreme'], ing=['10 oz frozen strawberries', '1 cup whipping cream', '1 tbsp sugar', '1 tsp vanilla', '6 biscuits'])
E['ppmnfi'] = dict(heads=[])


# ---- mains
E['47tz1h'] = dict(tips=['Meat is easier to slice if it\u2019s partly frozen (about 1½ hours).'])
E['jofrnk'] = dict(oven='350°F', ing=[l.replace('1 lbs beef', '1 lb ground beef') for l in I('jofrnk')])
E['y4gnir'] = dict(frm='Brenda Wolf', oven='400°F', ing=['# Dough', '2 pkg yeast', '1/2 cup warm water', '3/4 cup warm milk', '1/4 cup sugar', '1/4 cup shortening',
    '1 egg', '1 tsp salt', '3 1/2-4 cups flour', '# Filling', '1 1/2 lb ground beef', '1/4 cup onion', '1 can tomato sauce', 'Sliced cheese'],
    steps=['Dissolve yeast in the warm water.', 'Add warm milk, sugar, shortening, egg and salt.', 'Add 2 cups flour and mix until smooth, then enough of the rest to make a smooth dough.',
           'Knead on a floured board until smooth and elastic.', 'Place in a greased bowl, turn to grease the top, and let rise until doubled, about 30 minutes.',
           'Meanwhile, brown the beef and onion and stir in the tomato sauce.',
           'Divide dough into 14 pieces and roll each into a 5-inch circle.', 'Fill each with 2 pieces of cheese and 3 tbsp of the beef mixture; pinch closed.',
           'Bake at 400° for 8–12 minutes.'])
E['5vmjoc'] = dict(oven='375°F')
E['4ifhmv'] = dict(oven='400°F', ing=['1 lb ground beef', '8 oz canned mushrooms (2 cans)', '2 pkg au gratin potatoes', '4 cups boiling water', '1 1/3 cups milk',
    '2 tsp butter', '1 tsp salt', '1/2 tsp seasoned salt', '1/2 tsp pepper', '1 cup shredded cheddar cheese'],
    steps=['Brown the beef and put it in a 9×13 pan.', 'Top with the mushrooms and the potato slices.',
           'Combine the potato sauce packets, boiling water, milk, butter and salt; pour over everything.',
           'Cover and bake at 400° for 30 minutes.', 'Sprinkle with cheese and bake 5 minutes more.'])
E['fayq98'] = dict(oven='325°F', ing=I('fayq98') + ['Grated cheese'])
E['sp4f6r'] = dict(heads=['Very short card: no amounts for celery, bean sprouts or cornstarch, and the soy sauce amount is unclear.'],
    ing=['1 lb beef', '1 pkg baby bella mushrooms', '1 (24-oz) carton beef broth', 'Celery', 'Bean sprouts', 'Soy sauce', 'Cornstarch'],
    steps=['Cook the beef, mushrooms, broth, celery, sprouts and soy sauce together for 1½–2 hours.', 'Thicken with cornstarch mixed with water.'])
E['cvd83l'] = dict(oven='325°F', see=['Pastry for Double-Crust Pie and Lattice-Top Pie'])
E['lqmp1q'] = dict(add=['e0ogdz'], oven='350°F',
    ing=['# Ham balls', '1 lb ground ham', '1 lb ground pork', '2 eggs', '1 1/2 cups bread crumbs', '1 cup milk (a little less)',
         '# Sauce', '1/2 cup brown sugar', '1/2 tsp dry mustard', '1/4 cup vinegar', '1/4 cup water', '1 small can crushed pineapple'],
    steps=['Mix ham, pork, eggs, bread crumbs and milk. Shape into balls and place in a 9×13 pan.', 'Stir the sauce ingredients together.',
           'Pour the sauce over the ham balls.', 'Bake 1 hour at 350°.'],
    heads=['The baking directions came from a separate card back that most likely goes with this card.'])
E['jj38ma'] = dict(oven='425°F', steps=S('jj38ma')[:-2] + ['Top with pizza sauce and the remaining pepperoni and cheese.', 'Bake until melted.'],
    heads=['The card lists pizza sauce but never says when to add it; topping the pie with it is a guess.'])
E['tid7ss'] = dict(oven='350°F', steps=['Brown the hamburger.', 'Mix everything in a 2-quart dish.', 'Bake at 350° for 1 hour, stirring once halfway through.'])
E['h3grsw'] = dict(ing=['1 lb ground beef', '1/2 cup onion', '1 pkg baby portabella mushrooms', '1/4 tsp garlic powder', '5 tbsp flour', '1/4 tsp salt',
    '2 cups boiling water', '4 tsp beef bouillon granules', '8 oz sour cream'],
    steps=['Cook the ground beef with the onion.', 'Add the mushrooms and cook a bit longer.', 'Sprinkle the garlic powder, flour and salt over the meat.',
           'Add the boiling water and bouillon. Cover and cook until the mushrooms are tender.', 'Stir in the sour cream.'],
    tips=['Serve over noodles or rice.'])
E['bqm1po'] = dict(t='KFC-Style Fried Chicken', ing=['6-8 pieces chicken', '2 cups buttermilk', '3 large eggs', '2 cups flour', '2 tsp salt', '1 tsp pepper',
    '1 tsp chili powder', '1 tsp parsley', '1 tsp paprika', '1 tsp thyme', '1 tsp garlic powder', '1 tsp onion powder', 'Peanut oil, for frying', '1 large zip-top bag'],
    steps=['Lightly season the chicken with salt and pepper. Whisk the eggs in a bowl; pour the buttermilk in another.',
           'Mix the flour with all the seasonings. Put half in the zip-top bag and half in a bowl.',
           'Shake the chicken in the bag, dip in buttermilk, then egg, then coat in the bowl of flour.',
           'Fry in peanut oil at 325° until the juices run clear.'])
E['i5otin'] = dict(oven='400°F', ing=['1/2 lb lasagna noodles', '1 lb hamburger', '1 onion, chopped', '1 large jar pasta sauce', '1/2 tsp oregano',
    '1 container cottage cheese', '1 large bag mozzarella', '1 pkg fresh Parmesan'],
    steps=['Brown the hamburger with the onion; add the sauce and oregano.', 'Layer noodles, cottage cheese, mozzarella and sauce. Repeat for 2 layers.',
           'Top with Parmesan.', 'Bake at 400° for 30 minutes, or until hot all the way through.'],
    heads=['The noodle amount is hard to read.'])
E['uo67lq'] = dict(t='Meal in One (Tastes Like Tacos)', oven='375°F',
    steps=['Brown the beef with the onion and chili powder.', 'Stir in the raw rice, tomatoes and beans; put in a baking dish.',
           'Bake at 375° for 45–50 minutes, adding the cheese for the last 15 minutes.'],
    heads=['The card only gives the baking step; browning the beef first is assumed.'])
E['13ty5p'] = dict(t="Grandma Mildred's Meatballs", frm='Grandma Mildred', add=['n37f3z'], yld='6 servings', oven='325–350°F',
    ing=['1 lb ground beef', '1/3 lb ground pork', '1/2 cup bread crumbs', '1 egg', '2/3 cup milk', '2 tbsp grated onion (minced works too)',
         '1 heaping tsp salt', '1/8 tsp pepper', '1/8 tsp nutmeg', '1/4 cup hot water'],
    steps=['Mix everything except the hot water.', 'Form into balls and brown in hot fat.', 'Place in a baking dish and add 1/4 cup hot water.',
           'Cover and bake 1 hour at 325–350°.'],
    tips=['Or use a can of cream soup plus 3/4 can water instead of the hot water.'],
    heads=['The baking directions were on the back of another card; they most likely finish this recipe.'])
E['neqzik'] = dict(oven='350°F', ing=[l.replace('Just Fully Simple Seasoned Salt', 'seasoned salt') for l in I('neqzik')],
    steps=['Mix the hamburger, egg, onion, oats, cheese, milk, seasoned salt and Worcestershire. Shape into meatballs and brown.',
           'Put the meatballs in a baking dish.', 'In the same pan, warm the soup with 1 can of water, stirring.',
           'Pour over the meatballs and bake at 350° for 45 minutes.'])
E['gujzr9'] = dict(t='Cheddar Carrot Meatloaf', frm='Taste of Home', oven='365°F',
    ing=['# Meatloaf', '1 egg, beaten', '3/4 cup milk', '3 slices bread, crumbled', '1 cup cheddar cheese', '1 medium onion, chopped', '1/2 cup finely shredded carrot',
         '1 tsp salt', '1/4 tsp pepper', '1 1/2 lb ground beef', '# Topping', '1/4 cup brown sugar', '1/4 cup ketchup', '1 tbsp mustard'],
    steps=['Mix the meatloaf ingredients and shape into a loaf in a baking pan.', 'Stir the topping together and spread over the loaf.',
           'Bake at 365° for 75 minutes.', 'Drain and let stand before slicing.'],
    heads=['A second copy of this card says 2/3 cup milk.'])
E['q2cljk'] = dict(t='Simple Meatloaf with Sweet Tomato Glaze', oven='350°F', add=['9erhpd'],
    ing=['# Meatloaf'] + I('q2cljk') + ['# Glaze'] + I('9erhpd'),
    steps=['Mix the meatloaf ingredients and press into a loaf pan.', 'Stir the glaze ingredients together and pour over the top.', 'Bake at 350° for 1 hour.'],
    heads=['The glaze was on a separate card marked \u201cOptional \u2014 pour over top before baking\u201d; it fits here but wasn\u2019t labeled.'])
E['bgzjgk'] = dict(oven='375°F', ing=['1 baked 9-inch pie shell'] + I('bgzjgk'))
E['yt48s9'] = dict(oven='325°F', ing=['2/3 cup uncooked wild rice'] + I('yt48s9')[1:])
E['4xs83t'] = dict(oven='425°F → 325°F')
E['yr1166'] = dict(oven='400°F', steps=['Dip chicken in melted butter, then in crushed Ritz crackers mixed with Parmesan.', 'Bake in a 9×13 pan at 400° for 20–25 minutes.',
    'Pour the spaghetti sauce over and top with mozzarella.', 'Bake 10–12 minutes more.', 'Serve over spaghetti.'])
E['rl4f0t'] = dict(oven='400°F', ing=['2/3 cup uncooked wild rice'] + I('rl4f0t')[1:] + ['Butter', 'Salt'])
E['nsio8a'] = dict(yld='12–14', ing=I('nsio8a') + ['Salt and pepper'])
E['0f0qk8'] = dict(oven='375°F')
E['c5ppan'] = dict(oven='350°F', steps=['Brown the hamburger with onion flakes.', 'Cook the noodles.', 'Blend the tomatoes; mix with sugar, vinegar, Worcestershire and onion salt.',
    'Combine everything in a 2-quart dish.', 'Bake covered at 350° for 30 minutes.'],
    heads=['The card only gives the baking step; browning the beef and cooking the noodles are assumed.'])
E['999ji0'] = dict(t='Wild Rice Hot Dish', oven='350°F',
    steps=['Sauté the onion, mushrooms and celery in the butter.', 'Mix everything together in a casserole.',
           'Bake covered at 350° for 45 minutes, then uncover and bake 15 minutes more.'],
    heads=['The baking directions are from an unlabeled yellow slip that may belong to this recipe or to Grandma\u2019s Chili.'])

# ---- salads, sides, soups, sauces, drinks, extras
E['kjqymx'] = dict(t='Broccoli Salad', frm='Grandma Nelson (Ruth)',
    ing=['# Salad', '3 heads broccoli, cut up', '6 slices bacon, cooked crisp and crumbled', '1/2 cup raisins', '1/4 cup sunflower seeds', 'Onion, chopped, to taste',
         '# Dressing', '1/2 cup Miracle Whip', '1/4 cup sugar', '2 tsp apple cider vinegar'],
    steps=['Combine the salad ingredients.', 'Whisk the dressing and toss with the salad.', 'Chill before serving.'])
E['c533p8'] = dict(t='Ramen Noodle Coleslaw',
    ing=['# Salad', '1 pkg coleslaw mix', '1 pkg beef ramen noodles, crushed', '1 1/2 cups slivered almonds', '1/4 cup sugar (for the almonds)', 'Sunflower seeds', '3 green onions, chopped',
         '# Dressing', '1/2 cup oil', '1/6 cup vinegar', '1/4 cup sugar', 'Seasoning packet from the noodles'],
    steps=['Mix the coleslaw, crushed noodles and green onions.', 'Toast the almonds with 1/4 cup sugar over medium heat; cool on a plate.',
           'Whisk the dressing ingredients.', 'Just before serving, add the dressing, almonds and sunflower seeds.'],
    heads=['The vinegar reads 1/6 cup (about 2½ tbsp).'])
E['trglqw'] = dict(heads=[])
E['2llcj9'] = dict(ing=['2/3 cup uncooked wild rice'] + I('2llcj9')[1:])
E['0wavhr'] = dict(t='Cooked Butter Cream Frosting', tips=['Note on the card: \u201cI use my Philly cheese frosting instead!\u201d'],
    steps=['Cook the milk and flour until thick; let cool.', 'Beat the butter and sugar until fluffy.', 'Add the cooled milk mixture and beat until very light.',
           'Beat in the vanilla and powdered sugar.'])
E['1bwmjj'] = dict(heads=['The microwave times on the card (2–4 minutes, then 8½) seem long \u2014 watch it closely.'])
E['1gw1qs'] = dict(add=['zlig1m'], ing=I('1gw1qs') + ['1 tsp vanilla'],
    steps=['Combine sugar, corn syrup, milk, shortening, chocolate and salt in a saucepan.'] + S('zlig1m'))
E['1gw1qs']['_cat'] = 'Sauces & frostings'
E['emq40q'] = dict(heads=[])
E['71f8ga'] = dict(oven='350°F')
E['usagt5'] = dict(t='Slow Cooker Cheesy Ham Hash Browns', steps=['Grease the crock pot.', 'Mix everything in the crock pot.',
    'Cook on high 1 hour and low 2 hours, or on low 3½–4 hours.'])
E['y0dk0h'] = dict(ing=['8 cups bread, cubed', '2/3 cup butter', '1/2 cup onion', '1 cup chopped celery', '1 1/4 tsp salt', '1/2 tsp pepper',
    '2 tsp sage, thyme or poultry seasoning', '1/2 lb pork sausage', '1/2 cup chicken broth (or less)'],
    steps=['Brown the sausage; cook the onion and celery in the butter.', 'Toss with the bread cubes and seasonings.', 'Moisten with broth and bake or stuff.'],
    heads=['The card has only ingredients; the steps are the usual method. Butter may be 1/3 cup.'])
E['nu1dkd'] = dict(t='Wild Rice (Small Batch)')
E['10gpni'] = dict(t='Sautéed Zucchini', yld='2 servings')
E['6irgkw'] = dict(oven='375°F')
E['9xnmua'] = dict(t='Cheesy Vegetable Soup', add=['oovf5k'],
    ing=['1 cup carrots, grated', '1 stalk celery, finely diced', '1 onion, finely diced', '10 3/4 oz chicken broth', '2 cups milk', '1/4 cup flour',
         '1 cup American cheese, grated', 'Salt', 'Paprika'], steps=S('oovf5k'))
E['jmfvwh'] = dict(ing=['2 cups uncooked wild rice'] + I('jmfvwh')[1:],
    steps=S('jmfvwh')[:3] + ['Blend all, half, or none of the vegetables, as you like.',
        'Whisk the flour into the cream and stir it in; cook until thickened. (Or thicken with a little cornstarch or arrowroot.)',
        'Add the chicken and wild rice. Season with salt and pepper.'],
    heads=['The card lists flour and cream but doesn\u2019t say when to add them.'])
E['egsf87'] = dict(ing=['1/2 cup uncooked wild rice'] + I('egsf87')[1:])
E['baed33'] = dict(heads=['The fractions for butter, flour, milk and cream are too small to read on the card.'])
E['03zwtb'] = dict(t="Grandma's Chili", oven='350°F', steps=['Mix everything together in a covered baking dish.',
    'Bake covered at 350° for 45 minutes, then uncover and bake 15 minutes more.'],
    heads=['The directions are from an unlabeled yellow slip that may belong to this recipe or to Wild Rice Hot Dish. Many cooks brown the beef first.'])
E['me3hiq'] = dict(t='Pressure Cooker Beef Stew', ing=['1 lb stew meat', '3 potatoes', '1 onion', '1/2 bag carrots', 'Water', 'Salt and pepper'],
    steps=['Brown the stew meat.', 'Add a little water and pressure cook 20 minutes, until tender.', 'Add the potatoes, onion, carrots and a little more water.',
           'Cook until the vegetables are tender. Season with salt and pepper.'])
E['23dq3p'] = dict(ing=I('23dq3p') + ['Whipped cream, for serving'])
E['34xxht'] = dict(ing=['1 lb hamburger', '1/2 white onion', '1 can tomato soup', '1 can corn', '1 can chili beans', '1 can diced tomatoes with chilies',
    '1 envelope taco seasoning', '1 cup water', 'Cheddar cheese and tortilla chips, for serving'],
    steps=['Brown the hamburger with the onion.', 'Stir in everything else.', 'Simmer 45 minutes.', 'Top with cheddar and serve with tortilla chips.'])
E['haqqta'] = dict(t='Vegetable Beef Soup')
E['dr0bxf'] = dict(see=['Wild Rice (Small Batch)', 'Basic Wild Rice'])
E['7fpvjl'] = dict(t='Crock-Pot Beef Stew')
E['6yukah'] = dict(t="Homemade Bailey's Irish Cream")
E['cq5xwo'] = dict(frm='Deanna Benson')
E['rk35lx'] = dict(t='Ideas: Instant Mulling Spice')
E['o02yj5'] = dict(t='Ideas: Bacon Bacon Seasoning')
E['bvbvmq'] = dict(t="Ideas: Nana's Apple Cake Mix")
E['ghnl9w'] = dict(t='Homemade Play Dough (not edible)')

E['nph8ua']['heads'] = []
E['1hkv01']['heads'] = []; E['1hkv01']['ing'] = [l if l != 'Crusts (2)' else 'Pastry for a double-crust pie' for l in I('1hkv01')]
E['999ji0']['ing'] = ['6 cups cooked wild rice', '1 can cream of mushroom soup', '1 cup sour cream', '1 stick butter', '1 medium onion, chopped',
    'Fresh mushrooms, sliced', '3 stalks celery, chopped', '3 cups cooked chicken or turkey', '1 tsp salt', '1/4 tsp pepper']
E['b19pvm']['time'] = ''
E['jg2cie']['ing'] = I('jg2cie')[:-1] + ['Grated Parmesan']

for k in ['kjqymx','r1nrqo','5cz990','usagt5','qidag6','7k7rx6','f47tf8','tb2ubj','6rq34s','tpe21k','cvd83l','nsio8a','10gpni','2vccnn','23dq3p','tk3o8k','mr5vfk','f71wsw','pmig08','bqm1po','bvbvmq']:
    E.setdefault(k, {})['heads'] = []
E['tb2ubj']['see'] = ['Pastry for Single-Crust Pie']
E['ls4sdo']['heads'] = E['vlpqgt']['heads'] = ['The card only had baking directions; the mixing steps are the standard method.']
E['tid7ss']['heads'] = ['The card doesn\u2019t say to brown the hamburger first; that step is added here.']
E['tid7ss']['ing'] = ['1 lb hamburger', '1 can cream of celery soup', '1 can cream of chicken soup', '1 1/2 cups water', '2-3 tbsp soy sauce', '1/2 cup rice']
E['haqqta'].update(ing=['# Broth', '2 1/2 lb beef bones', '1 lb stew meat', '3 qt water', '2 tsp salt', 'A little pepper', '1 small onion, diced',
    '# Vegetables', '1 cup potatoes, diced', '1 cup celery, diced', '1 cup carrots, diced', '1 large onion, chopped', '1 cup rutabaga, diced',
    '1 cup cabbage, shredded', '1 cup green beans, cut', '1 (28-oz) can whole tomatoes, blended',
    '# To finish', '1/2 cup quick-cooking barley', 'A few parsley flakes', 'Up to 1/2 tsp more salt', 'A little basil'],
    steps=['Brown the stew meat. Put it in a big pot with the bones, water, salt, pepper and small onion. Add a little water to the frying pan to loosen the drippings and pour them in too.',
           'Bring to a boil, then simmer on medium-low 2\u20133 hours, until the meat is tender.',
           'Take out the meat and bones. Shred the meat off the bones and return it to the broth with a little more water.',
           'Add the potatoes, celery, carrots, large onion, rutabaga, cabbage, green beans and tomatoes.',
           'Season with parsley, a little more salt if needed, and basil.', 'Add the barley about 30 minutes before serving.'])

exec(open('fill.py').read())
for k, v in F.items():
    e = E.setdefault(k, {})
    for kk, vv in v.items():
        e[{'yld': 'yld', 't': 't', 'time': 'time'}.get(kk, kk)] = vv
exec(open('additions.py').read())
# ---------------------------------------------------------------- normalize
UNIT = [
    (r'(?:C\.?|c\.?|[Cc]ups?)', 'cup'), (r'(?:T\.|TBSP\.?|Tbls?\.?|Tbsps?\.?|Tbs\.?|Tblsp\.?|tbls\.?|tbsp\.?|[Tt]ablespoons?)', 'tbsp'),
    (r'(?:t\.|TSP\.?|[Tt]sp\.?|teas\.?|Tea\.?|[Tt]easpoons?)', 'tsp'), (r'(?:lbs?\.?|#|[Pp]ounds?)', 'lb'),
    (r'(?:oz\.?|[Oo]unces?)', 'oz'), (r'(?:[Pp]kgs?\.?|[Pp]ackages?)', 'pkg'), (r'(?:qts?\.?)', 'qt'), (r'(?:pts?\.?)', 'pt'),
]
Q1 = r'(?:\d+\s+\d+/\d+|\d+/\d+|\d+(?:\.\d+)?)'
QTY = Q1 + r'(?:\s*(?:[-–]|to)\s*' + Q1 + r')?'
KEEP = ['Brer Rabbit', 'Swiss', 'Monterey Jack', 'Parmesan', 'Parm', 'Velveeta', 'Bisquick', 'Ritz', 'Stove Top', 'Miracle Whip', 'Golden Grahams',
        'Snickers', 'Dove', 'Worcestershire', 'Crisco', 'Namaste', "Baker's", 'Jell-O', 'Jello', 'Town House', 'Scotch', 'French', 'American',
        'Baby Bella', 'Craisins', 'Choco-Bake', 'Swerve', 'Philly', "Hershey's", 'Hersey\'s', 'Kaiser', 'Coffee-mate', 'Italian', 'Dutch']
FRAC = {'½': '1/2', '¼': '1/4', '¾': '3/4', '⅓': '1/3', '⅔': '2/3', '⅛': '1/8', '⅜': '3/8'}

def defrac(s):
    s = re.sub(r'(\d)([½¼¾⅓⅔⅛])', lambda m: m.group(1) + ' ' + FRAC[m.group(2)], s)
    for k, v in FRAC.items(): s = s.replace(k, v)
    return s

def tidy(s):
    s = s.replace('[?]', '').replace('  ', ' ')
    s = re.sub(r'\s+([,.;)])', r'\1', s)
    return s.strip(' ;')

def lower_words(s):
    out = s
    protect = {}
    for i, k in enumerate(KEEP):
        if k in out: protect[f'@{i}@'] = k; out = out.replace(k, f'@{i}@')
    out = re.sub(r'\b([A-Z])([a-z]+)\b', lambda m: (m.group(1).lower() + m.group(2)), out)
    for k, v in protect.items(): out = out.replace(k, v)
    out = re.sub(r'\bswiss\b', 'Swiss', out); out = re.sub(r'\bparm(esan)?\b\.?', 'Parmesan', out, flags=re.I)
    out = re.sub(r'\bcheddar\b', 'cheddar', out, flags=re.I)
    return out

def norm_ing(line):
    if line.startswith('+'): return '+' + norm_ing(line[1:])
    line = tidy(defrac(line))
    if line.startswith('# '): return line
    m = re.match(r'^\(?(' + QTY + r')\)?\s*(.*)$', line)
    if not m:
        if not line: return line
        x = lower_words(line); return x[:1].upper() + x[1:]
    q, rest = m.group(1), m.group(2)
    for pat, u in UNIT:
        mm = re.match(r'^' + pat + r'(?=\s|$|\()\s*(.*)$', rest)
        if mm:
            rest2 = mm.group(1)
            unit = u
            if u == 'cup':
                try: plural = eval(q.split('-')[-1].strip().replace(' ', '+')) > 1
                except Exception: plural = False
                unit = 'cups' if plural else 'cup'
            rest = unit + (' ' + rest2 if rest2 else '')
            break
    rest = re.sub(r'^(Lg|lg)\.?\s', 'large ', rest); rest = re.sub(r'^(sm|Sm)\.\s', 'small ', rest); rest = re.sub(r'^(med|Med)\.?\s', 'medium ', rest)
    rest = lower_words(rest)
    rest = re.sub(r'\bCrm\b|\bcrm\b', 'cream', rest)
    rest = inner(rest).rstrip('.').replace('*', '').strip()
    return (q + ' ' + rest).strip()

def inner(t):
    t = re.sub(r'\boz\.', 'oz', t); t = re.sub(r'\b[Pp]kgs?\.', 'pkg', t); t = re.sub(r'\blbs?\.', 'lb', t)
    t = re.sub(r'\btsp\.', 'tsp', t); t = re.sub(r'\b[Tt]bsp\.', 'tbsp', t)
    t = re.sub(r'\bketsup\b', 'ketchup', t, flags=re.I); t = re.sub(r'\bvelveeta\b', 'Velveeta', t)
    t = t.replace('cream of mush ', 'cream of mushroom ').replace('Chick/Turkey', 'chicken or turkey').replace('chick/turkey', 'chicken or turkey')
    return t

def step_units(s):
    def f(m):
        q, u = m.group(1), m.group(2)
        for pat, uu in UNIT:
            if re.fullmatch(pat, u):
                if uu == 'cup':
                    try: uu = 'cups' if eval(q.split('-')[-1].strip().replace(' ', '+')) > 1 else 'cup'
                    except Exception: uu = 'cup'
                return q + ' ' + uu
        return m.group(0)
    return re.sub(r'(?<![\w/])(' + QTY + r')\s*(C\.|c\.|C(?=\s)|t\.|T\.|Tbls?\.?|Tbsp\.?|tsp\.|lbs?\.|oz\.)(?=\s|$|,)', f, s)

def norm_step(s):
    if s.startswith('+'): return '+' + norm_step(s[1:])
    s = tidy(defrac(s))
    s = step_units(s)
    s = re.sub(r'\s*@\s*', ' at ', s); s = s.replace(' & ', ' and ').replace('w/ ', 'with ')
    s = re.sub(r'(\d)\s*°(?!F)', r'\1°', s)
    if s and s[0].islower(): s = s[0].upper() + s[1:]
    if s and s[-1] not in '.!?)': s += '.'
    return s

GROUP = re.compile(r'^(Yeast mixture|Dry mix|Wet mixture|Wet mix|Frosting|Sauce|Topping|Crunch|Filling|Dressing|1 Crust|2 Crusts[^:]*):\s*(.*)$')
def regroup(ings):
    out, cur = [], None
    for l in ings:
        if l.startswith('# '): out.append(l); cur = l[2:]; continue
        m = GROUP.match(l)
        if m:
            g = m.group(1).strip()
            g = {'Wet mix': 'Wet mixture', 'Dry mix': 'Dry mixture'}.get(g, g)
            if g != cur: out.append('# ' + g); cur = g
            if m.group(2): out.append(m.group(2))
        elif re.match(r'^(Sauce|Dressing|Crunch|Filling|Topping|Frosting):?$', l.strip()):
            g = l.strip().rstrip(':'); out.append('# ' + g); cur = g
        else: out.append(l)
    return out

META = re.compile(r'photo|front|back of|back side|title|handwriting|spelled|written as|stray|scribbl|card edge|visible|name|apostrophe|corner|stain|cursive|smudg|faint|pen mark|show-through|neighbor|section|divider|Makes. line|From. line|blank|rotated|assum', re.I)
WANT = re.compile(r'not given|not stated|missing|not included|not on (this|the)|no (instructions|method|steps|directions|baking|amount|mixing|written|pan|oven)|isn.t given', re.I)
def auto_heads(r):
    out = []
    for u in r.get('unclear', []):
        if META.search(u) or not WANT.search(u): continue
        u = tidy(u)
        if len(u) > 160: continue
        out.append(u[0].upper() + u[1:] + ('' if u.endswith('.') else '.'))
    return out[:2]

def oven_of(r):
    txt = ' '.join(r['steps']) + ' ' + r.get('notes', '') + ' ' + r.get('time', '')
    temps = []
    for m in re.finditer(r'(\d{3})\s*(?:°|degrees)|(?:[Bb]ake|@|at|oven to)\s*(\d{3})\b', txt):
        t = int(m.group(1) or m.group(2))
        if 225 <= t <= 500 and t not in temps: temps.append(t)
    if not temps: return ''
    return ' → '.join(f'{t}°F' for t in temps[:2])

FROM = re.compile(r'From (?:the kitchen of )?(?:Mom |Grandma |Momma )?([A-Z][a-z]+(?: [A-Z][a-z.]+)?)')

def norm_key(t):
    return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()

def slug(t):
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', t.lower().replace("'", ''))).strip('-')

out = []
for r in rows:
    k = r['id'][:6]
    if k in DROP: continue
    e = E.get(k, {})
    cat = e.get('_cat') or r.get('_cat') or CAT[r['category']]
    title = e.get('t') or tidy(r['title'])
    ing = e.get('ing') or r['ingredients']
    steps = e.get('steps') or r['steps']
    steps = [x for s in steps for x in ([s] if len(steps) > 1 else re.split(r'(?<=[.!])\s+(?=[A-Z])', s))]
    rec = {
        'id': e.get('slug') or slug(title), 't': title, 'c': cat,
        'aka': tidy(r['title']) if not r.get('titleGuessed') and norm_key(r['title']) != norm_key(title) and norm_key(r['title']) not in norm_key(title) else '',
        'from': e.get('frm', ''),
        'yield': e.get('yld') or re.sub(r'^(Makes|Serves|Yields?)[: ]*', '', tidy(r.get('servings', '')), flags=re.I),
        'time': e['time'] if 'time' in e else tidy(r.get('time', '')) if not re.search(r'bake|baking|°', r.get('time', ''), re.I) else '',
        'oven': e.get('oven') or oven_of(r),
        'ing': [norm_ing(l) for l in regroup(ing) if tidy(l)],
        'steps': [norm_step(s) for s in steps if tidy(s)],
        'tips': [norm_step(s) for s in e.get('tips', [])],
        'heads': e['heads'] if 'heads' in e else auto_heads(r),
        'see': e.get('see', []),
        'basis': e.get('basis', ''),
        'src': [r['id']] + [R[a]['id'] for a in e.get('add', [])],
    }
    out.append(rec)

# unique slugs, sanity
seen = {}
for r in out:
    if r['id'] in seen: seen[r['id']] += 1; r['id'] += '-' + str(seen[r['id']])
    else: seen[r['id']] = 1
titles = {r['t'] for r in out}
for r in out:
    bad = [s for s in r['see'] if s not in titles]
    if bad: print('MISSING SEE', r['t'], bad, file=sys.stderr)
    r['see'] = [next(x['id'] for x in out if x['t'] == s) for s in r['see'] if s in titles]
out.sort(key=lambda r: (ORDER.index(r['c']), r['t'].lower()))
import collections
print(len(out), 'recipes', collections.Counter(r['c'] for r in out), file=sys.stderr)
json.dump({'cats': ORDER, 'recipes': out}, open('site/recipes.json', 'w'), ensure_ascii=False, separators=(',', ':'))
