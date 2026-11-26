// Harmony audit for a mock-up built from assets/mockup-kit.html.
// Run in the browser pane on the open mock-up (javascript tool), paste the whole file.
// Reports: (1) spacing, font sizes and line heights off the house scale,
//          (2) distinct left edges per frame (aim for 3 or fewer, see composition.md rule 1).
// It checks numbers, not taste: still look at the grid overlay and do the squint test.
(() => {
  const SPACE = new Set([0, 4, 8, 12, 16, 24, 32, 48]);
  const FONT = new Set([12, 14, 16, 20, 24, 28]);
  const LINE = new Set([16, 20, 24, 28, 32, 36]);
  const BOX = ['marginTop', 'marginBottom', 'marginLeft', 'marginRight',
    'paddingTop', 'paddingBottom', 'paddingLeft', 'paddingRight', 'rowGap', 'columnGap'];
  const hasText = el => [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
  const label = el => (typeof el.className === 'string' && el.className) ? '.' + el.className.split(' ')[0] : el.tagName.toLowerCase();
  const frames = [...document.querySelectorAll('.frame-wide, .frame-compact')];
  const offScale = new Set();
  const edges = {};
  frames.forEach((f, i) => {
    const name = (f.classList.contains('frame-wide') ? 'wide' : 'compact') + '#' + (i + 1);
    const zoom = parseFloat(getComputedStyle(f).zoom) || 1;
    const fx = f.getBoundingClientRect().left;
    const lefts = new Set();
    f.querySelectorAll('*').forEach(el => {
      const cs = getComputedStyle(el);
      BOX.forEach(p => {
        const v = Math.abs(Math.round(parseFloat(cs[p])));
        if (!isNaN(v) && !SPACE.has(v)) offScale.add(`${name} ${label(el)} ${p}=${cs[p]}`);
      });
      if (hasText(el)) {
        const fs = Math.round(parseFloat(cs.fontSize));
        if (!FONT.has(fs)) offScale.add(`${name} ${label(el)} font-size=${cs.fontSize}`);
        const lh = Math.round(parseFloat(cs.lineHeight));
        if (!isNaN(lh) && !LINE.has(lh) && !el.matches('button, input, select, textarea'))
          offScale.add(`${name} ${label(el)} line-height=${cs.lineHeight}`);
        // Keylines: only left-aligned text blocks, not controls, pills or right-aligned values.
        const leftAligned = ['left', 'start'].includes(cs.textAlign) && ['block', 'flex', 'grid'].includes(cs.display);
        const isControl = el.closest('button, input, select, textarea, .pa-chip, .pa-badge, .pa-tab, .pa-mark, .pa-avatar, .pa-row-end');
        if (leftAligned && !isControl) lefts.add(Math.round((el.getBoundingClientRect().left - fx) / zoom));
      }
    });
    edges[name] = [...lefts].sort((a, b) => a - b);
  });
  return {
    offScale: [...offScale],
    textLeftEdges: edges,
    note: 'offScale should be empty. textLeftEdges lists every x where text starts (frame px); group them into keylines and question any stragglers 1-6 px from another edge.'
  };
})();
