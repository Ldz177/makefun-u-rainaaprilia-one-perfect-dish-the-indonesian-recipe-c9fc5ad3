"""One Perfect Dish: Rendang Daging Sapi (Slow-Braised Beef Rendang).

Running this program prints one complete, cookable Indonesian recipe to
stdout and writes the same text to ``entry.txt`` inside the directory named
by the MAKEFUN_OUTPUT_DIR environment variable (default ``/output``).

Standard library only. No files are read, no network, no randomness, no
clock: the output is byte-identical on every run.
"""

import os
import sys

RECIPE = """Rendang Daging Sapi
===================
Slow-Braised Beef Rendang — the Dish That Fills the House With Spice

There is a moment, about three hours into a rendang, when the coconut milk
has gone from pale and soupy to dark, oily and intensely fragrant, and the
beef — which started out tough and stubborn — suddenly gives way under a
spoon. That moment is why this dish was voted one of the most delicious
foods in the world, and why every Indonesian family has its own version.
This is the Minangkabau classic from West Sumatra: beef slow-braised in
coconut milk and a freshly ground spice paste (bumbu) until the sauce
reduces to a dark, caramelised coating that clings to every piece. The
first bite is rich and almost sweet from the coconut and palm sugar, then
the chillies and ginger build a slow, warm heat, and then the lime leaf
lifts it all back up. Minangkabau cooks made rendang this way for a
reason beyond flavour: the long cook and the dry, oily finish meant the
meat kept for days without refrigeration, which is why it travelled so
well. It is not a quick dinner. It is a Sunday-afternoon project, and the
payoff is a pot of beef so tender and so deeply spiced that you will be
scraping the pan clean with warm rice.

Serves: 4, with rice (generously — and it tastes even better the next day)
Total time: 3 hours 45 minutes
  Prep: 30 minutes (spice paste and beef)
  Cooking: 3 hours 15 minutes (mostly hands-off simmering)

Ingredients
-----------

The spice paste (bumbu)
  - 6 large shallots, about 150 g / 5 oz, peeled and roughly chopped
  - 5 cloves garlic, peeled
  - 4 cm / 1 1/2 inches fresh ginger, peeled and sliced
  - 4 cm / 1 1/2 inches fresh galangal (lengkuas), peeled and sliced
  - 3 cm / 1 1/4 inches fresh turmeric (kunyit), peeled
    (or 1 teaspoon ground turmeric)
  - 4 large red chillies, deseeded for mild heat, seeds kept in for hot
    (about 60 g / 2 oz)
  - 3 candlenuts (kemiri) — or 3 macadamia nuts as a substitute
  - 1 tablespoon coriander seeds, toasted
  - 1 teaspoon cumin seeds, toasted
  - 1/2 teaspoon white peppercorns
  - 2 tablespoons neutral oil (for blending)

Beef and braising liquid
  - 800 g / 1 3/4 lb beef chuck or shin, cut into 4 cm / 1 1/2-inch cubes
    (do not trim all the fat — it melts into the sauce)
  - 400 ml / 1 2/3 cups full-fat coconut milk (santan), from a can,
    well shaken
  - 250 ml / 1 cup water
  - 2 stalks lemongrass (serai), bruised with the back of a knife and
    tied in a knot
  - 3 kaffir lime leaves (daun jeruk), torn in half
  - 1 turmeric leaf (daun kunyit), rolled and tied in a knot
    (if you can find one; otherwise add 1 extra kaffir lime leaf)
  - 2 cm / 3/4-inch piece of cinnamon bark (kayu manis)
  - 3 whole cloves
  - 2 star anise
  - 1 tablespoon tamarind paste (asam jawa), dissolved in
    2 tablespoons warm water
  - 1 tablespoon palm sugar (gula merah), grated
    (or dark brown sugar)
  - 1 1/2 teaspoons fine sea salt, plus more to taste
  - 100 g / 3 1/2 oz toasted grated coconut (kerisik), optional but
    traditional — see Tips

Equipment
---------
  - Blender or food processor (a pestle and mortar works too, and is
    traditional)
  - Heavy-based pot or Dutch oven with a lid (at least 4 litres / 4 quarts)
  - Wooden spoon
  - Small dry frying pan (for toasting spices and coconut)

Method
------

1. Toast the dry spices.
   Put the coriander seeds, cumin seeds and white peppercorns in a small
   dry frying pan over medium heat. Shake the pan for 1-2 minutes until
   they smell warm and nutty and the coriander has darkened one shade.
   Tip them straight into the blender — if they sit in the hot pan they
   will burn and turn bitter.

2. Blend the bumbu.
   Add the shallots, garlic, ginger, galangal, turmeric, chillies,
   candlenuts and the toasted spices to the blender with the 2 tablespoons
   of oil. Blend, scraping down the sides, until you have a smooth, thick
   paste the colour of rust. It should take 2-3 minutes; add a splash of
   water only if the blades will not catch. Taste a tiny bit on your
   fingertip — it should be hot, fragrant and slightly sweet from the
   shallots. This paste is the whole soul of the dish.

3. Fry the paste until it splits.
   Heat the heavy pot over medium heat, add the paste with a splash of
   oil if it looks dry, and fry, stirring constantly, for 6-8 minutes.
   You are looking for two signs: the raw, sharp smell of onion and
   garlic softens into something sweet and roasted, and the paste darkens
   and the oil begins to separate at the edges — little orange beads
   appearing around the sides. This step is not optional: unfried paste
   tastes raw and flat.

4. Add the beef and coat it.
   Turn the heat up to medium-high, add the beef cubes, and stir for
   3-4 minutes until every piece is coated in paste and the outside of
   the meat has lost its pink colour. The pot will smell extraordinary
   at this point. This is a good moment.

5. Pour in the coconut milk and aromatics.
   Add the coconut milk, water, lemongrass, kaffir lime leaves, turmeric
   leaf, cinnamon, cloves and star anise. Stir well, scraping the bottom
   so nothing sticks. Bring to a gentle boil — you want lazy bubbles
   breaking the surface, not a rolling boil, or the coconut milk may
   split. Add the tamarind water, palm sugar and salt.

6. Simmer, low and slow, for 2 1/2 hours.
   Turn the heat down to the lowest setting that keeps the pot at a bare
   simmer, put the lid on ajar (leave a 2 cm / 3/4-inch gap so steam
   escapes), and cook for 2 1/2 hours, stirring every 20 minutes and
   scraping the bottom. The sauce will slowly change: pale and soupy at
   first, then creamy, then gradually darker and thicker. After about
   90 minutes the beef should yield to a fork but still hold its shape;
   by the two-hour mark you should see the first beads of oil appearing
   at the edges of the pot — the sign the coconut milk is starting to
   reduce properly. If the beef is still tough, it simply needs more
   time, not more heat.

7. Reduce to a dark, dry rendang.
   For the last 30-40 minutes, take the lid off completely and raise the
   heat to medium-low. Now stir every 5 minutes — the sauce is thickening
   fast and will catch and burn if you walk away. You are watching for
   the final transformation: the sauce goes from a gravy to a dark brown,
   almost black, oily coating that clings to the beef, and the oil
   separates and glistens on the surface. When you drag the spoon across
   the bottom of the pot, it should leave a clean trail that fills in
   slowly. The beef should be dark mahogany, tender enough to pull apart
   with two forks, and the pan almost dry. Taste and adjust: more salt
   if it tastes flat, a pinch more palm sugar if the tamarind is too sharp.

8. Rest before serving.
   Take the pot off the heat, fish out the lemongrass, turmeric leaf and
   cinnamon, and let the rendang rest, lid on, for 10 minutes. The
   flavours settle and the sauce thickens a little more as it cools.

Tips — the three places this can go wrong
------------------------------------------
1. Do not rush the simmer. Rendang is done when the sauce is dark and
   dry, not when the clock says so. If after 2 1/2 hours the sauce is
   still pale and soupy, keep going — another 30 minutes of gentle
   simmering will not hurt the beef, but impatience will leave you with
   a bland beef curry instead of a rendang.
2. Do not let it catch in the final reduce. Once the sauce thickens, the
   sugars in the coconut milk and palm sugar burn fast. Stay at the stove,
   stir often, and if you smell even a hint of scorching, lift the pot
   off the heat and stir for a minute before continuing.
3. Use full-fat coconut milk, and do not skip the kerisik. Light coconut
   milk never reduces into that dark, oily finish. Kerisik (toasted
   grated coconut, pounded to an oily paste) is the traditional thickener:
   dry-fry 100 g desiccated coconut in a pan over medium heat, stirring
   constantly, until deep golden brown (about 8 minutes), then pound or
   blitz it until it turns into a dark, oily crumble. Stir it in during
   the last hour — it gives the sauce its signature richness and helps it
   cling.

To serve
--------
Spoon the rendang onto warm steamed jasmine rice with a little of the
dark, oily sauce over the top. The classic accompaniments are simple: a
pile of plain rice, a few slices of cucumber for coolness, and a spoonful
of sambal if you like heat. In West Sumatra it is also served with sayur
nangka (young jackfruit curry) and boiled cassava leaves, but rice and
cucumber are all you truly need.

Storage
-------
Rendang keeps beautifully. Refrigerate in a sealed container for up to
5 days — the flavours deepen overnight, so it is genuinely better on day
two. Freeze for up to 3 months. Reheat gently in a covered pan over low
heat with a splash of water; do not microwave it on high, or the beef
will toughen.
"""


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(entry_path, 0o644)
    sys.stdout.write(RECIPE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
