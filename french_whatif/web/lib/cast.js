// The cast. Same recipe for everyone: sphere head + drawn face + capsule body + ink line.
import { Char, Cat } from './rig.js';

export const DEFS = {
  toi: { id: 'toi', outfit: 'hoodie', hair: 'none', colors: { top: '#1f4fd6', strings: '#5fe3f2', pants: '#2b3a66', shoes: '#ffffff' }, expr: 'deadpan' },
  maman: {
    id: 'maman', outfit: 'blazer', bottom: 'skirt', hair: 'bun', heels: true, nails: true, glasses: '#3a1a2a', earrings: true,
    legLen: 0.7, torsoH: 0.48, R: 0.29, shoulderW: 0.2, legR: 0.05, armLen: 0.27, foreLen: 0.24,
    colors: { top: '#8c1f3f', inner: '#fbfbfb', lapel: '#6e1530', button: '#e8c25a', pants: '#3b3545', legs: '#2d2836', shoes: '#151018', hair: '#4a2a20' },
    face: { lashes: true, lips: '#b0284a', iris: '#5a2a1a', irisLow: '#a0603a' }, expr: 'strict',
  },
  lila: {
    id: 'lila', outfit: 'dress', hair: 'pigtails', scale: 0.72, R: 0.33, legLen: 0.55, torsoH: 0.4,
    colors: { top: '#ffc928', pants: '#ffc928', legs: '#ffffff', shoes: '#e0304a', sole: '#7a1020', hair: '#9a4a22', sleeve: '#ffc928' },
    face: { iris: '#2a5a9c', irisLow: '#6aa6e6', freckles: true }, expr: 'happy',
  },
  sami: { id: 'sami', outfit: 'hoodie', hair: 'spiky', colors: { top: '#f07a22', strings: '#ffffff', pants: '#3a3a44', shoes: '#22c06a', hair: '#3a2214' }, face: { iris: '#5a3a1a', irisLow: '#b07a3a' }, expr: 'smug' },
  prof: {
    id: 'prof', outfit: 'vest', hair: 'bald', glasses: true, legLen: 0.74, torsoH: 0.52, R: 0.3, shoulderW: 0.23, armLen: 0.28, foreLen: 0.25,
    colors: { top: '#b0222e', shirt: '#cfe2ff', sleeve: '#cfe2ff', pants: '#59606e', shoes: '#4a3020', hair: '#9a9aa6' },
    face: { mustache: '#8a8a96' }, expr: 'deadpan',
  },
  garnier: {
    id: 'garnier', outfit: 'blazer', hair: 'combover', legLen: 0.74, torsoH: 0.54, R: 0.31, shoulderW: 0.24, armLen: 0.28, foreLen: 0.25,
    colors: { top: '#5a6170', inner: '#ffffff', lapel: '#474d5a', button: '#2a2a2a', tie: '#d02a2a', pants: '#4a505c', shoes: '#1a1418', hair: '#a8a8a8' },
    expr: 'strict',
  },
  sandrine: {
    id: 'sandrine', outfit: 'cardigan', hair: 'curly', legLen: 0.68, torsoH: 0.46, R: 0.29,
    colors: { top: '#3f9a6a', inner: '#fff3c4', pants: '#2c3550', shoes: '#6a3020', hair: '#d0602c' },
    face: { lashes: true, iris: '#2a6a3a', irisLow: '#6ac27a' }, expr: 'nervous',
  },
  mamie: {
    id: 'mamie', outfit: 'cardigan', hair: 'whitebun', glasses: '#6a3a8a', roundGlasses: true, legLen: 0.62, torsoH: 0.46, R: 0.29,
    colors: { top: '#8a5ab8', inner: '#ffffff', pants: '#5a4a6a', shoes: '#3a2a2a', hair: '#efe9f4' },
    face: { lashes: true, iris: '#5a3a8a' }, expr: 'smug',
  },
  hugo: {
    id: 'hugo', outfit: 'vest', hair: 'short', glasses: true, roundGlasses: true, scale: 0.82, R: 0.32,
    colors: { top: '#e8e0c8', shirt: '#ffffff', sleeve: '#ffffff', pants: '#2a3a5a', shoes: '#1a1a1a', hair: '#c89a50' },
    face: { iris: '#2a6a9a', irisLow: '#7ab0e0' }, expr: 'smug',
  },
  kevin: { id: 'kevin', outfit: 'hoodie', hair: 'spiky', legLen: 0.66, torsoH: 0.48, R: 0.3, shoulderW: 0.22, colors: { top: '#b8262a', strings: '#1a1a1a', pants: '#1c1c24', shoes: '#1a1a1a', hair: '#1a1410' }, face: { iris: '#3a2a1a', irisLow: '#7a5a3a' }, expr: 'smug' },
  petit: { id: 'petit', outfit: 'hoodie', hair: 'short', scale: 0.78, R: 0.34, colors: { top: '#5ab0e0', strings: '#ffffff', pants: '#3a4a6a', shoes: '#e8e8e8', hair: '#c08a40' }, face: { iris: '#2a5a9a', irisLow: '#7ab0e0' }, expr: 'worried' },
  chef: { id: 'chef', outfit: 'vest', hair: 'bald', toque: true, legLen: 0.72, torsoH: 0.56, R: 0.32, shoulderW: 0.25, armLen: 0.27, foreLen: 0.24, colors: { top: '#2c3038', shirt: '#ffffff', sleeve: '#2c3038', pants: '#3a3a44', shoes: '#1a1a1a', hair: '#7a6a5a' }, face: { mustache: '#3a2a1a' }, expr: 'deadpan' },
  vieille: { id: 'vieille', outfit: 'cardigan', hair: 'whitebun', glasses: '#6a5a4a', roundGlasses: true, scale: 0.92, legLen: 0.6, torsoH: 0.46, R: 0.29, colors: { top: '#b89a70', inner: '#ffffff', pants: '#6a5a50', shoes: '#4a3a30', hair: '#e8e4ec' }, face: { lashes: true, iris: '#5a4a3a' }, expr: 'happy' },
  ines: { id: 'ines', outfit: 'hoodie', hair: 'long', colors: { top: '#e85a9a', strings: '#ffffff', pants: '#3a3a5a', shoes: '#ffffff', hair: '#2a1a14' }, face: { lashes: true }, expr: 'happy' },
};

const EXTRA_TOPS = ['#3aa860', '#e0b020', '#6a4ac8', '#20a0b0', '#d04a4a', '#4a6ad8', '#e08030', '#8a8a9a', '#c04a90', '#2a8a5a'];
const EXTRA_HAIR = [['short', '#3a2418'], ['long', '#1a1414'], ['spiky', '#c07a30'], ['curly', '#2a1a10'], ['short', '#d0a040'], ['pigtails', '#5a3018'], ['long', '#b05a2a'], ['none', '#000'], ['short', '#7a4a2a']];
export function extraDef(i, kind = 'kid') {
  const [hair, hc] = EXTRA_HAIR[i % EXTRA_HAIR.length];
  const top = EXTRA_TOPS[(i * 3 + 1) % EXTRA_TOPS.length];
  const adult = kind === 'adult';
  return {
    id: 'x' + kind + i, outfit: adult ? (i % 2 ? 'cardigan' : 'blazer') : 'hoodie', hair,
    legLen: adult ? 0.7 : 0.6, torsoH: adult ? 0.5 : 0.44,
    colors: { top, inner: '#ffffff', strings: '#ffffff', pants: ['#2b3a66', '#3a3a44', '#4a3a2a', '#22303a'][i % 4], shoes: ['#ffffff', '#222', '#c03030', '#2a6ad0'][i % 4], hair: hc },
    face: { lashes: hair === 'long' || hair === 'pigtails', iris: ['#3b2a8c', '#5a3a1a', '#2a5a3a', '#2a4a8c'][i % 4] },
    expr: ['deadpan', 'smug', 'happy', 'suspicious', 'sleepy'][i % 5],
  };
}

export function buildCast() {
  const cast = {};
  for (const [k, d] of Object.entries(DEFS)) cast[k] = new Char(d);
  cast.chat = new Cat();
  cast.chien = new Cat({ dog: true, col: '#b07a44', ear: '#6a4020', snout: '#f0d8b0' });
  return cast;
}
