const GLYPHS = 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghkmnpqrstuvwxyz23456789+/=';

/** The same text as an outsider sees it: same length, same word gaps, stable between builds. Decoration, not real encryption. */
export const cipher = (s: string) => {
  let n = 7 + s.length;
  return s.replace(/\S/g, (c) => { n = (n * 1103515245 + c.charCodeAt(0) + 12345) % 2147483648; return GLYPHS[(n >> 8) % GLYPHS.length]; });
};
export const glyph = () => GLYPHS[Math.floor(Math.random() * GLYPHS.length)];
