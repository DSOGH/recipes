# Filled-in content. A leading "+" marks a line (ingredient, step, tip) or a
# fact (oven/time/yield) that is NOT on the original card: it was inferred
# from the family's similar cards or the standard method for the dish.
# `basis` says where the filled-in parts came from (shown under the recipe).
F = {}

# ---------------- breakfast
F['jg2cie'] = dict(oven='+375°F', time='+25–30 min',
    steps=['+Heat oven to 375°. Press the crescent dough into a greased 12-inch pizza pan or 9×13 pan, sealing the seams.',
           '+Brown the sausage and drain. Spoon over the crust.', '+Sprinkle on the hash browns and cheddar.',
           '+Beat the eggs, milk, salt and pepper; pour over the top.', '+Sprinkle with Parmesan.',
           '+Bake 25–30 minutes, until the eggs are set.'],
    basis='The card has only ingredients. The steps follow the classic crescent-roll breakfast pizza this list matches.', heads=[])
F['qvdjjs'] = dict(steps=['Mix the milk, oil, egg and egg whites.', 'Add the flour, baking powder, sugar and salt.',
    '+Stir just until combined (a few lumps are fine).', '+Pour 1/4 cup at a time onto a hot greased griddle. Flip when bubbles form and the edges look dry; cook until golden.'],
    basis='Cooking steps are the standard pancake method.', heads=['A few amounts on the card are written over earlier numbers.'])
F['z85f2i'] = dict(steps=['Mix everything except the egg whites.', 'Fold in the stiffly beaten egg whites.', '+Bake in a hot greased waffle iron until golden.'])

# ---------------- breads
F['h8hswc'] = dict(steps=[
    '+Mix the almond flour, xanthan gum, flax, Swerve, coconut, protein powder and yeast.',
    '+Beat in the eggs and vanilla until smooth.', '+Spread in a greased loaf pan and let rise in a warm spot 30–45 minutes.',
    'Do not overproof the dough.', 'Bake at 375° for 25–30 minutes, until golden brown.',
    'Take out of the pan within 1–2 minutes and lay on its side to cool. Cool completely before cutting.',
    'For cinnamon bread: add 1/2 cup sugar and 1 tsp cinnamon to the dry ingredients. Mix 1/3 cup sugar, 1/3 cup brown sugar and 2 tsp cinnamon and swirl it into the dough.'],
    basis='Mixing and rising steps follow typical almond-flour yeast bread.', heads=['The card doesn\u2019t say what kind of coconut or protein powder.'])
F['b19pvm'] = dict(steps=['Mix all the bread ingredients together; stir in chocolate chips if using.', 'Pour into a greased Bundt or loaf pan.',
    'Bake at 350° for 55–65 minutes (or at 375° for 40–45 minutes in a Bundt pan).', '+Cool 15 minutes, then turn out of the pan.',
    '+For the frosting, beat the butter and cream cheese until smooth, then the powdered sugar and vanilla. Frost once cool.'])
F['x1x4e7'] = dict(t='Homemade White Bread', yld='+2 loaves', oven='425°F',
    ing=['1/2 cup warm water', '2 pkg yeast', '1 3/4 cups lukewarm milk (scalded, then cooled)', '7 cups flour (or 6)', '3 tbsp sugar', '1 tbsp salt', '2 tbsp soft shortening'],
    steps=['+Dissolve the yeast in the warm water.', '+Stir in the milk, sugar, salt, shortening and 3 1/2 cups of the flour; beat until smooth.',
           '+Mix in enough of the remaining flour to make a dough that\u2019s easy to handle.',
           '+Knead on a floured surface until smooth and elastic, about 10 minutes.',
           '+Place in a greased bowl, cover and let rise until doubled, about 1 hour.',
           '+Punch down, divide in half and shape into 2 loaves. Place in greased loaf pans and let rise until doubled, about 45 minutes.',
           'Bake at 425° for 25–30 minutes.', '+Remove from the pans and cool on a rack.'],
    tips=['The card also says 350° for 30 minutes \u2014 likely for rolls or a lower, slower bake.'],
    basis='This ingredient list matches the classic American white bread, so the method is that recipe\u2019s.',
    heads=['The milk line is scribbled over, and the flour says 7 cups with \u201c6\u201d written under it.'])
F['pyj2xe'] = dict(oven='Griddle 450°F', steps=['Rice the potatoes, measure, and cool them.',
    '+While still warm, mix in the Crisco, sugar and salt. Chill completely (overnight is best).',
    '+Mix in the flour (or potato flakes if sticky) and form into balls the size of an egg.',
    '+Roll each ball paper-thin on a floured cloth with a cloth-covered rolling pin.',
    '+Cook on a 450° griddle about 1 minute per side, until brown spots appear.',
    'Stack the cooked lefse between towels, then lay them out singly on the counter until cool. Freeze.'],
    basis='The middle steps (mixing, rolling, cooking) are the traditional lefse method.', heads=[])
F['0ycfnc'] = dict(steps=['Mix yeast and water and let stand a little bit.',
    'Mix half of the flour with the yeast, sugar, salt and oil, then the rest of the flour (save 1/2 cup to knead in).',
    'Knead well. You may not need all the flour.', 'Let sit at least 1 hour in a warm place before rolling (covered). It can sit all day if needed.',
    '+Stir the sauce ingredients together.', '+Roll out the dough onto a greased pan, spread with sauce and add your toppings.',
    'Bake at 375° for 20–25 minutes.'])

# ---------------- appetizers
F['1drabg'] = dict(steps=['Mix the mayonnaise, sour cream, seasoned salt, parsley and dill weed.', 'Shake in garlic salt to taste and stir well.',
    '+Chill at least 1 hour so the flavors blend. Serve with vegetables or chips.'])

# ---------------- cookies
F['y1174v'] = dict(time='+8–10 min', steps=['+Cream the butter and sugar; beat in the eggs and vanilla, then the baking powder.',
    'Mix in 3 cups of the flour.', 'Use the 4th cup of flour on the board to roll out the cookies.',
    '+Cut into shapes and bake at 350° for 8–10 minutes, until the edges are just golden.'],
    basis='Bake time and mixing order are standard for rolled sugar cookies.', heads=[])
F['ls4sdo'] = dict(steps=['+Cream the butter and sugar; beat in the eggs, Choco-Bake (or cocoa) and vanilla.',
    '+Stir in the flour, baking soda, salt and nuts.', 'Drop onto an ungreased pan.', 'Bake at 350° for 6–8 minutes.',
    'Cool 1 minute, then move to a wire rack.'], heads=[])
F['jyfwzr'] = dict(steps=['Mix the oil, melted chocolate and sugar well.', 'Add the eggs one at a time, then the vanilla.',
    '+Stir in the flour, baking powder and salt.', 'Chill overnight.', 'Roll into balls and roll in powdered sugar.',
    'Bake at 350° on a greased pan for 10 minutes.'])
F['vlpqgt'] = dict(steps=['+Cream the sugar and butter; beat in the egg and vanilla.', '+Stir in the flour, cocoa and baking soda, then the mini chips.',
    '+Drop by rounded teaspoon onto an ungreased cookie sheet.', 'Bake at 375° for 8–11 minutes.'], heads=[])
F['nph8ua'] = dict(steps=['In a large bowl, cream the butter and sugar until light and fluffy.', 'Beat in the eggs, lemon peel, lemon juice and vanilla.',
    'Combine the flour and salt and add gradually to the creamed mixture.', '+Press through a cookie press onto ungreased cookie sheets.',
    'Bake at 400° for 8–10 minutes.'])
F['miq7sy'] = dict(oven='+350°F', time='+10–12 min', steps=['Cream the sugars and shortening in a mixer bowl at medium speed until well blended.',
    'Beat in the eggs and vanilla.', '+Sift the flour with the baking soda and salt and stir in, then the oatmeal and the drained raisins.',
    '+Drop by teaspoon onto a greased cookie sheet.', '+Bake at 350° for 10–12 minutes, until golden at the edges.'],
    basis='Bake temperature matches Grandma Nelson\u2019s Ginger Cookies; the time is typical for oatmeal cookies.',
    heads=['The last three ingredients were on a loose card back and most likely belong here.'])
F['ejsp2o'] = dict(oven='+350°F', time='+10–12 min', steps=['+Cream the Crisco and sugar; beat in the egg and molasses.',
    '+Stir the baking soda into the hot water.', '+Sift the flour with the spices and salt. Add to the creamed mixture alternately with the hot water.',
    '+Stir in the raisins.', '+Drop by tablespoon onto a greased cookie sheet.', '+Bake at 350° for 10–12 minutes.'],
    basis='The card has only ingredients; this is the usual method for soft molasses cookies.', heads=[])
F['4okhhz'] = dict(steps=['Cream the butter and powdered sugar.', '+Mix in the egg, almond, vanilla, salt and flour.', 'Chill.',
    'Roll out.', '+Cut into shapes.', 'Bake at 375° for 10 minutes.'])
F['5cz990'] = dict(steps=['Cream together the sugar and butter.', '+Beat in the eggs and flavoring.', '+Stir in the flour, baking powder and salt.',
    'Chill and roll out.', '+Cut into shapes.', 'Bake at 350° for 5–8 minutes.'], heads=[])
F['dvvwf5'] = dict(time='+10–12 min', steps=['+Cream the butter and powdered sugar; mix in the salt, vanilla and flour.',
    'Roll into balls.', 'Put a hole in the center with your pinky.', '+Bake at 350° for 10–12 minutes, until set but not brown.',
    '+For the filling, beat the powdered sugar with a little soft butter and enough milk to make it spreadable. Add the flavoring and food coloring.',
    '+Fill the centers of the cooled cookies.'], basis='Bake time and filling method are standard for thumbprint cookies.',
    heads=[])
F['bhmm8z'] = dict(oven='+400°F', time='+8–10 min', steps=['Cream the butter and sugar.', 'Add the yolks and cream.', 'Fold in the flour; add the extract.',
    'Put the dough in a cookie press. Use a quick stroke of the trigger, turn slightly and lift.',
    '+Bake on ungreased cookie sheets at 400° for 8–10 minutes, until the edges just start to brown.'],
    basis='Baking temperature and time come from the family\u2019s Lemon Butter Spritz card.', heads=[])
F['urqsya'] = dict(steps=['Spread creamy peanut butter on a cracker and press another cracker on top, like a sandwich.',
    '+Melt the almond bark in the microwave, stirring every 30 seconds.', 'Dip in the melted almond bark, one side at a time.', 'Let drip on a rack.'])

# ---------------- cakes & bars
F['q6d6tx'] = dict(oven='+350°F', time='+35–40 min', steps=['+Heat oven to 350°. Grease a 9×13 pan.',
    '+Cream the sugar and butter; beat in the eggs, mashed bananas and vanilla.', '+Stir the flour, baking soda and baking powder together.',
    '+Add to the creamed mixture alternately with the sour milk.', '+Spread in the pan and bake 35–40 minutes, until a toothpick comes out clean.'],
    basis='The directions were on the card back. This is the standard method for banana cake with these amounts.', heads=[])
F['jrqwjg'] = dict(steps=['Beat the sugar, eggs and oil in a large bowl.', 'Add the flour, baking soda, cinnamon, salt and carrots.',
    '+Spread in two greased 9×13 pans or a jelly roll pan.', 'Bake at 350° for 25 minutes.',
    '+Beat the frosting ingredients until smooth and spread over the cooled bars.'])
F['b9fxie'] = dict(oven='+350°F', time='+35–40 min', steps=['+Heat oven to 350°. Grease and flour two 10-inch pans (use a gluten-free flour).',
    '+Whisk the sugar, flour, cocoa, baking powder, baking soda, xanthan gum and salt.', '+Beat in the milk, eggs, vanilla and oil for 2 minutes.',
    '+Stir in the boiling water (the batter will be thin).', '+Divide between the pans and bake 35–40 minutes, until a toothpick comes out clean.'],
    basis='Steps follow the usual boiling-water chocolate cake this formula is based on.',
    heads=['Baking powder, soda and vanilla amounts are hard to read on the card.'])
F['cj3is5'] = dict(oven='+350°F', time='+30–35 min', steps=['Melt the butter and chocolate. Cool.',
    'Mix the rest of the ingredients together and add the chocolate mixture. Don\u2019t overbeat!',
    '+Pour into a greased and floured 9×13 pan.', '+Bake at 350° for 30–35 minutes, until a toothpick comes out clean.'],
    basis='Pan and bake time are typical for a buttermilk chocolate cake this size.', heads=[])
F['ttpfze'] = dict(steps=['Beat the eggs, sugar, oil and pumpkin together.', '+Stir in the remaining ingredients.',
    '+Spread in a greased 15×10-inch jelly roll pan.', 'Bake at 350° for 25–30 minutes.',
    '+Frost with cream cheese frosting if you like (see Carrot Bars).'], see=['Carrot Bars'], heads=[])
F['pmig08'] = dict(tips=['+Red velvet is traditionally frosted with a cooked flour frosting like the Cooked Butter Cream Frosting card.'],
    see=['Cooked Butter Cream Frosting'], heads=['The card says \u201c(over),\u201d so the frosting may have been on the back.'])
F['anq8f7'] = dict(steps=['+Cook the sugar, butter, evaporated milk and egg yolks over medium heat, stirring, until thick (about 12 minutes).',
    '+Remove from heat; stir in the vanilla, coconut and pecans.', '+Cool until thick enough to spread.'],
    basis='The sheet has only ingredients; these are the standard steps for German chocolate frosting.', heads=[])
F['u6ovld'] = dict(steps=['Melt the stick of butter; add the brown sugar and milk.', 'Let it boil 2 minutes.', 'Add the peanut butter and vanilla.',
    'Add the powdered sugar.', '+Beat until smooth, spread in a buttered 8×8 pan and let set before cutting.'])
F['qwu3is'] = dict(steps=['Dissolve the Jell-O in the hot water.', 'Add the strawberries and stir to separate.',
    'When the Jell-O is ready to set, add the whipped cream and sugar.', 'Tear up the cake into bite-size pieces.',
    'Put half the cake in the bottom of a 9×13 pan, then half the strawberry mixture; repeat.', '+Chill until set, about 3 hours.'])

# ---------------- pies
F['gryw46'] = dict(time='+Chill 3+ hours', steps=['Cream the butter and sugar.', 'Stir in the chocolate.', 'Add the eggs one at a time, beating 5 minutes after each.',
    'Fold in the whipped topping.', 'Pour into the baked pie shell.', '+Chill until firm, at least 3 hours.'], heads=[])
F['6f5ncu'] = dict(steps=['Mix the flour, salt and lard.', '+Sprinkle in the water a little at a time, tossing with a fork, and form into a ball.',
    '+Roll out on a floured surface about 2 inches wider than the pie plate and ease it in.',
    '+For a baked shell, prick all over and bake at 450° for 10–12 minutes, until golden.'],
    basis='Rolling and baking steps come from the family\u2019s Pastry for Single-Crust Pie card.', heads=[])

# ---------------- mains
F['y4gnir'] = dict(steps=['Dissolve the yeast in the warm water.', 'Add the warm milk, sugar, shortening, egg and salt.',
    'Add 2 cups flour and mix until smooth, then enough of the rest to make a smooth dough.', 'Knead on a floured board until smooth and elastic.',
    'Place in a greased bowl and let rise until doubled, about 30 minutes.', '+Meanwhile, brown the beef and onion, drain, and stir in the tomato sauce.',
    'Divide the dough into 14 pieces and roll each into a 5-inch circle.', 'Fill each with 2 pieces of cheese and 3 tbsp of the beef mixture.',
    '+Pinch the edges closed and place seam-side down on a greased baking sheet.', 'Bake at 400° for 8–12 minutes.'], heads=[])
F['sp4f6r'] = dict(ing=['1 lb beef', '1 pkg baby bella mushrooms', '1 (24-oz) carton beef broth', '+3 stalks celery, sliced', '+1 can bean sprouts, drained',
    '+1/4 cup soy sauce', '+3 tbsp cornstarch', '+Cooked rice or chow mein noodles, for serving'],
    steps=['+Brown the beef (cut in thin strips) in a large pot.', '+Add the mushrooms, broth, celery and soy sauce.',
           'Cook 1½–2 hours.', '+Add the bean sprouts for the last 10 minutes.', 'Thicken with cornstarch mixed with water.', '+Serve over rice or chow mein noodles.'],
    basis='Amounts for celery, sprouts, soy sauce and cornstarch are typical for this size batch.', heads=[])
F['jj38ma'] = dict(steps=['Preheat oven to 425°.', 'Bake the pastry shell for 5 minutes.', 'Brown the hamburger and onion. Drain.', 'Add the seasonings.',
    'Beat the eggs and milk.', 'Stir in the hamburger, 2 oz pepperoni and 1 cup cheese.', 'Pour into the pastry shell.',
    'Bake 20 minutes, or until a knife comes out clean.', '+Spread with the pizza sauce.', 'Garnish with the remaining pepperoni and cheese.', 'Bake until melted.'],
    heads=['The card lists pizza sauce but never says when to use it.'])
F['tid7ss'] = dict(steps=['+Brown the hamburger and drain.', '+Mix everything in a 2-quart dish.', 'Bake at 350° for 1 hour.', 'Stir once halfway through.'], heads=[])
F['h3grsw'] = dict(tips=['+Serve over egg noodles, rice or mashed potatoes.'])
F['i5otin'] = dict(ing=['1/2 lb lasagna noodles', '1 lb hamburger', '+1 small onion, chopped', '1 large jar pasta sauce', '1/2 tsp oregano',
    '1 container cottage cheese', '1 large bag mozzarella', '1 pkg fresh Parmesan'],
    steps=['+Cook the noodles and drain.', 'Brown the hamburger with the raw onion; add the sauce and oregano.',
           'Make 2 layers: noodles, cottage cheese, mozzarella, sauce; repeat.', '+Sprinkle the Parmesan on top.',
           'Bake at 400° for 30 minutes, or until hot all the way through.'], heads=['The noodle amount is hard to read.'])
F['uo67lq'] = dict(steps=['+Brown the beef with the onion and drain. Stir in the chili powder.',
    '+Mix in the raw rice, tomatoes (with their juice) and beans. Put in a covered 2-quart baking dish.',
    'Bake at 375° for 45–50 minutes.', 'Add the cheese for the last 15 minutes.'],
    tips=['+If it looks dry, add 1/2 cup water before baking. Keep it covered until the cheese goes on so the rice cooks.'], heads=[])
F['gujzr9'] = dict(steps=['+Mix the meatloaf ingredients and shape into a loaf in a baking pan.', '+Stir the topping together and spread over the loaf.',
    'Bake at 365° for 75 minutes.', 'Drain and let stand.'])
F['c5ppan'] = dict(steps=['+Brown the hamburger with the onion flakes; drain.', '+Cook the noodles until just tender; drain.',
    '+Blend the tomatoes and mix with the sugar, vinegar, Worcestershire and onion salt.', '+Combine everything in a 2-quart dish.',
    'Bake covered at 350° for 30 minutes.'], heads=[])
F['999ji0'] = dict(steps=['Sauté the onion, mushrooms and celery in the butter.', '+Mix everything together in a 3-quart casserole.',
    'Bake covered at 350° for 45 minutes, then uncover and bake 15 minutes more.'])
F['03zwtb'] = dict(steps=['+Brown the beef with the onion and drain (optional, but most cooks do).', 'Mix all together in a covered baking dish.',
    'Bake covered at 350° for 45 minutes, then uncover and bake 15 minutes more.'],
    heads=['The baking directions are on an unlabeled yellow slip that may belong to this recipe or to Wild Rice Hot Dish.'])
F['fayq98'] = dict(ing=['1 box chicken Stove Top stuffing', '4 cups cubed cooked chicken', '2 cans cream of chicken soup', '+1 tbsp minced onion',
    '1 large can evaporated milk (fat free)', '1/2 cup melted butter', '+1 cup grated cheddar cheese'],
    steps=['Mix the stuffing with the butter.', '+Put half in the bottom of a 9×13 pan.', 'Mix the other ingredients together and pour on top of the stuffing.',
           'Sprinkle on the grated cheese, then the remaining stuffing.', 'Bake at 325° for 30–35 minutes.'], heads=[])
F['yr1166'] = dict(ing=['4 boneless chicken breasts', '+4 tbsp butter, melted', '+1 sleeve Ritz crackers, crushed', '+1/2 cup grated Parmesan',
    '1 jar spaghetti sauce', '+1 cup shredded mozzarella', '+8 oz spaghetti noodles'], heads=[])
F['rl4f0t'] = dict(ing=['2/3 cup uncooked wild rice', '2 lb large shrimp, peeled and deveined', '6 cloves garlic, minced', '1/4 cup chopped fresh parsley',
    '2 tsp grated lemon peel', '2 tbsp lemon juice', 'Lemon wedges', '+1/2 cup butter', '+1/2 tsp salt'], heads=[])
F['nsio8a'] = dict(steps=['Brown the hamburger and onion. Season with salt and pepper.', 'Drain the fat.',
    'Add the rest of the ingredients and simmer several hours.', '+Serve on buns.'])
F['me3hiq'] = dict(steps=['Brown the stew meat.', 'Add a little water and cook 20 minutes in the pressure cooker, until tender.',
    'Add the potatoes, onion, carrots and a little more water.', '+Pressure cook 5 more minutes, until the vegetables are tender.',
    'Season with salt and pepper.'])

# ---------------- salads, sides, soups
F['kjqymx'] = dict(steps=['+Combine the broccoli, bacon, raisins, sunflower seeds and onion.', '+Whisk the dressing and toss with the salad.',
    '+Chill at least 1 hour before serving.'], basis='The card has no directions; this is how this classic salad is made.')
F['y0dk0h'] = dict(oven='+350°F', time='+30–40 min', steps=['+Brown the sausage and drain.', '+Cook the onion and celery in the butter until soft.',
    '+Toss with the bread cubes, sausage, salt, pepper and seasoning.', '+Drizzle in broth until just moist (use less for drier stuffing).',
    '+Bake covered at 350° for 30 minutes, then uncover 10 minutes to crisp the top \u2014 or use it to stuff the bird.'],
    basis='The card has only ingredients; these are the usual steps for sausage bread stuffing.', heads=['Butter may be 1/3 cup instead of 2/3.'])
F['usagt5'] = dict(steps=['Grease the crock pot.', '+Mix everything in the crock pot.', 'Cook on high 1 hour, then low 2 hours \u2014 or on low 3½–4 hours.'], heads=[])
F['jmfvwh'] = dict(steps=['Rinse the rice well and low-boil until tender. Drain any remaining water.',
    'In a heavy pot, melt the butter. Add the onion and mushrooms and sauté 5 minutes, until the onions are transparent.',
    'Add the broccoli, carrots and chicken broth. Simmer until the vegetables are tender.',
    'Blend all, half, or none of the vegetables, as you like.', '+Whisk the flour into the cream until smooth, stir it in, and cook until thickened.',
    'Add the chicken and wild rice. Season with salt and pepper.'], heads=[])
F['baed33'] = dict(ing=['+1/4 cup butter or margarine', '+1/3 cup all-purpose flour', '+1 cup milk', '+1 cup light cream', '3 cups chicken broth',
    '1 1/2 cups finely chopped cooked chicken', 'Dash of pepper'],
    basis='The card\u2019s fractions for butter, flour, milk and cream were too small to read; these amounts are typical for this soup.', heads=[])
F['34xxht'] = dict(steps=['+Brown the hamburger with the onion and drain.', '+Stir in everything else.', 'Simmer 45 minutes.',
    'Top with cheddar cheese and serve with tortilla chips.'], heads=[])
F['dr0bxf'] = dict()
F['1gw1qs'] = dict(steps=['+Combine the sugar, corn syrup, milk, shortening, chocolate and salt in a saucepan.', 'Stir over low heat until the chocolate and shortening melt.', 'Bring to a rolling boil, stirring constantly.', 'Boil 1 minute.', 'Remove from heat and beat until lukewarm.', 'Stir in 1 tsp vanilla.'])

# remove stale "heads" where the gap is now filled
for k in ['jg2cie', 'ejsp2o', 'q6d6tx', 'bhmm8z']:
    F.setdefault(k, {})['heads'] = F[k].get('heads', [])
