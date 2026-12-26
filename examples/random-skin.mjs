// Print a random skin with its price, edition and bundles. Needs Node.js 18 or newer.
//
//   node random-skin.mjs          any weapon
//   node random-skin.mjs Vandal   one weapon

const API = 'https://data.vinfo-api.com';
const VP = '85ad13f7-3d1b-5128-9eb2-7cd8ee0b5741'; // VALORANT Points

const params = new URLSearchParams({ with: 'price', include: 'tier,bundles', sort: 'random', limit: '1' });
if (process.argv[2]) params.set('weapon', process.argv[2]);

const res = await fetch(`${API}/weaponSkins?${params}`);
const { data, error } = await res.json();
if (error) throw new Error(error);
if (!data.length) throw new Error('Nothing found');

const [skin] = data;
console.log(skin.name);
console.log(`Price:   ${skin.price[VP]} VP`);
console.log(`Edition: ${skin.tier?.name ?? 'none'}`);
console.log(`Bundles: ${skin.bundles?.map((b) => b.name).join(', ') || 'none'}`);
console.log(`Image:   ${skin.displayIcon}`);
