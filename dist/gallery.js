(() => {
  const grid = document.getElementById('gallery-grid');
  const filters = document.getElementById('gallery-filters');
  const status = document.getElementById('gallery-status');
  const more = document.getElementById('gallery-more');
  const sentinel = document.getElementById('gallery-sentinel');
  const viewer = document.getElementById('gallery-viewer');
  const largeImage = document.getElementById('gallery-viewer-image');
  const viewerTitle = document.getElementById('gallery-viewer-title');
  const credit = document.getElementById('gallery-viewer-credit');
  const projectLink = document.getElementById('gallery-viewer-project');
  const previous = document.getElementById('viewer-prev');
  const next = document.getElementById('viewer-next');
  const batchSize = 12;
  let items = [];
  let filtered = [];
  let visible = 0;
  let current = 0;
  let gridWidth = -1;

  function sizeTiles() {
    const style = getComputedStyle(grid);
    const rowSize = parseFloat(style.gridAutoRows);
    const gap = parseFloat(style.rowGap);
    for (const tile of grid.children) {
      const height = tile.firstElementChild.getBoundingClientRect().height;
      const span = Math.ceil((height + gap) / (rowSize + gap));
      tile.style.gridRowEnd = `span ${Math.max(1, span)}`;
    }
  }

  function openImage(index) {
    const item = filtered[index];
    current = index;
    largeImage.src = item.src;
    largeImage.alt = item.alt;
    viewerTitle.textContent = item.title;
    credit.replaceChildren();
    if (item.creditHref && item.credit) {
      const link = document.createElement('a');
      link.href = item.creditHref;
      link.textContent = item.credit;
      credit.append(link);
    } else {
      credit.textContent = item.credit || '';
    }
    projectLink.hidden = !item.href;
    if (item.href) projectLink.href = item.href;
    else projectLink.removeAttribute('href');
    previous.disabled = index === 0;
    next.disabled = index === filtered.length - 1;
    if (!viewer.open) viewer.showModal();
  }

  function showMore() {
    if (visible >= filtered.length) return;
    const fragment = document.createDocumentFragment();
    const end = Math.min(filtered.length, visible + batchSize);
    for (let index = visible; index < end; index += 1) {
      const item = filtered[index];
      const tile = document.createElement('article');
      tile.className = 'gallery-tile';
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'gallery-tile-button';
      button.addEventListener('click', () => openImage(index));
      const art = document.createElement('img');
      art.src = item.thumbnail || item.src;
      art.alt = item.alt;
      art.width = item.width;
      art.height = item.height;
      art.loading = index < 3 ? 'eager' : 'lazy';
      art.decoding = 'async';
      const caption = document.createElement('span');
      caption.className = 'gallery-tile-title';
      caption.textContent = item.title;
      button.append(art, caption);
      tile.append(button);
      fragment.append(tile);
    }
    grid.append(fragment);
    visible = end;
    more.hidden = visible >= filtered.length;
    status.textContent = `${filtered.length} ${filtered.length === 1 ? 'image' : 'images'}`;
    sizeTiles();
  }

  function setFilter(category) {
    filtered = category ? items.filter(item => item.category === category) : items;
    grid.replaceChildren();
    visible = 0;
    status.textContent = filtered.length ? '' : 'No images in this view';
    for (const button of filters.children) {
      button.setAttribute('aria-pressed', String(button.dataset.category === category));
    }
    showMore();
  }

  more.addEventListener('click', showMore);
  previous.addEventListener('click', () => openImage(current - 1));
  next.addEventListener('click', () => openImage(current + 1));
  viewer.addEventListener('keydown', (event) => {
    if (event.key === 'ArrowLeft' && !previous.disabled) openImage(current - 1);
    if (event.key === 'ArrowRight' && !next.disabled) openImage(current + 1);
  });
  viewer.addEventListener('close', () => largeImage.removeAttribute('src'));
  new ResizeObserver(() => {
    if (gridWidth === grid.clientWidth) return;
    gridWidth = grid.clientWidth;
    sizeTiles();
  }).observe(grid);
  new IntersectionObserver((entries) => {
    if (entries[0].isIntersecting) showMore();
  }, {rootMargin: '360px'}).observe(sentinel);

  status.textContent = 'Loading gallery';
  fetch('/gallery/data.json')
    .then(response => {
      if (!response.ok) throw new Error('Gallery could not load');
      return response.json();
    })
    .then(data => {
      items = data.items;
      for (const category of ['', ...data.categories]) {
        const button = document.createElement('button');
        button.type = 'button';
        button.dataset.category = category;
        button.textContent = category || 'All';
        button.addEventListener('click', () => setFilter(category));
        filters.append(button);
      }
      setFilter('');
    })
    .catch(() => { status.textContent = 'The gallery couldn’t load. Refresh to try again.'; });
})();
